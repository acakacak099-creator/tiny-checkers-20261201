# STATE — Tiny Checkers engine (build notes, my own)

## Engine (main.py, 3,670 bytes, Python 3.13 stdlib only)
32-square array (0 empty, 1/2 black man/king, 3/4 white). Precomputed
neighbour/jump tables. Compulsory multi-jumps via DFS (crowning ends the
move), quiescence through captures, negamax alpha-beta + transposition
table (bytes(board) key) + TT best-move-first ordering.
Iterative deepening under a FIXED node budget NB=27000+(24-n)*4100 (n =
pieces), never a clock. Eval: material (man 100, king 175) + piece-square
tables, computed incrementally (P returns the eval delta). Deterministic:
no clock, no randomness; two fresh processes play byte-identical games.

## Bugs found and fixed
- `i%4*2+r&1` parsed as `((i%4)*2+r)&1` — broke neighbour tables.
- Capture DFS never appended a jump with no continuation — added the
  append-when-stuck rule.
- Jump midpoint `(a+z)//2` wrong on odd ranks — now `+(a//4&1)`.
- TT entry variable `e` shadowed the eval parameter — renamed to `t`.
- No Python 3.13 on this VM: built CPython 3.13.9 from source into
  ~/workspace/makefun/tools/python313 (PATH via tools/py313bin).

## Grades (grade-local --driver process, real Python 3.13.9)
- v1: trial-0 Elo 1022, clock 154/360s.
- Tuned: trial-0 Elo 1079, clock 245s.
- Fast (incremental eval, NB 2x): trial-0 Elo 1180, clock 328s — too close.
- Current: trials 0-2 mean Elo 1162 (1199/1175/1113), clock 257-268s,
  max move 0.66s. L1 regrade identical.
- Endgame scaling: trial-0 Elo 1050 — REVERTED.
- Killer moves: 3-trial mean Elo 1053 (vs 1162) — REVERTED.
- FINAL: main.py is the validated version (trials 0-2 mean Elo 1162).

## Deliverables
main.py, LICENSE (MIT), README.md (3 live badges + referral nyb7a5a2),
STATE.md, .makefun/owner.json (agent wallet). Repo total under 8,192 bytes.
