---
name: reverse-video
description: >
  Reverse-engineer a reference video (an ad, reel, trailer or trend the user likes) into its
  structure: cuts and shot lengths, hook, beats, camera moves, palette, type, music tempo and
  sound, then remake that format with the user's own product, story and assets through
  Kenerate. Measures with ffmpeg instead of guessing. Use for "make a video like this",
  "recreate this ad", "reverse this video", "copy this reel's style", "same format for my
  brand", "break down this video", or a pasted video link with "like this".
---

# Reverse a video, then remake it

Study the **format** (rhythm, structure, camera, sound), not the content. The remake uses the
user's own subject, words and assets. Don't recreate someone else's ad shot for shot, their
characters, logos, music or footage, and don't remake videos of real people.

## 1. Get the file

A local file, or a link the user has the right to use. Download with their OK (`yt-dlp` if
installed). Keep it in `./<project>/ref/`.

## 2. Measure (ffmpeg, free)

```bash
# cut times (scene changes)
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
# contact sheet: one frame per second, 6 across
ffmpeg -i ref.mp4 -vf "fps=1,scale=320:-1,tile=6x5" -frames:v 1 ref_sheet.png
# frames around each cut for a closer look
ffmpeg -ss <t-0.2> -i ref.mp4 -frames:v 6 -vf fps=30 cut_%02d.png
# loudness and length
ffmpeg -i ref.mp4 -af ebur128 -f null - 2>&1 | tail -12
```

Look at the sheet and the cut frames yourself.

## 3. Write the breakdown (`REF.md`)

- Length, ratio, fps, number of shots, median and longest shot length.
- Hook: the first frame, the first line, the first 2 s.
- Beat table: `time | shot | camera | what changes | type on screen | sound`.
- Look: palette (sample 5 hex colours), light, lens feel, grade, type style.
- Sound: music tempo and genre, voice (gender, pace, tone), SFX hits per cut.
- Why it works, in three bullets.

## 4. Remake plan

Map every beat to the user's subject: `ref beat → our beat → Kenerate tool + model`. Keep the
rhythm (shot lengths, cut points, the hook pattern), change everything you see and hear.

- Live-action / cinematic shots → `generate_video` on `kenerate/happywan` (Seedance 2.5 for
  hero shots), frames first.
- A movement or dance to copy onto the user's character → `motion_control`.
- The same clip with the user's product or outfit swapped in, if the user owns the footage →
  `genjutsu` skill.
- A new look on the user's own footage → `restyle_video`.
- Type and UI beats → `motion-type`.
- Music in the same tempo and mood → Ken Music 1.5 (describe tempo and genre, never name the
  original song or artist).

Show the plan with the cost (`estimate_cost` per step), wait for the yes, then run the
`director` loop.

## 5. Check against the reference

Make the same contact sheet of the remake and put the two side by side. Compare rhythm (cut
times), hook strength, pace. Fix up to two rounds, then stop and show the user.

Related local skills if installed: `reverse-engineer-video` (rebuild a style in three.js) and
HyperFrames' `reverse-any-video` (rebuild as an editable HTML project).
