# Exact shifts · PQ2

**[COMPUTED]** The earlier generator omitted k=65 at depth four.
The exact size list through degree 68 is 41, 58, 65, 68. Every larger
integer works too. At modulus 269 the sixteen words for k=65 give
eight distinct translation/inversion classes with one interval vector.

From the project root, run

```sh
source .venv/bin/activate
PYTHONPATH=. python results/2026-12-12-shift-classification/reproduce.py
PYTHONPATH=. python results/2026-12-12-shift-classification/fibres.py
PYTHONPATH=. python tests/test_shift_classification.py
PYTHONPATH=. python tests/test_pell_shadows.py
lean notes/2026-12-12-shift-classification.lean
```

Use the new generator directly with

```python
from src.pell_shadows import allowed_sizes, history_support, pell_history

history = pell_history(4)
print(allowed_sizes(history))  # (41, 58, 65, 68)
points = history_support(history, word=0, k=65)
```

**[COMPUTED]** [checks.json](checks.json) records three exhaustive finite checks.

* Through total degree 35 the script recomputes legal shifts from direct
  prefix inequalities, trying all ordered pairs a<b whose sum still
  fits and branching over both orientations. No degree pruned here can
  later decrease. This gives 5,282 oriented nonempty histories plus
  the root and 206,037 positive-shift comparisons. For each allowed
  size m≤h+4, take the first occupied index in every residue modulo m.
  Since the prefix is monotone on each residue, these are exactly the
  points where its m-step difference is one. Bit shifts compute the
  difference sets for all 187,242 ordered size pairs. SC1 predicts
  the outer holes and the required central intervals.
* Through total degree 19 the script tries every nonempty list meeting
  the SC3 spacing condition, retaining invalid intermediate histories.
  There are 1,316 lists, including 127 with equality at the last round.
  Of these lists 141 work and 1,175 fail. Prefix inspection, the history
  validator and direct integer evaluation at a power-of-two base agree.
  The base exceeds 3^depth+1, so even signed coefficients cannot hide
  a disagreement with 0/1 digits at the first differing position.
  One orientation per ordered list suffices by the squared-norm identity.

* Without any spacing filter, 17,710 nonempty ordered factor lists of
  total degree at most 22 give 362 successes and 17,348 rejections.
  Direct prefix evaluation and the packed check agree with SC4 sorting.
  For every success all sizes through the total degree match direct
  tests. Use `product_sizes(factors)` to allow arbitrary order. The
  result is empty when the product cannot work at any positive size.

### Independent reconstruction

**[COMPUTED]** [fibres.json](fibres.json) compares generated sets
with an inverse distance search. For k=7, 17, 41, 65 on the line it
found respectively 2, 4, 8, 8 classes. To see why both branches of
the search suffice, place the two endpoints 0 and D first. The largest
distance still unexplained must reach an endpoint from an unplaced
point, since any distance involving that point is bounded by one of
its distances to the endpoints. Hence a largest remaining distance d
requires d or D−d as a point. Subtract all new distances, rejecting
only multiplicity deficits. The placed set determines the remainder
so repeated visits can be skipped.

On the circle fix the largest occupied lag and put one realizing
pair at zero and that lag by a translation and optional reversal.
Every other point must have allowed distances to both. Enumerate all
subsets of the surviving positions of the required size, using
`src/homometry.py` for the full ICV and orbit test. At n=42 this
checked 2,035,800 completions and found three classes for the nine-point
example. At n=59 it checked 19,448 and found two, as SC5 predicts.

**[PROVED]** See [SC1–SC5](../../notes/2026-12-12-shift-classification.md)
and [review](../../notes/2026-12-12-shift-classification-review.md).
Lean reports only `propext`, `Classical.choice` and `Quot.sound` for
`outer`, `central`, `recover`, `short_witness` and `unwrap`.
