---
name: genjutsu
description: >
  Keep a video's motion, camera and timing and swap one thing with Kenerate Genjutsu: the
  character, an object or product, the outfit, or the background, guided by reference images,
  on the HappyWan engine by default. For product placement, outfit changes, new locations,
  turning a person into a character, and making many variants of one great take. Use for
  "genjutsu", "swap the product in this video", "change the outfit", "change the background of
  this video", "replace the person with", "same video but with my product", "put my character
  in this clip".
---

# Genjutsu: same motion, new thing

`genjutsu_video` keeps the clip's performance and camera and changes what you point at.

## Inputs

- `video_url`: the clip (Kenerate link; local files go through `upload_media` first). Use
  footage the user owns or made, not someone else's ad or a real person who hasn't agreed.
- `reference_image_urls`: the new thing, in order; call them `@image1`, `@image2` in the
  prompt. Clean, well-lit references work best (product on white, a full-body outfit shot).
- `mode`: `swap-object` (default) · `change-outfit` · `change-background` · `free`.
- `prompt`: only what changes: "replace the red can with the bottle from @image1, keep the
  hand and the pour", "change her jacket to the outfit in @image1", "move the scene to the
  rooftop in @image1 at dusk". `free` mode needs a prompt.
- `engine`: **`happywan`** (default here: 2-45 s, up to 30 refs, 30 / 60 / 120 credits per second
  at 480p / 720p / 1080p). Alternatives: `kenerate-2` (the tool's own default),
  `seedance-2.5` (4K, priciest), `seedance-2.5-flash`, `kling-4.0`, `kenerate`, `kenerate-pro`.
- `resolution`: draft 480p, final 720p/1080p. `keep_audio`: true keeps the clip's sound.

Price is per second of the input clip: trim the clip first (`kv.py` or `make_montage` with one
clip and trims) so you don't pay for seconds you'll cut.

## Process

1. Watch the clip; pick the one thing to change. One change per run gives the cleanest result;
   chain runs for two changes.
2. `estimate_cost("genjutsu_video", args)` with the real `video_url` (it measures the clip).
3. Show: `Genjutsu · HappyWan · swap-object · 8 s · 720p → 480 credits. Go?` Wait.
4. Run, `wait_for_generation("genjutsu", id)`, review: the new object stays the same shape
   through motion, hands interact with it believably, edges don't shimmer, faces unchanged when
   they should be.
5. Variants: the same take with 3 products or 3 outfits is the cheapest way to make an ad
   matrix (see `ads-marketing`).

## Related tools

- `motion_control`: copy a dance or movement from a clip onto a character image.
- `restyle_video`: change the whole look (anime, clay, film) keeping the motion.
- `change_camera_angle`: a new angle of a still image (good for start frames).
