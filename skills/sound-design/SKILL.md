---
name: sound-design
description: >
  Give a video its sound through Kenerate: ElevenLabs v4 voice-overs (pick_voice, 70+
  languages), Ken Music 1.5 songs and beds, ElevenLabs sound effects, native model audio, then
  a measured mix (voice on top, music ducked, one SFX per action, -14 LUFS). Use for "add
  voiceover", "voice for my video", "background music", "soundtrack", "jingle", "sound effects",
  "SFX", "whoosh", "make it sound better", "dub it", "music video", or when a film is silent.
---

# Sound design

Only add what the user asked for. Ask once: "Voice-over? Music? Sound effects? Native sound,
or silent?" Details and prompt examples are in `../director/references/audio.md`.

## Voice-over (ElevenLabs v4)

1. Script written for the ear (short sentences, numbers as words, ~2.5 words/s for ads).
2. `pick_voice(use_case, gender?, accent?, language?)` (free) → show the 3 voices → user picks.
3. `estimate_cost` → `generate_speech(text, voice, engine="elevenlabs-eleven-v4")`.
   Drafts: `elevenlabs-eleven-v4-turbo`. Expressive tags (`[whispers]`, `[laughs]`):
   `elevenlabs-eleven-v3`.
4. Split long scripts per scene (one file per beat) so re-recording one line is cheap and each
   shot can be cut to its line.
5. Another language: write the script in it; for a finished video, `dub_video`.

## Music (Ken Music 1.5)

`generate_music(prompt, engine="ken-music-1.5", instrumental=true, seconds, title)`.
Prompt = genre + tempo (BPM) + 2-3 instruments + the shape ("soft intro, builds at 0:10, hit
at 0:12, resolves"). Vocals: `lyrics` + `vocal`. Exact length: `elevenlabs-music-v2.5`.
Never ask for "in the style of <artist>" or a copyrighted song.

## Sound effects (ElevenLabs SFX)

1. Make a **cue list** from the cut: `time | visible action | sound | length`. One cue per
   visible action (a door, a pour, a logo hit, a whip-pan). Most films need 3-8, not 30.
2. Get the sounds:
   - If the Kenerate MCP lists a sound-effects tool (`tool_guide` names it), use it with the
     cost gate. Engine: ElevenLabs Sound Effects v2 (0.5-22 s, loops).
   - Otherwise give the user the cue prompts for Kenerate Sound Studio
     (kenerateai.com/app/sound → ElevenLabs SFX), then pull the results with `search` / `fetch`
     or use files they download.
   - Ambience and foley inside a shot: let the video model make it (describe it in the shot
     prompt; HappyWan, Ken 2.5, Seedance and Veo have native audio).
   - CC0 libraries are fine when the user prefers free (credit the source).
3. Place each effect on the frame the action peaks, not on the cut.

## Mix (local, `video-edit` → `kv.py mix`)

- Voice at full level, music ducked about 18 dB under voice and back up in gaps, SFX just under
  the voice. Fade music in 0.3 s and out 0.8-1.5 s.
- Loudness: -14 LUFS integrated, true peak ≤ -1 dBTP (`kv.py loudnorm`).
- Check by measuring, then listen at the 5 moments that matter (start, first voice line, the
  reveal, the CTA, the end) and tell the user those timestamps.

Cloud-only alternative: `make_montage(clips, music_url, voice_url)` mixes one music track and
one voice (no SFX layer).
