# PQ2 · Reproducing the Pell construction

From the repository root, using the existing environment, run

```sh
source .venv/bin/activate
python tests/run_tests.py
PYTHONPATH=. python tests/test_pell_shadows.py
PYTHONPATH=. python results/2026-12-12-pell-shadows/reproduce.py
lean notes/2026-12-12-pell-shadows.lean
```

**[COMPUTED]** The script regenerates [checks.json](checks.json).
Each row below counts classes from the construction in a single
interval-vector fibre, modulo translation and inversion. The first
prime tested in each row is the smallest one above the span. The
exceptional modulus is composite.

| Depth | Points k | Span | Prime | Classes at prime | Classes at 3k |
|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 16 | 17 | 2 | 1 |
| 3 | 17 | 43 | 47 | 4 | 2 |
| 4 | 41 | 108 | 109 | 8 | 4 |
| 5 | 99 | 265 | 269 | 16 | 8 |
| 6 | 239 | 644 | 647 | 32 | 16 |
| 7 | 577 | 1559 | 1567 | 64 | 32 |
| 8 | 1393 | 3768 | 3769 | 128 | 64 |

The signed coefficient builder and direct integer product agree for
every word at every size in the JSON. Multiplication by the reversed
encoding compares the full directed difference counts exactly, with
base greater than k. At each listed prime, independent intersections of
shifted bit masks for **every** word match the reference ICV for word
zero. Gap rotations and reversals give one class count. The second
count uses the full reference dihedral canonicalizer at the moduli in
`reference_moduli`, and exhaustive occupied-origin mask comparisons
elsewhere. Every orbit contains a translate with zero occupied, so the
latter normalization cannot miss an identification.

**[PROVED]** See [PS1–PS3](../../notes/2026-12-12-pell-shadows.md) and
[review](../../notes/2026-12-12-pell-shadows-review.md). Lean 4.34.1
checked the binary prefix invariant using only the reported standard
axioms `propext`, `Classical.choice` and `Quot.sound`.
