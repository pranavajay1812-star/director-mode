# Finishing: from clips to one file

## Cloud route (nothing installed)

1. `make_montage(clips=[{url, trim_start, trim_end}...], aspect_ratio, music_url, voice_url,
   transition="cut")`: joins up to 20 clips (3 min), fits them to one frame, mixes one music
   track and one voice-over (music drops to 0.18 under voice). Cost-gate it.
2. `add_subtitles(video_url, style)`: styled word captions, only if there's speech.
3. `upscale_video` last if the platform needs 1080p and the drafts were 720p.

Limits: no SFX layer, no titles, no per-shot speed changes. For those use the local route.

## Local route (ffmpeg, full control)

The `video-edit` skill in this pack ships `scripts/kv.py`, a small ffmpeg helper (Python 3.9+
standard library, ffmpeg on PATH):

```
python kv.py fetch  <url> <out.mp4>                      # download a Kenerate result
python kv.py probe  <file>                               # size, fps, length, audio
python kv.py lastframe <clip.mp4> <frame.png>            # chain shots: next start frame
python kv.py concat out.mp4 a.mp4 b.mp4 ... [--fps 30 --size 1080x1920 --xfade 0.25]
python kv.py mix    out.mp4 --video v.mp4 --voice vo.mp3 --music bed.mp3 --sfx 2.1:whoosh.wav ...
python kv.py captions out.mp4 --video v.mp4 --srt subs.srt [--style bold]
python kv.py reframe out.mp4 --video v.mp4 --ratio 9:16   # centre crop + scale
python kv.py loudnorm out.mp4 --video v.mp4 --target -14
python kv.py gif out.gif --video v.mp4 --width 640 --fps 15
```

Upload a local file to Kenerate (to use it as a start frame or genjutsu input):
`upload_media` with a public URL or base64 data.

## Titles, kinetic type, end cards

Use the `motion-type` skill. It renders overlays with HyperFrames (HTML → video) or Remotion
(React → video) and composites them over the Kenerate footage. Do not ask a video model to
write words.

## Final check before you hand it over

- Play the whole thing once. Watch the first 2 s twice.
- `kv.py probe`: right size, fps, length, an audio stream, -14 LUFS.
- Extract 6 frames across the film and look at them: no cut-off text, no face under a caption,
  nothing inside the platform's UI zones.
- Say what you made, where the file is, and the credits spent.
