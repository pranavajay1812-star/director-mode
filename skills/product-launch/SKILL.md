---
name: product-launch
description: >
  Make a product launch film (15-60 s) with Kenerate: physical products, apps and SaaS, new
  features, collections and announcements. One promise, a hero reveal, the product working,
  proof, the offer and an end card, mixing cinematic AI shots (HappyWan, Seedance 2.5) with real
  screens and kinetic type. Use for "launch video", "product launch", "launch film", "release
  video", "announcement video", "teaser", "trailer for my product", "Product Hunt video",
  "feature announcement".
---

# Product launch films

A launch film sells **one promise**. Everything on screen proves it. Run the `director` loop.

## 1. Facts file first

Before any script, write `facts.md` from what the user gave you (site, README, notes): name,
one-line promise, 3 features max, real numbers, price / availability / date, URL or install
command. **Nothing goes on screen that is not in this file.** (Idea credited to iart-ai's
repo-launch-video skill.)

## 2. Pick a structure

| Structure | Length | Beats |
|---|---|---|
| Teaser | 10-15 s | mystery close-up → reveal → name + date |
| Classic launch | 30-45 s | hook → the old pain → reveal → 2-3 features in use → proof → offer → end card |
| Feature drop | 15-20 s | "new:" → the feature working, one take → how to get it |
| Cinematic hero | 20-30 s | music-led, 5-8 shots of the product in its world, one line of type at the end |
| Founder note | 30-60 s | founder's own footage (`video-edit`) + Kenerate b-roll + type |

Write **three directions** that differ in their central idea (not just colour), show them in
two lines each, let the user pick. Kill the other two.

## 3. Shots

- **Physical product:** product photo → `generate_image` with `kenerate/nano-banana-3`
  (reference = product, "on <surface>, <light>, <mood>") → `generate_video` from that frame.
  Hero reveal on `kenerate/seedance-2.5` (1080p or 4K) for the money shot; the rest on
  `kenerate/happywan`. Macro details, slow orbits, light sweeps, the product in hands.
- **App / SaaS:** never ask a video model to draw your UI. Use real screenshots or a screen
  recording; animate them in `motion-type` (HyperFrames: device frame, cursor, zoom on the
  click). Use Kenerate for the human moments and metaphors (the person before / after).
- **Feature in use, one take:** the `one-take` skill keeps one camera move through the whole
  feature.

## 4. Sound

Launch films are music-led: Ken Music 1.5 (energetic, builds to the reveal) or the exact-length
`elevenlabs-music-v2.5`. Cut on the beat. Voice-over optional (ElevenLabs v4, confident, not
hype). SFX on the reveal (riser → hit) and UI clicks only.

## 5. End card

Name, the promise in ≤6 words, the action (URL, "available now", the install command), logo.
Hold 1.5-2.5 s. Make it with `motion-type` or GPT Image 2.6 → a 2 s gentle push-in.

## 6. Deliver

16:9 master + 9:16 + 1:1 cut-downs (reframe each shot, don't letterbox), a 6 s teaser cut, a
README / Product Hunt GIF (`kv.py gif`), and a launch post draft. Never post without asking.
