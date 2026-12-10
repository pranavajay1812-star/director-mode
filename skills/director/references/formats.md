# Formats, lengths and safe zones

| Platform | Ratio | Size | Best length | Notes |
|---|---|---|---|---|
| Instagram Reels | 9:16 | 1080×1920 | 7-30 s (up to 3 min) | cover frame 4:5 centre crop |
| TikTok | 9:16 | 1080×1920 | 9-34 s | first 1 s decides the swipe |
| YouTube Shorts | 9:16 | 1080×1920 | 15-58 s | loopable endings help |
| Meta feed ads | 4:5 or 1:1 | 1080×1350 / 1080×1080 | 6-15 s | works muted: captions on |
| Meta / TikTok story ads | 9:16 | 1080×1920 | 6-15 s | product by 3 s |
| YouTube / web hero | 16:9 | 1920×1080 | 15-90 s | 4K only if asked |
| LinkedIn | 1:1 or 16:9 | 1080×1080 / 1920×1080 | 30-90 s | captions, calmer pacing |
| X | 16:9 or 1:1 | 1920×1080 | under 45 s | autoplay muted |
| Product Hunt / README GIF | 16:9 | 1280×720 | 6-15 s loop | under 10 MB |

Kenerate video ratios: HappyWan and Ken 2.5 16:9, 9:16, 1:1, 4:3, 3:4, 21:9. For 4:5 feed ads,
generate 9:16 or 1:1 and crop in the edit; for a still, `expand_image` changes the ratio
without cropping.

## 9:16 safe zone (1080×1920)

Keep text and key action inside **x 90-950, y 250-1450**. The top ~250 px has the username
and progress bar, the bottom ~470 px has the caption and buttons, the right ~130 px below
mid-height has the like / share rail. Captions sit around y 1350-1450.

## Export

MP4, H.264 High, yuv420p, bt709, 30 fps (keep the source rate if it's 24 or 25), AAC 48 kHz
stereo 192 kbps, -14 LUFS, `+faststart`. Always a stereo audio track, even if silent (some
platforms reject video-only uploads).
