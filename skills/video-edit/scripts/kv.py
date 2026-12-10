#!/usr/bin/env python3
"""kv.py - small ffmpeg helper for finishing Kenerate videos. Python 3.9+, standard library only.

Needs ffmpeg and ffprobe on PATH. Every command prints what it wrote.

  python kv.py fetch <https-url> <out>                    download a Kenerate result
  python kv.py probe <file>                               size, fps, length, audio, loudness
  python kv.py lastframe <clip> <out.png>                 last frame (chain shots)
  python kv.py frames <clip> <outdir> [--n 8]             N stills across the clip (review)
  python kv.py concat <out> <a> <b> ... [--size 1080x1920] [--fps 30] [--xfade 0.25]
  python kv.py mix <out> --video v.mp4 [--voice vo.mp3 --voice-at 0.4] [--music bed.mp3]
                   [--sfx 2.1:whoosh.wav[:-6]] ... [--keep-audio -12] [--music-db -6]
  python kv.py captions <out> --video v.mp4 --srt subs.srt [--size 64] [--y 1380]
  python kv.py reframe <out> --video v.mp4 --ratio 9:16
  python kv.py loudnorm <out> --video v.mp4 [--target -14]
  python kv.py gif <out.gif> --video v.mp4 [--width 640] [--fps 15] [--start 0] [--dur 6]

MIT License. Part of Director Mode.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path


def need(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        sys.exit(f"{tool} not found on PATH. Install ffmpeg (https://ffmpeg.org/download.html) and try again.")
    return path


def run(args: list[str], cwd: str | None = None, quiet: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-15:])
        sys.exit(f"command failed: {' '.join(args[:6])} ...\n{tail}")
    if not quiet:
        print(proc.stdout)
    return proc


def ffmpeg(*args: str, cwd: str | None = None) -> subprocess.CompletedProcess:
    return run([need("ffmpeg"), "-hide_banner", "-y", *args], cwd=cwd)


def info(path: str) -> dict:
    out = run([need("ffprobe"), "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path]).stdout
    data = json.loads(out)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    fps = None
    if v and v.get("avg_frame_rate", "0/0") != "0/0":
        n, d = v["avg_frame_rate"].split("/")
        fps = round(int(n) / int(d), 3) if int(d) else None
    return {
        "file": path,
        "duration": float(data["format"].get("duration", 0) or 0),
        "width": v and v.get("width"),
        "height": v and v.get("height"),
        "fps": fps,
        "video_codec": v and v.get("codec_name"),
        "pix_fmt": v and v.get("pix_fmt"),
        "audio": bool(a),
        "audio_codec": a and a.get("codec_name"),
        "size_mb": round(int(data["format"].get("size", 0)) / 1e6, 2),
    }


def loudness(path: str) -> dict:
    proc = subprocess.run([need("ffmpeg"), "-hide_banner", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", proc.stderr, re.S)
    return json.loads(m.group(0)) if m else {}


def size_arg(text: str) -> tuple[int, int]:
    w, h = text.lower().split("x")
    return int(w), int(h)


# ---------------------------------------------------------------- commands

def cmd_fetch(a):
    if not a.url.startswith("https://"):
        sys.exit("only https:// links")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(a.url, headers={"User-Agent": "director-mode-kv/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(a.out, "wb") as f:
        shutil.copyfileobj(r, f)
    print(f"wrote {a.out} ({os.path.getsize(a.out) / 1e6:.2f} MB)")


def cmd_probe(a):
    d = info(a.file)
    if d["audio"]:
        L = loudness(a.file)
        if L:
            d["lufs"] = float(L["input_i"])
            d["true_peak"] = float(L["input_tp"])
    print(json.dumps(d, indent=2))


def cmd_lastframe(a):
    ffmpeg("-sseof", "-0.25", "-i", a.clip, "-update", "1", "-q:v", "1", a.out)
    print(f"wrote {a.out}")


def cmd_frames(a):
    d = info(a.clip)["duration"]
    os.makedirs(a.outdir, exist_ok=True)
    for i in range(a.n):
        t = d * (i + 0.5) / a.n
        out = os.path.join(a.outdir, f"frame_{i + 1:02d}_{t:05.2f}s.png")
        ffmpeg("-ss", f"{t:.3f}", "-i", a.clip, "-frames:v", "1", out)
        print(f"wrote {out}")


def cmd_concat(a):
    clips = a.clips
    metas = [info(c) for c in clips]
    if a.size:
        W, H = size_arg(a.size)
    else:
        W, H = metas[0]["width"], metas[0]["height"]
    F = a.fps or metas[0]["fps"] or 30
    inputs, chains = [], []
    for i, (c, m) in enumerate(zip(clips, metas)):
        inputs += ["-i", c]
        chains.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                      f"fps={F},setsar=1,format=yuv420p,settb=AVTB[v{i}]")
        if m["audio"]:
            chains.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,asettb=AVTB[a{i}]")
        else:
            chains.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{m['duration']:.3f},asettb=AVTB[a{i}]")
    n = len(clips)
    if a.xfade and n > 1:
        x = a.xfade
        vprev, aprev, t = "v0", "a0", metas[0]["duration"]
        for i in range(1, n):
            off = t - x
            chains.append(f"[{vprev}][v{i}]xfade=transition=fade:duration={x}:offset={off:.3f}[vx{i}]")
            chains.append(f"[{aprev}][a{i}]acrossfade=d={x}[ax{i}]")
            vprev, aprev = f"vx{i}", f"ax{i}"
            t = off + metas[i]["duration"]
        vout, aout = vprev, aprev
    else:
        chains.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vout][aout]")
        vout, aout = "vout", "aout"
    ffmpeg(*inputs, "-filter_complex", ";".join(chains), "-map", f"[{vout}]", "-map", f"[{aout}]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out)
    print(f"wrote {a.out} ({W}x{H} @ {F} fps, {n} clips)")


def cmd_mix(a):
    v = info(a.video)
    dur = v["duration"]
    inputs = ["-i", a.video]
    chains, mixes = [], []
    idx = 1
    voice_label = None
    if a.voice:
        inputs += ["-i", a.voice]
        ms = int(a.voice_at * 1000)
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},"
                      f"volume={a.voice_db}dB,asplit=2[vo][vosc]")
        voice_label = "vosc"
        mixes.append("[vo]")
        idx += 1
    if a.music:
        inputs += ["-stream_loop", "-1", "-i", a.music]
        fade_out = max(dur - a.music_fade, 0)
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur:.3f},asetpts=N/SR/TB,"
                      f"volume={a.music_db}dB,afade=t=in:d=0.3,afade=t=out:st={fade_out:.3f}:d={a.music_fade}[mus]")
        if voice_label:
            chains.append(f"[mus][{voice_label}]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[musd]")
            mixes.append("[musd]")
        else:
            mixes.append("[mus]")
        idx += 1
    elif voice_label:
        chains.append(f"[{voice_label}]anullsink")
    for k, spec in enumerate(a.sfx or []):
        parts = spec.split(":")
        # allow Windows drive letters: t:C:/path/file.wav[:gain]
        t = float(parts[0])
        rest = parts[1:]
        gain = 0.0
        if len(rest) > 1 and re.fullmatch(r"-?\d+(\.\d+)?", rest[-1]):
            gain = float(rest[-1])
            rest = rest[:-1]
        path = ":".join(rest)
        inputs += ["-i", path]
        ms = int(t * 1000)
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume={gain - 3}dB[sfx{k}]")
        mixes.append(f"[sfx{k}]")
        idx += 1
    if a.keep_audio is not None and v["audio"]:
        chains.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={a.keep_audio}dB[orig]")
        mixes.append("[orig]")
    if not mixes:
        sys.exit("nothing to mix: give --voice, --music, --sfx or --keep-audio")
    chains.append("".join(mixes) + f"amix=inputs={len(mixes)}:normalize=0:dropout_transition=0,"
                  f"atrim=0:{dur:.3f},alimiter=limit=0.89[aout]")
    ffmpeg(*inputs, "-filter_complex", ";".join(chains), "-map", "0:v", "-map", "[aout]",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out)
    print(f"wrote {a.out} (run `kv.py loudnorm` next for -14 LUFS)")


def cmd_captions(a):
    v = info(a.video)
    srt = Path(a.srt).resolve()
    H = v["height"] or 1920
    W = v["width"] or 1080
    margin_v = max(int(H - a.y), 10)
    style = (f"FontName={a.font},FontSize={a.size},Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
             f"BorderStyle=1,Outline=4,Shadow=0,Alignment=2,MarginV={margin_v},MarginL=90,MarginR=90")
    # libass sizes are relative to PlayResY=288 for SRT input; scale to the real frame height
    style = style.replace(f"FontSize={a.size}", f"FontSize={a.size * 288 / H:.1f}")
    style = style.replace(f"MarginV={margin_v}", f"MarginV={int(margin_v * 288 / H)}")
    style = style.replace("MarginL=90,MarginR=90", f"MarginL={int(90 * 288 / H)},MarginR={int(90 * 288 / H)}")
    out = str(Path(a.out).resolve())
    src = str(Path(a.video).resolve())
    ffmpeg("-i", src, "-vf", f"subtitles={srt.name}:force_style='{style}'", "-c:v", "libx264", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out, cwd=str(srt.parent))
    print(f"wrote {a.out} ({W}x{H}, captions at y~{a.y})")


def cmd_reframe(a):
    rw, rh = (int(x) for x in a.ratio.split(":"))
    targets = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080), "4:5": (1080, 1350)}
    W, H = targets.get(a.ratio, (1080, int(1080 * rh / rw) // 2 * 2))
    vf = (f"crop='min(iw,ih*{rw}/{rh})':'min(ih,iw*{rh}/{rw})',scale={W}:{H},setsar=1,format=yuv420p")
    ffmpeg("-i", a.video, "-vf", vf, "-c:v", "libx264", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", a.out)
    print(f"wrote {a.out} ({W}x{H}, centre crop)")


def cmd_loudnorm(a):
    L = loudness(a.video)
    if not L:
        sys.exit("no audio to measure")
    af = (f"loudnorm=I={a.target}:TP=-1.0:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:"
          f"measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true,"
          f"aresample=48000")
    ffmpeg("-i", a.video, "-af", af, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out)
    after = loudness(a.out)
    print(f"wrote {a.out}: {float(L['input_i']):.1f} -> {float(after.get('input_i', 'nan')):.1f} LUFS, "
          f"peak {float(after.get('input_tp', 'nan')):.1f} dBTP")


def cmd_gif(a):
    pre = ["-ss", str(a.start)] + (["-t", str(a.dur)] if a.dur else [])
    vf = (f"fps={a.fps},scale={a.width}:-1:flags=lanczos,split[s0][s1];"
          f"[s0]palettegen=max_colors=128:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=4")
    ffmpeg(*pre, "-i", a.video, "-vf", vf, "-loop", "0", a.out)
    print(f"wrote {a.out} ({os.path.getsize(a.out) / 1e6:.2f} MB)")


def main():
    p = argparse.ArgumentParser(prog="kv.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("fetch"); s.add_argument("url"); s.add_argument("out"); s.set_defaults(fn=cmd_fetch)
    s = sub.add_parser("probe"); s.add_argument("file"); s.set_defaults(fn=cmd_probe)
    s = sub.add_parser("lastframe"); s.add_argument("clip"); s.add_argument("out"); s.set_defaults(fn=cmd_lastframe)
    s = sub.add_parser("frames"); s.add_argument("clip"); s.add_argument("outdir"); s.add_argument("--n", type=int, default=8)
    s.set_defaults(fn=cmd_frames)
    s = sub.add_parser("concat"); s.add_argument("out"); s.add_argument("clips", nargs="+")
    s.add_argument("--size"); s.add_argument("--fps", type=float); s.add_argument("--xfade", type=float, default=0.0)
    s.set_defaults(fn=cmd_concat)
    s = sub.add_parser("mix"); s.add_argument("out"); s.add_argument("--video", required=True)
    s.add_argument("--voice"); s.add_argument("--voice-at", type=float, default=0.0); s.add_argument("--voice-db", type=float, default=0.0)
    s.add_argument("--music"); s.add_argument("--music-db", type=float, default=-6.0); s.add_argument("--music-fade", type=float, default=1.2)
    s.add_argument("--sfx", action="append", help="time:file[:gain_db], repeatable")
    s.add_argument("--keep-audio", type=float, default=None, help="keep the video's own sound at this gain (dB)")
    s.set_defaults(fn=cmd_mix)
    s = sub.add_parser("captions"); s.add_argument("out"); s.add_argument("--video", required=True); s.add_argument("--srt", required=True)
    s.add_argument("--size", type=int, default=64); s.add_argument("--y", type=int, default=1400); s.add_argument("--font", default="Arial")
    s.set_defaults(fn=cmd_captions)
    s = sub.add_parser("reframe"); s.add_argument("out"); s.add_argument("--video", required=True); s.add_argument("--ratio", required=True)
    s.set_defaults(fn=cmd_reframe)
    s = sub.add_parser("loudnorm"); s.add_argument("out"); s.add_argument("--video", required=True); s.add_argument("--target", type=float, default=-14.0)
    s.set_defaults(fn=cmd_loudnorm)
    s = sub.add_parser("gif"); s.add_argument("out"); s.add_argument("--video", required=True)
    s.add_argument("--width", type=int, default=640); s.add_argument("--fps", type=int, default=15)
    s.add_argument("--start", type=float, default=0.0); s.add_argument("--dur", type=float)
    s.set_defaults(fn=cmd_gif)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
