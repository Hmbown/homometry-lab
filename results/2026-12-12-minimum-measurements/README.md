# PQ4 · Distinguishing 128 arrangements

[Open the interactive decoder](explore.html) · [Proof and scope](../../notes/2026-12-12-minimum-measurements.md) · [Independent review](../../notes/2026-12-12-minimum-measurements-review.md)

**[COMPUTED]** All candidates have the same pair distances. Each test
counts distinct three-element subsets, with reflected copies included.
In [the circle codebook](circle-codes.csv) first=368 leaves words
42, 75 and 126. Their second counts are respectively 381, 382 and
388. The seven-bit string is a separate way of identifying a word.

| Model | 3769-circle | Line |
|---|---|---|
| Minimum exact triple counts | 2 | 2 |
| First offsets | 0, 903, 1840 | 0, 394, 2229 |
| Second offsets | 0, 109, 2299 | 0, 764, 1578 |
| Distinct first / second answers | 59 / 39 | 46 / 45 |
| Pairs tied after both | 0 of 8,128 | 0 of 8,128 |
| Minimum binary answers | 7 | 7 |
| Safe integer error per threshold input | ±4 | ±5 |

Each yes answer is 1. The circle tests in codebook order are

| Offsets | At least | Largest no | Smallest yes |
|---|---:|---:|---:|
| 0, 338, 1632 | 329 | 240 | 417 |
| 0, 99, 676 | 398 | 357 | 439 |
| 0, 82, 618 | 458 | 433 | 482 |
| 0, 24, 58 | 498 | 488 | 508 |
| 0, 10, 24 | 650 | 642 | 657 |
| 0, 1, 9 | 943 | 936 | 950 |
| 0, 1, 5 | 1069 | 1064 | 1074 |

[panels.json](panels.json) includes both trees, the output polarities
needed for XOR decoding and a four-point upper bound. See also the
[line codebook](line-codes.csv). No single four-point minimum is asserted.

**[PROVED]** At any odd prime, one exact real bispectrum component in
addition to the known distances and cardinality identifies the T/I class.
**[COMPUTED]** The [frequency-98 intervals](spectrum.csv) use units of
0.001. Expand each end by 22,000 in these units for bounded error. Only
the 128 named candidates are covered by this numerical tolerance.
The other two methods also require this candidate promise at 3769.

## Replay

Use the repository environment with NumPy and mpmath. Run from the root
without Python optimization flags.

```sh
source .venv/bin/activate
R=results/2026-12-12-minimum-measurements
python tests/run_tests.py
PYTHONPATH=. python "$R/scan.py"
python "$R/recheck.py"
PYTHONPATH=. python "$R/reproduce.py"
python "$R/embed.py"
PYTHONPATH=. python tests/test_minimum_measurements.py
lean notes/2026-12-12-minimum-measurements.lean
ruff check src/minimum_measurements.py tests/test_minimum_measurements.py "$R"/*.py
```

The first scan resumes [circle](circle.json) and [line](line.json) blocks
if source and input hashes match. To force a fresh run without deleting
anything, copy scan.py to an empty temporary directory and run that copy
from the same root with PYTHONPATH=. The [independent check](independent.json)
always recomputes everything. The two scans take about 11 and 21 seconds
locally. The panel replay checks fixed count witnesses, regenerates the
threshold trees and bounds each phase-sensitive reading. The witness
search itself was exploratory. No optimality in span, frequency, or
noise tolerance is claimed.
