---
name: reels
description: >
  Make vertical short-form videos for Instagram Reels, TikTok and YouTube Shorts with Kenerate:
  faceless story reels, trend formats, listicles, "POV" clips, aesthetic b-roll edits, music
  reels and looping shorts, 1080x1920, 7-45 s, captions in the safe zone, loop-friendly endings
  and a post caption. Use when someone says "reel bana do", "make a reel", "TikTok video",
  "Shorts", "faceless video", "vertical video", "viral short", "9:16 video".
---

# Reels, TikTok and Shorts

Short-form rewards **pace, clarity and loops**. Run the `director` loop with these rules.

## Shape

- 1080×1920, 9:16 from the first generation (never crop a 16:9 shot unless it was framed for it).
- 7-15 s for a loop or a single idea, 20-45 s for a story or list.
- **Hook in the first second** (`hooks`), a new visual every 1.5-3 s, re-hook around 40%, the
  last frame rhymes with the first so the replay feels seamless.
- Everything important inside the safe zone: x 90-950, y 250-1450.

## Formats and recipes

| Format | Recipe |
|---|---|
| Faceless story / fact reel | script 60-90 words → ElevenLabs v4 voice → 6-10 HappyWan shots (one per sentence) → word captions → Ken Music bed |
| List ("3 things…") | number card + one shot per item (`motion-type` for the numbers) |
| POV | one continuous HappyWan shot (or `one-take`) from the viewer's eyes, text on screen |
| Aesthetic / mood edit | 8-12 short shots on one palette cut to the beat of a Ken Music track |
| Before / after | two shots, a whip-pan or wipe on the beat |
| Character series | `save_character` once, same face every episode, `talking_avatar` for the talking bits |
| Trend remake | study the trend's structure with `reverse-video`, make it with the user's own subject |
| Talking-head edit | user's own footage → `video-edit` (cuts, captions, b-roll from Kenerate) |

## Cost-smart production

- Draft at 480p/720p on `kenerate/happywan`; 1080p only for the final.
- 5 s shots are plenty: most reel shots are on screen under 3 s. Trim in the edit.
- Native audio on b-roll is usually noise under a voice-over: set `audio: false` when the plan
  has a voice and music (same price on most models, cleaner mix).

## Captions

Word-by-word or 1-3 word phrases, bold, high contrast, around y 1350-1450, never over a face.
`add_subtitles` in the cloud, or `video-edit` locally from the voice-over script and timings.

## Deliver

The MP4, a cover frame (PNG from the strongest moment, 1080×1920), and a post caption:
hook line first (125 characters show before "more"), 1-2 lines of value, one CTA, 3-5 specific
hashtags. Post only when the user asks (`post_to_social`).
