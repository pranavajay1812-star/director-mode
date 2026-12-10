# Audio: voice, music, sound effects

Sound is half the film, and it is the user's call. Ask once, in the brief:
"Voice-over? Music? Sound effects? Or the model's native sound, or silent?"

## Order

1. **Voice first** when there is one. Its word timings set the length of every shot.
2. **Picture** cut to the voice.
3. **Music** cut to the picture length (or the picture cut to the music's beats for a
   music-led film).
4. **SFX** last, one per visible action.

## Voice: ElevenLabs v4 through Kenerate

```
pick_voice(use_case="energetic product ad", gender="female", language="English")   # free, returns 3
generate_speech(text, voice="Jessica", engine="elevenlabs-eleven-v4")              # paid, tiny
```

- Write for the ear: short sentences, numbers as words ("twenty minutes"), no em dashes,
  no symbols. About 2.5 words per second for ads, 2.2 for explainers.
- Drafts on `elevenlabs-eleven-v4-turbo` (half price), final on `elevenlabs-eleven-v4`.
- Other languages: write the line in that language; v4 and v3 are multilingual.
  `dub_video` translates a finished video's voice.
- A face that speaks the voice-over: `talking_avatar(image_url, audio_url)`.

## Music: Ken Music 1.5

```
generate_music(prompt="warm lo-fi beat, 92 BPM, soft keys, vinyl crackle, builds at the end",
               engine="ken-music-1.5", instrumental=true, seconds=30, title="Brew launch bed")
```

- Ken Music 1.5 treats `seconds` as a target. Need an exact length (a 15 s ad)? Use
  `elevenlabs-music-v2.5`, or trim and fade the Ken track in the edit.
- Songs with vocals: give `lyrics` and `vocal: "female" | "male"`; any language.
- Under a voice-over the bed sits about 18 dB lower (the `video-edit` mix ducks it for you).

## Sound effects: ElevenLabs SFX

Three routes, in order of preference:

1. **Kenerate SFX tool on the MCP** if your server lists one (check `tool_guide` for a tool whose
   name has "sound" or "sfx"). Use it with the same cost gate.
2. **Kenerate Sound Studio** (kenerateai.com/app/sound, engine ElevenLabs Sound Effects v2,
   0.5-22 s, loops): give the user a ready list of prompts and lengths, they generate there, and
   the files come back via `search` / `fetch` or as downloads.
3. **Native audio**: HappyWan, Ken 2.5, Seedance and Veo make diegetic sound (footsteps, ice,
   engines, crowd) from the prompt. Describe it in the shot prompt.

Write SFX prompts as one physical event with texture and length:
`"short airy whoosh, left to right, 0.6 s"`, `"glass bottle set down on marble, single clean
knock"`, `"crowd gasp then cheer, 2 s"`, `"riser into a deep sub boom, 3 s"`.
Place each effect on the frame the action happens, not on the cut. Fewer is better: one hit
per visible action, a whoosh only on a real move.

## Loudness targets

Social and web: -14 LUFS integrated, true peak -1 dBTP. Voice clear above everything.
The `video-edit` skill measures and normalises; never trust your ears, measure.
