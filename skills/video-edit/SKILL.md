---
name: video-edit
description: >
  Finish and edit videos: join Kenerate clips into one film, trim to the beat, chain shots by
  their last frame, mix voice-over + music + sound effects with ducking, burn captions, reframe
  16:9 to 9:16 or 1:1, normalise to -14 LUFS, export for Reels / TikTok / YouTube and make
  README GIFs, with a tested ffmpeg helper (kv.py), or in the cloud with Kenerate's make_montage
  and add_subtitles. Also edits the user's own footage (talking heads, vlogs). Use for "edit
  this video", "join these clips", "add captions", "add music to this video", "make it 9:16",
  "export for Instagram", "make a GIF", "final cut", "mix the audio".
---

# Video edit and finish

Two routes. Pick by what's installed and what the cut needs.

| Need | Cloud (Kenerate MCP) | Local (`scripts/kv.py` + ffmpeg) |
|---|---|---|
| Join clips + one music + one voice | `make_montage` | `kv.py concat` + `kv.py mix` |
| Sound effects layer | — | `kv.py mix --sfx t:file` |
| Captions | `add_subtitles(video_url, style)` (needs speech) | `kv.py captions --srt` |
| Titles / kinetic type | — | `motion-type` skill |
| Reframe | `expand_image` (stills only) | `kv.py reframe --ratio 9:16` |
| Upscale | `upscale_video` | — |
| Loudness | — | `kv.py loudnorm --target -14` |

Local needs Python 3.9+ and ffmpeg on PATH (`ffmpeg -version`). If missing, say how to install
(winget `Gyan.FFmpeg`, brew `ffmpeg`, apt `ffmpeg`) or use the cloud route.

## kv.py (in this skill's `scripts/`)

```bash
KV=<this skill's folder>/scripts/kv.py
python $KV fetch <kenerate-url> media/shot1.mp4         # download each result
python $KV probe media/shot1.mp4                         # size, fps, length, LUFS
python $KV lastframe media/shot1.mp4 media/shot1_last.png   # next shot's start frame
python $KV concat edit/cut.mp4 media/shot*.mp4 --size 1080x1920 --fps 30 [--xfade 0.2]
python $KV mix edit/mixed.mp4 --video edit/cut.mp4 --voice media/vo.mp3 --voice-at 0.3 \
       --music media/bed.mp3 --music-db -6 --sfx 2.4:media/whoosh.mp3 --sfx 7.9:media/hit.mp3:-3
python $KV loudnorm edit/final.mp4 --video edit/mixed.mp4 --target -14
python $KV captions edit/final_cc.mp4 --video edit/final.mp4 --srt edit/subs.srt --y 1400
python $KV reframe edit/final_1x1.mp4 --video edit/final.mp4 --ratio 1:1
python $KV frames edit/final_cc.mp4 edit/check --n 8      # stills to review
python $KV gif edit/demo.gif --video edit/final_cc.mp4 --width 480 --fps 12 --dur 6
```

What it does for you: scales and crops every clip to one size and frame rate, adds silent audio
to silent clips so joins never drop sound, ducks music under the voice with a sidechain
compressor, limits peaks, measures loudness in two passes, finds Windows drive letters in SFX
paths, and keeps captions inside the 9:16 safe zone.

## Edit rules

- **Cut to the voice:** each shot covers its line; trim the dead start of every AI clip (the
  first 0.2-0.5 s often barely moves).
- Short-form pace: shots 1-3 s, a change every 1.5-3 s. Long-form: let a shot breathe 3-6 s.
- Cut **on motion**, not on rest. Match direction of movement across a cut.
- Hard cuts by default; a 0.1-0.25 s dissolve only to hide a one-take seam or for calm films.
- Never a slow fade-in at the start. End on the payoff or CTA, hold the end card ≤2.5 s.
- Captions: SRT from the script with the voice timings, 1-3 words per cue for reels, one line
  for long-form; never over a face (check the stills).

## Writing the SRT

From the voice-over script and its length: split into 1-3 word phrases, give each a share of
the line's time proportional to its characters, start each line where its voice file starts.
With word timings (a transcript tool, or `add_subtitles` output) use those instead.

## User's own footage

Talking-head clips: cut silences and retakes first (a transcript-based cutter such as the
`edit` / `ghost-editor` skills if installed, or by hand with an EDL), then add Kenerate b-roll
(`generate_video` from frames that match the line), captions and music.

## Before handing over

`kv.py probe` (size, fps, an audio stream, about -14 LUFS), `kv.py frames` and look at them,
play the first 3 s once more. Report: file path, length, size, credits spent.
