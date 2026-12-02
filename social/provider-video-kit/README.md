# Provider video kit

Code for the provider-account explainer videos. The look it produces, and why, is in
[`docs/provider-video-style.md`](../../docs/provider-video-style.md): read that first.

- `kit.py`: cards, captions and the final compose (fades with drift, captions, music, -14 LUFS, cover hold).
- `cover.py`: the grid-style cover.
- `tex/`: the paper textures (backgrounds and small cards). `music-bed.mp3`: the shared music bed.
- `examples/support-worker/build.py`: a whole video. Copy it for a new topic.

## New video, step by step

1. Script (~95 words, shape in the style doc). Flag funding/eligibility lines for review.
2. Narration: Higgsfield `text2speech_v2`, `elevenlabs`, element voice `6797ceef-3ccf-4312-b0e6-c5525d7faaf8` → `vo.mp3`.
3. Word timings: faster-whisper `base.en` with `word_timestamps=True` → `words.json` (`[{w, s, e}]`).
4. Four drawings with `nano_banana_2` (prompts in the style doc). It tends to leave the top third blank even
   when told not to: crop scenes 1–3 to the drawing (9:16) **before** animating, keep the blank top only on
   the end drawing.
5. Animate with `seedance_2_0` (fast, 720p, 4–5 s, no audio) → `a1.mp4`…`a4.mp4`.
6. In a copy of `examples/support-worker/build.py`: write the cards, set each segment's start/end and the
   times each card element appears, from `words.json`.
7. `python build.py cards` to check the cards, then `python cover.py …` and `COVER=… python build.py`.

Needs: Python 3 with Pillow + faster-whisper, ffmpeg 6, Node with Playwright (Chromium).
No participant data goes in these folders: scenes are invented people.
