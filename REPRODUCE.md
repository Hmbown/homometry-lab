# Check the experiments

Start in the directory that contains this file. The switch experiment and four linked activities work by opening [index.html](index.html) directly. No server or package installation is needed for those.

## A small calculation with Python alone

Use Python 3.12. These examples work without third-party modules.

```sh
python3 src/pell_diffraction.py
python3 src/triangle_tie.py
python3 tests/run_tests.py
```

The first command exhausts all 495 four-site rows. It checks how many give the same simulated diffraction intensities, and how many survive a three-site constraint. The second checks the two circles at 4:27. Their 84 triangles agree shape by shape, but the numbers of fully occupied four-site windows are 2 and 1. The last command runs the ten reference checks.

To compute the example from the film by hand or in a Python shell, compare all 21 differences, keeping repeated values.

```python
from itertools import combinations
from src.pell_shadows import support

def distances(row):
    return sorted(b - a for a, b in combinations(row, 2))

a, b = support(2, 0), support(2, 1)
print(a, b)
assert distances(a) == distances(b)
print(distances(a))
```

## Full reproduction

The commands below use a POSIX shell, Python 3.12 and a C++17 compiler named `c++`. Install Node.js to run the JavaScript comparison tests. Install FFmpeg with ffprobe for the optional film and audio checks. The optional drawing checks use macOS fonts. The computational checks do not need a graphics card.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH=.
python -m unittest discover -s tests -v
python results/2026-12-13-pell-match/verify.py
```

Allow several minutes and keep Python assertions enabled. The last command recomputes the two columns for all candidates in Python and C++, checks both sorts, compares with the [stored results](results/2026-12-12-scaling/panels.json), then examines every pair tied on the first reading. The expected output is in [verification.txt](verification.txt). To inspect how the two templates were chosen, see [the search and its limitations](results/2026-12-13-pell-match/README.md).

## What can be checked separately?

| Question | Start here |
| --- | --- |
| What does each switch reverse? | [Construction](notes/2026-12-12-pell-shadows.md) · [Checks](results/2026-12-12-pell-shadows/README.md) |
| Where does the third arrangement at modulus 42 come from? | [Nine-point triples](results/2026-12-12-third-arrangement/README.md) |
| Why do the 128 examples need two measurements? | [Measurement model and exhaustive search](results/2026-12-12-minimum-measurements/README.md) |
| Can we identify the word directly on a line? | [Argument](notes/2026-12-13-pell-line.md) · [Decoder](src/pell_line.py) · [Certificate tests](tests/test_pell_line.py) |
| What changes when we connect the ends? | [Extra triples at the join](results/2026-12-13-pell-join/README.md) · [Sufficient circumference](notes/2026-12-13-pell-sharp.md) |

The dated notebooks preserve intermediate failed templates as well as successful ones. In particular, S23-a and S23-b each left a tie. S23 is the final pair. Status tags in these notes distinguish computed results, proof arguments and unresolved questions. References to separate reviews mean internal adversarial checks.

## Selected lemmas in Lean

With Lean 4.34.1 installed, the following checks the included Lean files. The [toolchain file](lean-toolchain) selects that version for elan users. These files verify individual lemmas. The computer-assisted line argument also relies on the written proof and the Python certificate.

```sh
for file in notes/*.lean; do lean "$file" || exit 1; done
python -c 'from src.pell_line import certificate; print(certificate())'
```
