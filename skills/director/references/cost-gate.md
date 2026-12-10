# Cost gate

Video credits add up fast. The user must never be surprised by a bill.

## Free calls (use freely)

`get_balance`, `list_models`, `pick_model`, `pick_voice`, `tool_guide`, `suggest_workflow`,
`estimate_cost`, `wait_for_generation(s)`, `get_generation`, `list_generations`, `search`,
`fetch`, `upload_media`, `list_brand_kits`, `list_characters`, `list_social_accounts`.

## Paid calls (never without a yes)

`generate_video`, `generate_image`, `generate_speech`, `generate_music`, `genjutsu_video`,
`talking_avatar`, `motion_control`, `restyle_video`, `dub_video`, `add_subtitles`,
`upscale_video`, `upscale_image`, `make_montage`, `expand_image`, `remove_background`,
`generate_3d` and any other tool that makes something.

## The loop

1. Build the exact arguments you will send.
2. `estimate_cost(tool, arguments)`. It also validates them: a bad id or length comes back as an
   error for free.
3. Show one line per call, or an itemised table plus a total for a batch:

   ```
   #  step                     model         spec               credits
   1  frame x6                 GPT Image 2.6 9:16               90
   2  shots 1-6                HappyWan      5 s · 720p · sound  900
   3  voice-over               ElevenLabs v4 Brian, 58 words     ~4
   4  music bed                Ken Music 1.5 instrumental 20 s   30
                                                         total  ~1,024   balance 8,400
   ```
4. Wait for a clear yes. A yes covers exactly what you showed.
5. Run. Pass an `idempotency_key` (for example `proj-shot3-v1`) so a retry of the same request
   returns the same job instead of charging again. Change the key when you change the request.
6. Anything changes (other model, longer, higher res, re-roll) → estimate again and ask again.

## Never

- Never retry a failed paid call on your own: report the error and ask.
- Never let subagents or background agents call paid tools.
- Never quote a price from memory or from `models.md` as final; quote `estimate_cost`.
- Never re-generate a whole film to fix one shot.

## Saving credits

- Frames before clips: a bad start frame costs 15, a bad clip costs 150+.
- Draft at 480p/720p, finish at 1080p only for the shots that made the cut.
- HappyWan at 480p (75 credits per 5 s) is the cheapest good draft with sound; `elevenlabs-eleven-v4-turbo` halves voice
  drafts; `kenerate/ltx-2.3` makes 45-credit animatics.
- Native audio from the video model can replace separate SFX for ambience.
