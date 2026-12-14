# Three classes on the circle, two on the line

[Explore the triples](explore.html) · [Proof](../../notes/2026-12-12-third-arrangement.md) · [Review](../../notes/2026-12-12-third-arrangement-review.md)

**[PROVED]** At each n=3m with m≥8, this construction gives 3φ(m)/2
different interval vectors with exactly three nine-point classes apiece.
Here φ counts the integers from 1 to m that are coprime to m. The
stride-one example comes from a line pair and a third cyclic partner.
The proofs use two signed factor flips and a finite search reduced to
15 circle sizes. They give a construction, not a census of all triples.

**[COMPUTED]** The nine vectors and 27 canonical representatives at
42 are in [mod42.json](mod42.json). Each pair of stride labels u and
14−u gives the same vector. Translations and reflections can change
the coordinates of a representative in that file. The interactive
diagram starts at the original representatives. Select distance 10
to see the pair 0 and 32 in the third set.

From the repository root run

```sh
source .venv/bin/activate
python tests/run_tests.py
PYTHONPATH=. python tests/test_third_arrangement.py
PYTHONPATH=. python results/2026-12-12-third-arrangement/reproduce.py
lean notes/2026-12-12-third-arrangement.lean
```

[certificate.json](certificate.json) gives the strip difference counts,
the search sizes and the number of classes recovered. The first search
subtracts distances from the interval vector. The second reconstructs
the column multiplicities and tries all possible lifts, comparing bit
intersections. See TA2 for the completeness of both reductions. Each
method is checked against the canonical representatives computed by
the unchanged reference library. In the certificate the 45 reduced
fibres require 74,965 search nodes and 45,198 candidate lifts, with
the latter pooled over three strides per size. Every eligible stride
through m=22 is checked against the reference interval vector and its
partner stride. All 198 distinct vectors in this range are available
in the local diagram.

Lean checks the strip inequality, the two column profiles, the row
involution and the final gap inequalities. The largest axiom list
reported is `propext`, `Classical.choice`, `Quot.sound`.
