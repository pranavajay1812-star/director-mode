<div align="center">

# 🎬 Director Mode

### Type one sentence. Get a finished video.

**A video skill pack for Claude Code and Claude.** Ads, UGC, Reels, launch films, explainers,
one-take shots and remakes, made end to end: hook, script, shots, voice, music, sound effects,
captions and the final cut. Powered by the [Kenerate AI](https://kenerateai.com) MCP:
**70+ video models in one connection**, with the credit cost shown before every paid step.

[![Skills](https://img.shields.io/badge/skills-14-c6ff3d?style=flat-square&labelColor=111)](#whats-inside)
[![Video models](https://img.shields.io/badge/video_models-70%2B-c6ff3d?style=flat-square&labelColor=111)](#models)
[![MCP](https://img.shields.io/badge/MCP-Kenerate_AI-c6ff3d?style=flat-square&labelColor=111)](https://kenerateai.com/app/mcp)
[![License: MIT](https://img.shields.io/badge/license-MIT-c6ff3d?style=flat-square&labelColor=111)](LICENSE)
[![Works with](https://img.shields.io/badge/works_with-Claude_Code_·_Claude_·_Cursor_·_Codex-111?style=flat-square)](#install)

<img src="assets/demo/nocta-ad.gif" width="300" alt="A 19-second vertical ad for a cold brew can: a finger cracks the can open, a tired developer at 2 AM, cold brew poured over ice, the developer typing and smiling, a hero shot of the can">

<sub>▶ A real 19-second ad, made with Director Mode from a one-line brief: 5 shots, voice-over, music, captions.
<a href="assets/demo/nocta-ad.mp4">Watch it with sound (MP4)</a> · 922 credits · no editing by hand.</sub>

</div>

---

```text
/director make a 20 second vertical ad for a cold brew called NOCTA, for people who code at night. Voice-over and music.
```

```text
FILM    19 s · 9:16 · product ad for "NOCTA Cold Brew" · Reels + TikTok
HOOK    0-4 s  macro: a finger cracks the can, cold mist curls out
SHOTS   5 × HappyWan 720p with native sound · start frames: 1 product shot + 4 edits on GPT Image 2.6
AUDIO   ElevenLabs v4 "Brian", 3 lines · lo-fi bed, ducked under the voice
FINISH  captions · 1080×1920 · -14 LUFS · MP4
COST    922 credits  (93 frames · 600 clips · 4 voice · 225 music)   → Go?
```

<img src="assets/demo/nocta-frames.jpg" width="660" alt="Five frames from the finished ad, one per shot">

You say **go**. Claude makes the frames, shows them, makes the clips, reviews them, records
the voice, scores the music, places the sound effects, cuts it all to the voice, burns the
captions and hands you one file.

<div align="center">
<img src="assets/demo/gallery.gif" width="560" alt="Six AI video clips: a flower seller talking to camera, a dancer on a rooftop, a perfume bottle, a woman with an umbrella in a neon night market, a paper boat on paper waves, a watercolour tram in Lisbon">
<br><sub>More single shots made on Kenerate (HappyWan, Seedance and friends). Every one is a 5-second prompt.</sub>
</div>

## Why it's different

- 🎯 **One MCP, every model.** HappyWan, Seedance 2.5, Ken 2.5, Veo 3.1, Kling 4, Sora 2 Pro,
  GPT Image 2.6, Nano Banana 3, ElevenLabs v4, Ken Music 1.5: one sign-in, one balance, no 9 API keys.
- 💸 **No surprise bills.** Every paid call is priced with `estimate_cost` first and waits for your yes.
  Drafts at 480p, finals at 1080p, failed jobs never retried behind your back.
- 🧠 **It directs, not just generates.** Hooks from 12 tested patterns, one-idea-per-shot prompts,
  start frames for consistency, a review of every clip, a cut timed to the voice.
- ✂️ **Finished, not a folder of clips.** A tested ffmpeg toolkit joins, mixes (voice ducks the music),
  captions, reframes and normalises to platform loudness. Or finish in the cloud with `make_montage`.
- 🔌 **Plays well with others.** Hands titles and kinetic type to HyperFrames or Remotion,
  and works next to any skill from [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills).

## Install

**Claude Code plugin (skills + MCP in one go):**

```text
/plugin marketplace add pranavajay1812-star/director-mode
/plugin install director-mode@director-mode
```

Then type `/mcp`, pick **kenerate** → **Authenticate**, and allow access in the browser.
That's the whole setup. No API key needed.

**Skills CLI (any agent: Claude Code, Cursor, Codex, Gemini CLI…):**

```bash
npx skills add pranavajay1812-star/director-mode
```

Then say *"connect Kenerate"*: the `kenerate-connect` skill walks you through browser sign-in or
a `ken_` API key for your client.

**Manual:**

```bash
git clone https://github.com/pranavajay1812-star/director-mode
# macOS / Linux / Git Bash
./director-mode/scripts/install.sh
# Windows PowerShell
./director-mode/scripts/install.ps1
```

**claude.ai / Claude Desktop:** Settings → Connectors → *Add custom connector* →
`https://mcp.kenerateai.com/mcp`, then upload the `skills/` folders under Settings → Capabilities → Skills.

> You need a [Kenerate AI](https://kenerateai.com) account. Images, voice and music work on the free
> plan; video models need a paid plan. Setup for every client: [kenerateai.com/app/mcp](https://kenerateai.com/app/mcp)

## What's inside

| Skill | What it makes | Say |
|---|---|---|
| 🎬 **`director`** | Any finished video, end to end: the loop every other skill plugs into | "make a video about…", `/director` |
| 🔌 `kenerate-connect` | Connects the Kenerate MCP (OAuth or `ken_` key) for your client | "connect Kenerate" |
| 🪝 `hooks` | The first 1-3 s: 3 hooks from 12 patterns, optional cheap hook test | "write hooks for…" |
| 🤳 `ugc-ad` | AI-creator UGC ads, talking + b-roll, 4-8 test variants | "UGC ad for my…" |
| 📈 `ads-marketing` | Ad campaigns: angles × hooks × formats, naming, `CAMPAIGN.md` | "video ads for…" |
| 📱 `reels` | Reels / TikTok / Shorts: faceless, POV, lists, loops, captions | "reel bana do" |
| 🚀 `product-launch` | Launch films and teasers, facts-first, 16:9 + 9:16 + GIF | "launch video for…" |
| 🎓 `explainer` | Explainers: question → script → narration → visuals | "explain … in a video" |
| 🔤 `motion-type` | Kinetic type, titles, end cards over AI footage (HyperFrames / Remotion) | "add animated text" |
| 🎞️ `one-take` | Continuous no-cut films by chaining last frame → first frame | "one take", "no cuts" |
| 🔁 `reverse-video` | Breaks down a reference video's rhythm and remakes the format with your stuff | "make one like this" |
| 🌀 `genjutsu` | Same motion, new thing: swap product, outfit, background (HappyWan) | "swap the product in this clip" |
| 🔊 `sound-design` | ElevenLabs v4 voice, Ken Music 1.5, ElevenLabs SFX, a measured mix | "add a voiceover / music" |
| ✂️ `video-edit` | Join, trim, mix, caption, reframe, -14 LUFS, GIF: `kv.py` (tested) | "edit / finish this" |

## Models

Defaults are picked for quality per credit. Name any other model and Director uses it.

| Job | Default | Also great |
|---|---|---|
| Video shots | **HappyWan** (2-45 s, native sound) | Seedance 2.5 (cinematic, 4K), Ken 2.5 (Kenerate's own, up to 45 s), Veo 3.1, Kling 4, Sora 2 Pro, Wan 3 |
| Start frames, stills, end cards | **GPT Image 2.6** | Nano Banana 3 (product + face consistency), GPT Image 2.5, Seedream 5.5 |
| Voice-over | **ElevenLabs v4** | v4 Turbo (drafts), v3 (audio tags), Multilingual v2 |
| Music | **Ken Music 1.5** | ElevenLabs Music v2.5 (exact length) |
| Sound effects | **ElevenLabs SFX v2** | native audio from the video model |
| Swap a thing in a clip | **Genjutsu on HappyWan** | Kenerate Genjutsu 2, Seedance 2.5, Kling 4 |
| Talking presenter | `talking_avatar` | lip-synced dialogue on Seedance 2.0 / Veo 3.1 |

Live list and prices: `list_models` (free). Typical costs: a 5 s HappyWan clip at 720p is 150
credits, a GPT Image 2.6 frame 15, a 20 s voice-over ~5, a music bed ~30.

## Try these

```text
/director a 15 s teaser for my app launch on Friday, dark and premium, end on the App Store badge
/director turn this product photo into a 3-variant Meta ad campaign, 4:5 and 9:16
make a 45 s explainer on how compound interest works, illustrated style, Hindi voice-over
reel bana do: 5 hidden cafés in Lisbon, POV style, lo-fi music, captions
one take: an FPV drone flies from a coffee farm into a cup on a desk, 20 s
here's a reel I love (ref.mp4), make the same format for my skincare brand
genjutsu: swap the soda can in this clip for my bottle (bottle.png)
```

More in [examples/prompts.md](examples/prompts.md).

## How it works

```
 brief ─▶ treatment ─▶ 💸 estimate_cost ─▶ ✅ your OK ─▶ frames ─▶ clips ─▶ review ─▶ voice ─▶ music ─▶ SFX ─▶ cut ─▶ captions ─▶ 🎬 final.mp4
            hooks                                    GPT Image  HappyWan  re-roll   ElevenLabs Ken Music  ElevenLabs  kv.py / make_montage
```

Everything runs through one remote MCP server (`https://mcp.kenerateai.com/mcp`). The local
part is optional: Python + ffmpeg for the finishing toolkit.

## FAQ

**Is the skill pack free?** Yes, MIT. Generation runs on your Kenerate credits; the free plan
covers images, voice and music, video models need a paid plan.

**Can I use another provider?** The skills are written for the Kenerate MCP's tools
(`estimate_cost`, `generate_video`…). The editing toolkit and the craft rules work with anything.

**Does it post to my socials?** Only if you ask. The MCP can make share links and post to accounts
you connected on Kenerate; the skills never post on their own.

**Real people and brands?** Use your own products, footage and faces you have permission for.
`reverse-video` copies a format's rhythm, never someone else's footage, characters or music.

## License

[MIT](LICENSE) · Made by [Kenerate AI](https://kenerateai.com). Star ⭐ the repo if it made you a video.
