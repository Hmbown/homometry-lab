# From chords to selected triple counts

## Known precedents

**[PROVED-LIT]** The musical example is established. Adrian Childs,
[Structural and Transformational Properties of All-Interval Tetrachords](https://www.mtosmt.org/issues/mto.06.12.4/mto.06.12.4.childs.html),
*Music Theory Online* 12.4 (2006), paragraphs 5–9, discusses [0146]
and [0137] and the presence of [037] in the latter. In the voicings
shown, [037] is C, E-flat, G. We measure interval classes on a 12-note
circle. The literal differences in register need not agree. Each
chord contains one pair at each of the six possible nonzero interval
classes. That fact alone does not specify which pitches form a triad.

**[PROVED-LIT]** The wider mathematics is also established.
[Rosenblatt and Seymour, The Structure of Homometric Sets (1982)](https://doi.org/10.1137/0603035)
give a factorization approach to homometric structures. [Jedrzejewski and Johnson](https://arxiv.org/abs/1304.6608)
discuss the musical Z-relation and examples with multiple solutions.
[Mandereau et al., Discrete phase retrieval in musical structures (2011)](https://doi.org/10.1080/17459737.2011.608820)
discuss higher order data allowing reflection in section 3.
[Radcliffe and Scott, Reconstructing subsets of Z_n (1998)](https://people.maths.ox.ac.uk/scott/Papers/reconzn.pdf)
show in Theorem 3 that on a prime circle the full translation 3-deck
determines a set up to translation. That theorem supplies an entire
table of counts. It does not specify two individual shapes for this list.

## The claim in this release

**[COMPUTED]** Fix the [standard Pell list](2026-12-12-pell-shadows.md)
at depth 23, with the highest bit zero to remove reflection. For this
known list we exhibit two fixed ordinary three-element shapes. Count
distinct congruent subsets, allowing reflection. Neither count alone
is injective. Together they give [4,194,304 distinct ordered pairs](../results/2026-12-13-pell-match/README.md).
This is a finite claim. The count of a template can have many digits.
The measurement model supplies exact integers. There is no claim of
noise tolerance, a bound of two bits, or minimality for this example.

**[PROVED]** The all-depth two-count statement used in the companion
notes concerns [the line](2026-12-13-pell-line.md) and the
[sufficiently large circle regime](2026-12-13-pell-sharp.md).
These are in-house proofs. External review and priority remain unestablished.
AI systems assisted with the mathematics, implementation, checks and
presentation. Separate computational checks are distinct from independent
review by a human mathematician.
