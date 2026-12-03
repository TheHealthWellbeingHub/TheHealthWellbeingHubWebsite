# Provider explainer videos: agreed style

Settled with the user on 1–2 Dec 2026 over seven rounds of feedback on the interpreter
video ("Need an interpreter? You can ask"). Read this before making any new provider video,
so the next batch starts here instead of repeating those rounds.

The build scripts live in [`social/provider-video-kit/`](../social/provider-video-kit/).

## Two accounts, two voices

| Account | Audience | Narrator |
|---|---|---|
| **Provider account** (thehealthwellbeinghub, IG + TikTok) | participants, families, carers | Copied narrator voice: Higgsfield element `6797ceef-3ccf-4312-b0e6-c5525d7faaf8`, `text2speech_v2`, variant `elevenlabs`, `voice_type: element` |
| **Platform account** (thehealthwellbeinghub.io) | providers and their staff | Roxie (ElevenLabs preset), warm read |

Never swap them. Keep the cloned voice's own pace: don't slow it down or speed it up.

## Topics

- Questions participants and families actually ask. Never repeat a topic already in
  `api/_social/library.json`.
- Each video answers one question. The H&W part (languages, phone, "reply in 2 business hours",
  female or male worker) is **optional**: the user said on 2 Dec 2026 "we don't always have to
  mention this". Use it where it fits the topic, and leave it out where the answer is the whole
  point (complaints, privacy, aged care). When used, build it only from the canonical facts in
  `CLAUDE.md`.
- Any line about funding, eligibility or NDIA process gets flagged for human review before
  posting.

## Script shape (about 40 seconds, about 95 words)

1. **Hook question** (spoken, about 3 s), over a drawing of someone with that question.
2. **The answer, in 2–3 short beats.** Each beat gets a graphic card.
3. **A short scene drawing between cards**, so the video alternates drawing → card → drawing.
4. **Optional: the H&W reason**, on a card: languages, phone 0433 604 507, "Reply in 2 business
   hours". Only where it fits the topic (see Topics).
5. **End:** "Save this, and share it with someone who needs it", over the end drawing with the
   paper end note.

Write it in plain words, with short sentences, so it can be read in a second language. Spell the
phone number for speech as "0433, 604, 507" and "H&W" as "H and W".

## Look

**Drawings (the scenes)**
- Realistic graphite pencil drawing on warm beige paper, soft grey shading, a few muted purple
  objects, loose charcoal strokes at the sides. Made with `nano_banana_2` (9:16), using these
  style references: `7cfb3220-50ed-492d-a2c7-8c936d9b52dc`, `d3c4ce8c-e6bf-4c7e-b3a3-d5c5235030f9`
  plus one earlier drawing for the people.
- Queensland setting: palm trees, Queenslander houses, bougainvillea.
- **Scene drawings fill the whole frame.** Only the end drawing leaves the top third blank,
  because the end note sits there. (Blank paper with no text on it looked unfinished.)
  `nano_banana_2` copies the blank top from the style references even when told not to, so crop
  scene drawings to the drawn area (9:16) and upload the crop as the animation's start image.
  Cropping before animating keeps it sharp; cropping the finished video makes it soft.
- No text in any drawing.
- **Drawings move.** Each one is animated with `seedance_2_0`, mode `fast`, 720p, 4–5 s, no
  audio, `start_image` = the drawing's job id. Prompt: "Keep the exact hand-drawn pencil sketch
  style and paper texture, fixed camera, no zoom. [small natural action]. Small natural
  movements only. Nothing new appears."

**Graphic cards (the explanations)**
- Each card makes one idea simple: a title, then 1–3 elements that appear in time with the
  narration (big number, icons in circles, paper tags, a three-step list).
- **Everything centred**: titles, groups, step lists.
- **Paper everywhere, light**: card backgrounds use the AI paper scans in `tex/`, softened to
  30% of their detail ("so you just know it's paper", not raspy). The small cards, tags,
  circles, sticker, end note and tape use the matching `card_*.png` textures, never a flat colour.
