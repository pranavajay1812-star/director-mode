---
name: ads-marketing
description: >
  Plan and produce a video ad campaign through Kenerate: angles, scripts, a shot plan, 3-10
  variants across hooks, formats and platforms (Meta, TikTok, YouTube, LinkedIn), product
  shots that keep the product exact, voice, music, captions and a naming system for testing.
  Use for "ad campaign", "video ads", "performance creative", "ad variations", "A/B test
  creatives", "Meta ads video", "product commercial", "brand film", "promo for my store".
---

# Ads and marketing videos

A campaign is a few **angles**, each made in a few **hooks** and **formats**. You produce a
small matrix, not one perfect film.

## 1. Strategy (one screen)

- **Offer:** product, price, the deal, the landing page.
- **Buyer:** one sentence. What they feel before and after.
- **Angles** (pick 2-3): pain relief · aspiration / identity · social proof · price / value ·
  comparison (vs. the old way, never a named competitor's product without facts) · urgency
  (only if real) · founder story · how it's made.
- **Proof the user can stand behind:** reviews, numbers, awards. Nothing invented.

## 2. Formats that Kenerate makes well

| Format | How | Default model |
|---|---|---|
| Product hero / packshot | Nano Banana 3 frame from the product photo → slow orbit or push-in | HappyWan, Seedance 2.5 for 4K |
| UGC creator | see the `ugc-ad` skill | HappyWan / talking_avatar |
| Problem → solution mini-story | 4-6 shots, voice-over | HappyWan |
| Before / after | two frames, split screen in the edit | HappyWan |
| Kinetic text ad | type over b-roll (`motion-type`) | HappyWan 480p for the b-roll |
| Swap the product into a scene | `genjutsu_video` (swap-object) on stock-like footage | HappyWan engine |
| Lifestyle cinematic | multi-shot, music-led | Seedance 2.5 |

## 3. Script template (15 s)

```
0-2   HOOK      <picture> + on-screen line
2-5   PROBLEM   <shot>
5-10  PRODUCT   <2 shots, product exact>
10-13 PROOF     <review / number on screen>
13-15 CTA       <offer + action>, logo last 1 s
```

## 4. Variant matrix

```
angle      hook          format        ratio   platform
pain       result-first  talking head  9:16    TikTok, Reels
pain       wrong-way     voice-over    4:5     Meta feed
aspiration POV           kinetic text  9:16    Reels
```

Shared shots are generated once and reused; only new hooks and end cards cost extra. Show the
estimate for the whole matrix (itemised), get one yes, then produce.

Naming: `<brand>_<angle>_<hook>_<format>_<ratio>_v1.mp4`. Also deliver a `CAMPAIGN.md`: each
variant's hook, script, model, credits and the primary text / headline for the ad manager.

## 5. Rules

- Product visible and recognisable by second 3. Logo small, last.
- Captions on everything (most feed video plays muted).
- One CTA per ad. Real prices and offers only.
- Respect trademarks and likeness: no celebrities, no other brands' logos, no "as seen on" claims
  the user can't prove. Check platform rules for AI-generated people and label where required.
- Ads for regulated things (health claims, finance, alcohol) need the user's own compliant copy.

## 6. Hand-off

`post_to_social` / `make_share_link` exist on the MCP, but posting is the user's decision:
only when they ask, and only to the accounts they name.
