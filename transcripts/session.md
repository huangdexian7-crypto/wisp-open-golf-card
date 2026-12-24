# Session Transcript — Wisp Open Golf Card

Date: 2026-12-24

## Brief

Make a make.fun work: a playable single-file golf game with aiming, power,
hitting the ball, and a multi-hole scorecard. Same bundle structure as the
sibling work: LICENSE (MIT), README, `main.py`, `game/index.html`, and this
transcript.

## Design decisions

- **Course**: 9 hand-designed holes (Par 3–5, total Par 35), each with its
  own tee, green, sand traps, water hazards, and trees, so the scorecard
  actually tells a story across the round.
- **Aiming & power**: drag back anywhere on the course (slingshot style) —
  the dashed arrow shows direction and power, release to shoot. Keyboard
  alternative: arrow keys aim, hold Space to charge. Touch works via pointer
  events.
- **Physics & hazards**: rolling friction, wall bounces, tree collisions that
  reflect the ball, sand that kills roll speed, water that costs a penalty
  stroke and replays from the shot start, and per-hole wind that bends long
  shots. The cup only captures the ball below a speed threshold, so putts
  must be soft.
- **Scorecard**: a live table under the course shows Par, strokes per hole,
  running total, and score relative to par (E / +2 / −1). Each hole ends
  with a callout (Eagle / Birdie / Par / Bogey), and hole 9 ends with a
  final result banner.
- **Tech**: one self-contained HTML file, Canvas 2D, no external assets, no
  build step. `main.py` serves `game/` locally and has a `--check` mode that
  validates the bundle.

## Verification

- `python3 main.py --check` — bundle completeness and self-containment.
- Inline JavaScript extracted and syntax-checked with `node --check`.
- `main.py` byte-compiled with `python3 -m py_compile`.
