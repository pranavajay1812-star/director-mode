---
name: motion-type
description: >
  Add kinetic typography, titles, lower thirds, captions, callouts, counters, charts and end
  cards to Kenerate footage, rendered from code with HyperFrames (HTML to video) or Remotion
  (React to video) and composited on top, or as full motion-graphics scenes. Use when a video
  needs exact words on screen, "kinetic typography", "animated text", "title card", "end card",
  "lower third", "motion graphics", "animated captions", "text animation", or a UI / screen
  animation for an app launch.
---

# Motion typography and graphics

Video models can't spell reliably. Exact words, numbers, logos and UI are made in code and
laid over the footage. Kenerate makes the world; code makes the words.

## Engines

| Engine | Use when | Install |
|---|---|---|
| **HyperFrames** (default) | HTML/CSS/GSAP compositions, deterministic frame-by-frame render | `npx skills add heygen-com/hyperframes` (Node 22+, ffmpeg) |
| **Remotion** | The user already has a Remotion / React project | `npx skills add remotion-dev/skills` (check Remotion's license for companies over 3 people) |
| **ffmpeg drawtext / ASS** | Plain captions or a static title, nothing to install | `video-edit` → `kv.py captions` |

Follow that engine's own skill for its render rules. Hand it: the Kenerate clips (downloaded),
the voice-over word timings if any, the brand (colours as hex, font files), the shot list.

## Type rules that keep it from looking generated

1. **A style brief before code:** three feelings, a palette from the subject (not default navy
   + neon), one display font that isn't the default sans, one signature move.
2. **Two text tiers per scene, max.** About six words on screen at a time.
3. **Show the word on the frame it's said.** Text lands with the voice, not before.
4. **Entrances decelerate** (fast in, settle; ease-out), 6-12 frames; almost nothing fades
   slowly; no bouncing everything. One spring per film, on the most important word.
5. **Carry, don't replace:** an element survives across a scene change and moves; scenes don't
   swap like slides.
6. **Sizes at 1080×1920:** headlines 90-140 px, labels 40-56 px; nothing under 30 px that
   must be read. Inside the safe zone (x 90-950, y 250-1450).
7. **Contrast:** text on footage gets a scrim, shadow or solid plate; check it on the
   brightest frame.
8. **Never ship:** fake HUD corners and counters, glows and lens flares on text, "Not just X.
   It's Y." slogans, invented stats, a slideshow of centred titles.

## Over Kenerate footage

- Generate shots with room for the type: say "negative space on the upper third" in the prompt.
- Overlay route: render the type as a transparent ProRes 4444 / WebM with alpha, then
  `ffmpeg -i clip.mp4 -i type.mov -filter_complex overlay out.mp4`; or put the clip inside the
  HyperFrames composition as a `<video>` layer and render once.
- End card: GPT Image 2.6 can make a designed still with the exact name and line (it spells
  well); animate the logo and line in code over it.

## Check

Render 8 stills across the piece; look for clipped or overlapping text, words not in the
script, anything outside the safe zone, text on a face.
