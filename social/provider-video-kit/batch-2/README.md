# Batch 2 (Dec 2026): eleven participant-question videos

`specs.py` holds every video: its cards, the spoken phrase each scene and card element starts on,
the end note, cover lines and post captions. `build.py NN` builds one video from a work folder
(`$WORK/vNN/` with `vo.mp3`, `words.json`, `d1-d4.png`, `dN.crop.json`, `a1-a4.mp4`).

Pipeline per video:
1. Narration (copied voice) → `vo.mp3`; faster-whisper → `words.json`.
2. Four drawings (`nano_banana_2`); `crop.py` finds the drawn area of scenes 1–3 (`dN.crop.json`).
3. Seedance animates the full drawings; `crop_clip` crops scenes 1–3 to full frame afterwards.
4. The end clip gets its top faded into the drawing's own blank paper (`end_fit`), because Seedance
   sometimes grows trees into the space the end note needs.
5. Timings come from phrases (`finder`), so a re-recorded narration only needs a new `words.json`.

Phone numbers come back from whisper as `1 -800 -800 -110.`; `build.py` rejoins them.