- Background colours rotate: lavender (`lav`), dark charcoal (`dark`), beige (`beige`).
- Fonts: Caveat Brush (titles), Patrick Hand (small text), Noto Sans Arabic / Ethiopic for
  greetings.
- Colours: ink `#2B2523`, purple `#7A2A8C`, lavender `#CDB8DD` / `#D9B8F0`, cream `#F2EADC`.
- Keep content above y ≈ 1330 (1080×1920): captions sit at y 1370.
- Simple beats busy. The user rejected a step card with a phone drawing, arrows and a
  three-node chain. The replacement, three rows of one icon plus one short line each, was approved.

**Movement between scenes**
- **Fades only**, 0.7 s, eased, with a small drift (about 5% of the frame) up, left or right
  while fading. The pictures stay full size.
- **No slide-ins or cover wipes** ("too obvious").
- **No zoom-ins anywhere**: no push-ins on drawings, no zoom transitions.

**Captions**
- One short phrase at a time, centred, in a dark rounded pill (`rgba(36,29,27,.93)`), with the
  word being spoken in lavender. Placed at y 1370.

## Sound

- Music: soft felt piano + plucked guitar, about 80 bpm, no drums (`elevenlabs_music_v2_5`,
  instrumental). The same bed can be reused across the series. Music sits at volume 0.13 under
  the voice.
- Narration starts 0.3 s in. Final mix is loudness-normalised to -14 LUFS (true peak -1.5).

## Cover and posting

- Cover: grid style, the same as the rest of the provider grid (`covers2.py` / `covers3.py`).
  The logo is at the top, with a two-line title in Caveat 112 px: line 2 is purple with a
  hand-drawn underline. The drawing goes below on paper. The paper fades in behind the title
  (solid to y 600, clear by y 820), so a full-bleed drawing never sits under the words. The cover is held for 0.5 s at the
  start of the video, so Buffer can pick it with `thumbnailOffset: 250`.
- Every video goes out as three posts: **IG Reel 8:00am**, **IG Story 8:05am** and **TikTok 8:00am**
  (Brisbane time, the next free weekday after the current queue). Provider IG channel
  `6ac701536a5c39ccb64a8708`, provider TikTok channel `6ac701786a5c39ccb64a87f4`.
  - Reel and TikTok use the video with the cover held at the start, `thumbnailOffset: 250`.
  - The Story uses the same full-screen video as the Reel (decided 3 Dec 2026: the framed `kit.story()`
    version made everything too small to read). It has no caption, `type: story` and `shouldShareToFeed: false`.
  - Never IG trial reels. Never a TikTok story. Always `isAiGenerated: false`.
  - Videos are hosted on Higgsfield media (`media_upload` → PUT with `If-None-Match: *` →
    `media_confirm`) and posted by their cloudfront URL.
- **IG caption:** the hook question, then the answer in 2–4 short lines. Add the H&W line only if the
  video has one. End with "Questions? Call The Health & Well-being Hub on 0433 604 507. We reply
  within 2 business hours.", then `#NDIS #NDISAustralia #NowYouKnow #LoganQLD #BrisbaneNDIS` + 2
  topic tags.
- **TikTok caption:** one short hook line + 5 tags (`#NDIS … #NowYouKnow`).
- No em dashes in captions.

## Cost (Higgsfield credits, Dec 2026)

About 55 per video: 4 drawings ≈ 6, 4 animations ≈ 47, narration and music a few. Reusing the
music bed saves a little.

## Things already tried and rejected

| Tried | Why it was rejected |
|---|---|
| Static drawings with text over them | "So different from the other videos": the drawings must move |
| Raspy, heavy paper texture | Too strong; soften to about 30% detail |
| Slide-in / cover transitions, camera pans | Too obvious; use fades with a slight drift |
| Push-in zooms on drawings | No zoom-ins |
| Left-aligned titles | Centre everything |
| Flat-colour cards on textured backgrounds | Cards must look like paper too |
| Busy diagram cards (phone + arrows + chain) | Make it simpler: icon rows |
| Blank paper at the top of scenes with no text | Use the full screen |
