# Writing shots that video models get right

## One shot, one idea

A clip prompt describes one shot: **subject + action + camera + light + mood + sound**.
Two actions or two locations in one prompt come back as a mush or a collage. Need two beats?
Make two shots. (Seedance 2.5 can do "Shot 1 / Shot 2" multi-shot in one clip; use it on
purpose, not by accident.)

```
[subject]   a woman in her 20s in a lime hoodie, holding a matte black water bottle
[action]    unscrews the cap and takes a long sip, then grins at camera
[camera]    handheld selfie angle, slight push-in
[light]     window light from the left, warm late afternoon
[style]     shot on a phone, natural skin, no filter look
[sound]     ice clinks, she says "okay, this is actually cold" (models with sound)
```

## Image-to-video beats text-to-video for anything that must look right

Products, faces, logos, packaging, a specific room: make the **start frame** with
`generate_image` first (GPT Image 2.6 for text and people, Nano Banana 3 to keep a product
exact from photos), then animate it. With `image_url`, describe the **motion only**; repeating
the scene description fights the frame.

## Consistency across shots

- Same start frame or the same reference images for every shot of a character or product.
- A saved character (`save_character`) or brand kit (`save_brand_kit`) carries the face, logo
  and colours into later calls.
- Write a one-paragraph "bible" (character, wardrobe, palette as hex, lens, light direction) and
  paste it word for word into every prompt. Change only the action and camera.
- Continuous action across clips: extract the last frame of clip N and use it as the start
  frame of clip N+1 (`video-edit` has the command), or use the model's video-extend.

## Camera vocabulary that works

push-in, pull-out, slow dolly left/right, orbit around, crane up, top-down, low angle hero,
handheld, locked-off tripod, whip pan (as a transition), rack focus, macro close-up, POV,
drone fly-over, tracking shot behind the subject. Pick **one** per shot.

## Text in video

Video models still misspell. Put exact words on screen in post (`motion-type`), not in the
clip prompt. If the start frame has text (a poster, a label), make it with GPT Image 2.6 and
keep the camera move gentle so it stays readable.

## Dialogue and lip-sync

Models with sound (HappyWan, Ken 2.5, Seedance 2.x, Veo 3.1) speak a line in quotes:
`she says in English, "This changed my mornings."` Keep each line under ~12 words per 5 s shot.
Models talk faster than people (an idea from the video-factory skill): lock the exact words,
and for long reads use `generate_speech` + `talking_avatar` instead.

## Negative space

Say what must stay: "the bottle label stays unchanged", "keep her face identical to the
reference". There is no negative prompt on most Kenerate video models; describe the wanted
state instead of the unwanted one.

## Review checklist for every clip

hands and fingers · faces between frames · product shape, logo and label · text · physics
(liquids, fabric) · motion matches the brief · the first frame is strong enough to be the hook ·
no watermark-like artefacts. Fix with a changed prompt or a new start frame, not a blind re-roll.
