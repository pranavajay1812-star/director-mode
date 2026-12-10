# Kenerate models for video work

Snapshot from the Kenerate MCP (`list_models`, `tool_guide`, `estimate_cost`) on 2026-12-10.
Credits change: always run `estimate_cost` with the real arguments before you quote a price.
`list_models` and `pick_model` are free; call them when an id errors or a job is unusual.

## Video (`generate_video`)

| Model id | Best for | Seconds | Res | Sound | Credits, 5 s at default res (checked 2026-12-10) |
|---|---|---|---|---|---|
| `kenerate/happywan` | **Default.** All-round shots, vertical social, UGC, b-roll, long takes (75 / 150 / 300 at 480p / 720p / 1080p) | 2-45 | 480p-1080p | yes | 150 |
| `kenerate/ken-2.5` | Kenerate's own model: long clips, sound (105 / 210 at 480p / 720p) | 2-45 | 480p-1080p | yes | 105 |
| `kenerate/seedance-2.5` | Cinematic, multi-shot in one clip, 4K, hero shots | 4-30 | 480p-4k | yes | 540 |
| `kenerate/seedance-2.5-flash` | Seedance 2.5 look, cheaper and faster | 4-30 | 480p-4k | yes | 360 |
| `kenerate/seedance-2.0` | Image-to-video ads, lip-sync dialogue, anime | 4-15 | 480p-4k | yes | 360 |
| `kenerate/seedance-2.0-mini` | Cheapest Seedance drafts | 4-15 | 480p-4k | yes | 180 |
| `kenerate/veo-3.1` | Premium realism with native dialogue | 4/6/8 | 720p-4k | yes | 600 |
| `kenerate/veo-3.1-fast` | Veo look for less | 4/6/8 | 720p-4k | yes | 225 |
| `kenerate/kling-v4.0` | Strong motion, action, 4K, edit and extend | 3-30 | 720p-4k | no | 236 |
| `kenerate/kling-o3-pro` | Character performance with sound | 3-15 | — | yes | 168 |
| `kenerate/wan-3.0` / `wan-3.0-prime` | Value b-roll, vertical drafts | 2-30 | 480p-1080p | yes | 150 / 210 |
| `kenerate/sora-2-pro` | Long single takes, always with sound | 4-20 | 720p-1080p | yes | 450 |
| `kenerate/ltx-2.3`, `kenerate/p-video-2` | Very cheap animatics and tests | 5-20 | up to 1080p | — | 45 / 38 |

The MCP's `generate_video` accepts up to 30 s per call; the app goes to 45 s on HappyWan and
Ken 2.5. Longer films are several shots joined.

Features: HappyWan, Ken 2.5, Seedance 2.x and Wan 3 all do text-to-video, image-to-video,
reference-to-video, video-edit and video-extend. Use video-extend (pass the last clip) for a
continuous take longer than one call.

Price drivers: seconds × resolution. A 1080p clip costs about 2-3× the 720p one. Draft at
480p/720p, lock the cut, then `upscale_video` the keepers or re-run them at 1080p.

## Genjutsu (`genjutsu_video`): keep the motion, swap one thing

Default engine `happywan` (2-45 s clips; 30 / 60 / 120 credits per second at 480p / 720p / 1080p;
up to 30 reference images). Others: `kenerate-2` (empty default of the tool), `kenerate`,
`kenerate-pro`, `seedance-2.5` (4K), `seedance-2.5-flash`, `kling-4.0`.
Modes: `swap-object`, `change-outfit`, `change-background`, `free`. Reference images are
`@image1`, `@image2` in the prompt.

## Images (`generate_image`): start frames, product shots, thumbnails, end cards

| Model id | Use | Credits/image |
|---|---|---|
| `kenerate/gpt-image-2.6-sunburst` | **Default.** Text on image, layouts, people, posters, GIF and SVG output | 15 |
| `kenerate/gpt-image-2.6-flare` | Same family, faster drafts | 15 |
| `kenerate/gpt-image-2.5-flare` / `-sunburst` | Cheaper GPT Image | 7.2 |
| `kenerate/nano-banana-3` | Product and face consistency from photos, 14 references | 30 |
| `kenerate/nano-banana-2.1` | Same idea, cheaper | 12 |
| `kenerate/seedream-v5.5` | Illustration, transparent PNG cut-outs, cheap volume | 6 |

## Voice (`generate_speech`)

Default engine `elevenlabs-eleven-v4` (about 2 credits for a 60-character line). Drafts:
`elevenlabs-eleven-v4-turbo`. Also `elevenlabs-eleven-v3` (audio tags like `[whispers]`),
`elevenlabs-multilingual-v2` (steady long reads), `elevenlabs-flash-v2.5` (fast). Always pass a
`voice`: `pick_voice(use_case, gender, accent, language)` returns three to choose from.
ElevenLabs names: Sarah, Alicia, Alice, Lily, Bella, Jessica, Talia, Brian, George, Daniel,
Liam, Chris, Eric, Callum, River.

## Music (`generate_music`)

Default engine `ken-music-1.5` (about 30 credits; full songs with vocals in any language, or
`instrumental: true` beds; `seconds` is a target, not exact). Exact length:
`elevenlabs-music-v2.5`. Pass `title` so the user's library shows it.

## Sound effects

ElevenLabs Sound Effects v2 (0.5-22 s, loops) runs in Kenerate's Sound Studio
(kenerateai.com/app/sound). See `../../sound-design/SKILL.md` for how to get SFX into the edit
from the MCP, and the native-audio route.

## Other video tools on the MCP

`talking_avatar` (photo + audio → talking presenter), `motion_control` (copy a dance or move
onto a character), `restyle_video` (new look, same motion), `dub_video` (translate the voice),
`add_subtitles` (styled captions, needs speech), `upscale_video` (Topaz and others),
`make_montage` (join clips + music + voice in the cloud), `expand_image` (reframe a still to
9:16 or 16:9), `remove_background`, `change_camera_angle`, `generate_3d`.
Brand memory: `list_brand_kits` / `save_brand_kit`, `list_characters` / `save_character`.
Sharing (only when asked): `make_share_link`, `list_social_accounts`, `post_to_social`.
