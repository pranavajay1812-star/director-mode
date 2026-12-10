---
name: one-take
description: >
  Make a continuous "one take" film with no visible cuts through Kenerate: one camera move that
  travels through every beat (a FPV fly-through, a POV walk, an object that transforms, a
  zoom that never ends), built by chaining clips last-frame-to-first-frame or with video-extend
  on HappyWan. Use for "one take", "single shot", "no cuts", "continuous shot", "seamless
  transition video", "infinite zoom", "FPV fly-through", "one-shot ad".
---

# One take

One unbroken move holds attention because there's never a reason to look away. The trick is
that each beat **grows out of** the one before: something carries across every join.

## Design

1. Pick the **carrier**: the thing that never leaves (the camera's path, a drop of water, a
   paper plane, the product, a colour). Write it into every shot prompt.
2. List the beats (4-8). For each join, write what carries: "the plane flies through the
   window into the kitchen", "the coffee swirl becomes the galaxy".
3. Vary the pace: at least one slow, nearly still stretch and one fast rush. Don't cut on a
   metronome.
4. Total 15-45 s. HappyWan and Ken 2.5 make up to 30 s per MCP call; longer = chained.

## Build on Kenerate

**Route A: extend (cleanest).** Generate shot 1 on `kenerate/happywan`. For each next beat,
call `generate_video` with the previous clip's last frame as `image_url` and a prompt that
continues the same move: "continuing the same forward dolly, the camera passes through
<join> into <next place>".

```
python kv.py lastframe shot1.mp4 shot1_last.png      # from the video-edit skill
upload_media(<shot1_last.png as base64 or URL>)       # → Kenerate link for image_url
```

Video-extend (models with the `video-extend` feature: HappyWan, Ken 2.5, Seedance 2.x, Kling 4)
is the same idea done by the model; use it when the client exposes it.

**Route B: start/end frames.** Make every join frame first with `generate_image` (GPT Image 2.6
or Nano Banana 3 with the previous frame as a reference), so you control each handoff, then
animate frame N → frame N+1.

## Join cleanly

- Trim 2-6 frames at each join where motion settles; `kv.py concat --xfade 0.12` hides the seam
  with a very short dissolve, or 0 for a hard match.
- Match speed across the join: describe the same camera speed in both prompts.
- Keep the colour grade: same light and palette words in every prompt.
- Sound: one continuous music track (Ken Music 1.5) plus native ambience, crossfaded per join.

## Cost

A 30 s one-take is 3-6 clips. Draft the whole chain at 480p first (HappyWan ~15 credits per
second at 480p), lock it, then re-run at 1080p only if the draft reads.

Credit: the "carry, don't replace" idea is inspired by feitangyuan/onetake (concept only; its
code and text are not used here, as its license is non-commercial).
