---
name: explainer
description: >
  Make explainer videos (30-120 s) with Kenerate: how a product works, a concept, a process,
  onboarding, "why does X happen", course lessons and faceless YouTube explainers. Question →
  script → storyboard → ElevenLabs v4 narration → visuals per sentence (AI shots, diagrams,
  kinetic type, a presenter avatar) → captions → music. Use for "explainer video", "how it works
  video", "explain this in a video", "educational video", "tutorial video", "Vox style",
  "whiteboard video", "faceless YouTube".
---

# Explainers

An explainer answers **one question** for **one viewer**. Run the `director` loop.

## Script

- Start from the question the viewer actually has. Answer it in one sentence first; that's the
  spine.
- Arc: problem ~20% · the answer ~15% · how it works ~45% · payoff ~20%.
- One analogy, used all the way through. 8-18 words per sentence, numbers as words.
- Length check: narration seconds ≈ words ÷ 2.3 (+0.4 s per scene for air).
- Every fact has a source the user gave or you can cite. No invented statistics.

## Storyboard

One row per sentence: `time | narration | what we see | type on screen | source`. Something
on screen changes every 2-4 s. At most six words of type per beat; type says the key noun,
the voice says the sentence.

## Visual styles (pick one, keep it)

| Style | Made with |
|---|---|
| Cinematic metaphor (real-looking scenes) | HappyWan shots from GPT Image 2.6 frames |
| Illustrated / 2D | Seedream 5.5 frames (one style line pasted into every prompt) → HappyWan image-to-video, gentle motion |
| Paper collage / documentary | GPT Image 2.6 collage frames + `motion-type` torn-paper transitions |
| Diagram and data | `motion-type` (HyperFrames / Remotion), charts from the user's numbers |
| Presenter | `talking_avatar` from a photo + the ElevenLabs v4 narration, cut with b-roll |
| Whiteboard | GPT Image 2.6 finished board → HappyWan "a hand draws this" reveal per beat |

## Production

1. Narration first: `pick_voice(use_case="explainer")` → user picks → `generate_speech`
   (`elevenlabs-eleven-v4`). Its length sets the cut.
2. Visual per beat (frames first, then clips). Keep a style bible line in every prompt.
3. Captions (accessibility and muted autoplay).
4. Music bed: Ken Music 1.5, calm, instrumental, ducked under the voice.
5. Verify: export 8 frames across the film; reject any that would work as a static slide with
   nothing moving, any clipped text, any fact not in the script.

## Lengths

Social 30-60 s (9:16 or 1:1). YouTube 60-180 s (16:9), chapters every 30-45 s. Product page
45-90 s.
