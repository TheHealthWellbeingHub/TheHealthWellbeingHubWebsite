# Batch 3 (Jan 2027): nineteen participant-question videos

Same pipeline as `../batch-2/README.md`, with three additions:

- `plan.py` holds every script, scene and animation prompt, so the requests are generated, not hand-typed
  (`vx.py 01 02` prints the animation requests from the drawing job ids in the ledger).
- `specs.WFIX` corrects runs of words whisper mishears (it wrote "Cancel to support" for "Cancelled a support",
  "Agent W" for "H and W"); `build.py` swaps them in before timing and captions, keeping each word's timing.
- Words whisper splits with a leading dash ("agency -managed", "0433 -604 -507") are joined back into one caption word.

Scripts and the review "Check" lines: `../batch-3-scripts.md`.
