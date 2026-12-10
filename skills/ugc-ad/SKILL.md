---
name: ugc-ad
description: >
  Make UGC-style (user-generated content) video ads with AI creators through Kenerate: a
  relatable person talks to a phone camera about a product, unboxes it, uses it and reacts.
  Hook, problem, product as the turn, proof, one CTA, in 15-30 s vertical, with ElevenLabs v4
  voice or native lip-synced speech, captions and 4-8 variants for testing. Use for "UGC ad",
  "creator style ad", "testimonial style video", "TikTok ad", "influencer style video",
  "unboxing video", "talking head ad", or any product ad that should feel native to the feed.
---

# UGC ads

UGC works because it doesn't look like an ad. Phone framing, natural light, a real-sounding
person, one honest reason to care. Run the loop from `director` (brief → treatment → cost gate →
make → finish) with these specifics.

## Inputs to collect

- Product photo(s) and the product page or notes (what it is, price, the offer).
- Who buys it (one sentence) and the one change it makes in their day.
- Any **real** claims, numbers or reviews the user can stand behind. Never invent them.
- The creator: age range, vibe, setting. Or a saved character (`list_characters`).

## Structure (15-30 s)

| Beat | Time | What happens |
|---|---|---|
| Hook | 0-2 s | tension or result, product often already in hand (see `hooks`) |
| Problem | 2-6 s | the annoying moment, shown not told |
| Turn | 6-12 s | the product solves it, in use, close-ups |
| Proof | 12-20 s | a real number, a real review, a before/after |
| CTA | last 3 s | one action: "link in bio", "use code X", "shop now" |

Script rules: spoken like a friend, about 2.5 words per second, numbers as words, no
"elevate / unlock / seamless / game-changer / not just X, it's Y". Lock the exact words.

## Making it on Kenerate

1. **Creator + product frame:** `generate_image` with `kenerate/nano-banana-3` (or
   `gpt-image-2.6-sunburst`), the product photo as a reference, 9:16, phone-camera look:
   "selfie angle, holding <product> at chest height, natural window light, slight grain".
   Make 2-3, let the user pick the face. Save it with `save_character` for the variants.
2. **Talking shots**, two routes:
   - Native speech: `generate_video` on `kenerate/happywan` (default) or `kenerate/seedance-2.0`
     with `image_url` = the frame and the line in quotes. One line per 5-8 s shot.
   - Long or exact reads: `generate_speech` (ElevenLabs v4, `pick_voice` for 3 options) then
     `talking_avatar(image_url, audio_url)` for perfect lip-sync.
3. **B-roll shots:** product close-ups, in-use moments, the problem moment, 3-5 s each on
   HappyWan (draft at 480p), all from frames that keep the product exact.
4. **Finish** with `video-edit`: jump-cut pacing (no shot over ~2.5 s), word captions in the
   safe zone, light music bed under the voice (Ken Music 1.5, ducked), one or two SFX, CTA card.

## Variants for testing

Ad accounts reward volume. Offer 4-8 variants as **hook × format**: same body, different
first 3 s (3 hooks) and 2 formats (talking head vs. voice-over on b-roll). Only the new hook
shots are generated per variant, so a variant costs one or two clips, not a whole film.
Name files `brand_ugc_h1_talk.mp4`, `brand_ugc_h2_vo.mp4`…

## Honesty

AI creators are actors. Don't present them as real customers or attach real names, fake
reviews or fake follower counts. Many ad platforms require labelling AI-generated people:
tell the user to check their platform's policy.
