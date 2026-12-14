# Two exact counts through depth 22

[All panels and hashes](../2026-12-12-scaling/panels.json) · [Decoder](../2026-12-12-scaling/decode.py) · [Proofs](../../notes/2026-12-12-pell-repair.md) · [Adversarial review](../../notes/2026-12-12-pell-repair-review.md)

**[COMPUTED]** Two preselected, ordinary triple counts separate the
entire standard Pell list for each d from 2 through 22 on the first
prime circle above its diameter. Count distinct contained copies of
each offset set, including translations and reflections. The two shapes
are chosen for the depth. The candidate list is promised. Extra partners
in the same distance fibre are outside this guarantee.

| Depth | Candidates | Circle | First shape | Second shape | Joint ties |
|---|---:|---:|---|---|---:|
| 20 | 524,288 | 147,830,791 | 0, 41527074, 90203841 | 0, 44807647, 91939784 | 0 |
| 21 | 1,048,576 | 356,895,047 | 0, 81465998, 177994616 | 0, 99779422, 220323526 | 0 |
| 22 | 2,097,152 | 861,620,777 | 0, 252825864, 586889777 | 0, 238464970, 552840792 | 0 |

The S20-old panel returned (13665951,15506404) for both words.
The new S20 answers are (13899824,12856061) for 319688 and
(13899778,12855998) for 319698. Each of the 64 trials changing
one of the old four consecutive gaps by ±1 through ±8 broke this
tie. Even the best such trial left nine other tied pairs. Scaling
the new S20 gaps by the diameter ratio and rounding to nearest
leaves 9 and 10 tied pairs at S21 and S22 respectively.
[Local and scaling controls](checks.json)

## Proof scope

**[PROVED]** RP1 gives an explicit minimum-span triple separating
each word from the complement of its lower d−1 bits. A single shape
at each depth handles all such pairs on the first prime circle.
The corresponding formula also works on the line. The previous
ST3 argument allowed the witness to depend on the pair.

**[PROVED]** RP2 gives a restriction on candidate patterns when the
modulus is close to (5p+q)/2. In particular at S20 and S21 every
triple with two cyclic gaps of the form Ap+Bq for sufficiently small
|B| fails on words 0 and 1. The thresholds for |B| are 4550 and
10986 respectively. See the [finite state table](obstruction.json).

**[OPEN]** We do not know whether two fixed counts suffice at all
depths. The first unchecked depth in this sequence is 23. We have
not proved that two is the minimum at depths 20–22. Nothing here
asserts noise tolerance or a constant number of binary answers.

## Replay

From the repository root, without Python optimization flags, run

```sh
source .venv/bin/activate
export PYTHONPATH=.
R=results/2026-12-12-scaling
python "$R/reproduce.py"
python results/2026-12-12-pell-repair/verify.py
python "$R/decode.py" S20 13899824 12856061
python "$R/decode.py" S20 13899778 12855998
python "$R/decode.py" S20-old 13665951 15506404
python tests/test_pell_repair.py
python tests/test_scaling.py
python tests/test_minimum_measurements.py
python tests/run_tests.py
lean notes/2026-12-12-pell-repair.lean
```

The first script compares all entries with the independent C++ engine
and checks uniqueness by packed and lexicographic sorts. The second
checks RP1 on both domains, the negative controls, and the RP2 table.
The old S20–S22 data, including all exceptions, remain under keys
ending in -old. The extra solutions are S20-b, S20-c, S20-d and S21-b.

## Discovery, separate from verification

The search stores a bounded list of promising columns. It scores a
column by its tied word pairs, penalizing ties between words differing
only in low bits more heavily. For a new column every pair tied within
it must have unequal values in a partner column. The search checks
that condition directly, rejecting a pair of columns early once it
cannot improve on the current best. The weights and sampled gaps are
heuristics with no completeness guarantee.

The initial broad screen at S20 tried the two old columns, the 64 local
changes and uniform random gaps, keeping up to 1,150 columns. Seed 311
found S20 at zero-based proposal 3084, seed 777 found S20-d at 5055,
and seed 142 did not resolve all ties within 5200 proposals. The later
search concentrates on gaps between one fifth and two fifths of the
modulus and perturbs promising earlier columns. Its inputs follow.
Each batch can be restarted by seed, and progress goes to stderr.
The fixed panel replay is much cheaper and independent of discovery.

```sh
c++ -std=c++17 -O3 src/pell_panel_search.cpp -o /tmp/pell-repair
/tmp/pell-repair 20 147830791 555 900 900 repair
/tmp/pell-repair 20 147830791 666 900 900 repair
/tmp/pell-repair 21 356895047 325 3300 650 repair
/tmp/pell-repair 21 356895047 888 3300 650 repair
/tmp/pell-repair 22 861620777 323 1850 540 repair
```

These batches found S20-b, S20-c, S21, S21-b and S22 respectively.
The program prints consecutive gaps (a,b) meaning offsets (0,a,a+b).
The first S20 batch was rerun with the integrated search. All reported
witnesses were recomputed with the integrated counting code.
