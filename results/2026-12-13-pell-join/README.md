# How to keep a match from sneaking across the join

**[PROVED]** Consider one of our four 17-dot rows, with positions
numbered from 0 to 46. No two marked dots on the row are 41 steps
apart. Now join the ends. Look for triples with gaps 1, 5 and 41
around the circle, in either direction. The gap of 41 **has to**
cross the join. If it stayed on the row, we would have found the
impossible pair. So the other two gaps still fit on the row. The
same argument works for gaps 1, 29 and 17 because 17 is missing too.

**[COMPUTED]** The counts for A, B, C and D are respectively (5,1),
(6,1), (6,3) and (5,2). Each pair identifies a different circle.
These are different clues from the [interactive puzzle](../2026-12-13-pell-match/circles.html).

**[PROVED]** [PM1 and PM2](../../notes/2026-12-13-pell-missing.md)
give the missing distances at every depth and explain why a missing
closing gap prevents extra matches. If we limit ourselves to such
shapes, at least one must use the number of dots or twice that number
as its closing gap. [Review](../../notes/2026-12-13-pell-missing-review.md).

**[COMPUTED]** The [witnesses](../../src/pell_join.py) cover depths
2 through 14 on the first prime circles. The depth-14 circle has
746,653 positions. The two shapes have consecutive gaps (33,687,
437,159) and (61,366, 409,480). Each leaves 275,807 positions in
the closing gap. Both the circular block counter and a direct count
by shifts on the line give the same answers on all 8,192 candidates.
All answer pairs are distinct. The direct method evaluates each
signed product at 2 and uses its binary digits as the indicator by PS2.

**[COMPUTED]** The depth-12 trial (15,226, 65,564) and (2,423, 31,046)
left words 1,144 and 1,149 tied at (6,334, 11,713). The wider search
found a different pair that works. At depth 15 the candidate shapes
(420,208, 716,532) and (564,502, 572,238) give 16,383 distinct pairs
for 16,384 candidates. Words 533 and 1,566 both give (73,321, 71,254).
The depth-15 run below stopped after 18,000 draws.

**[OPEN]** The search uses a bounded set of retained shapes. A failed
run only rules out the combinations it checked. The unrestricted
[two-count results through depth 23](../2026-12-13-pell-match/README.md)
still hold. Neither observation settles the all-depth question.

## Verification and search

From the project root, run

    export PYTHONPATH=.
    python results/2026-12-13-pell-join/missing.py
    python src/pell_join.py
    python -c 'from src.pell_join import verify; print(verify(15, ((420208,716532),(564502,572238))))'

Optional bounded discovery runs use a prime order supplied by the caller.
Each output row gives depth, order, zero-based draw, tied pairs and
four gaps. The finite witnesses can be checked without running the search.
Equal-score ordering may depend on the C++ standard library. A budget
exhausted with no solution gives exit status 1.

    c++ -O3 -std=c++17 -Wall -Wextra -Isrc src/pell_join_search.cpp -o /tmp/pell-join
    /tmp/pell-join 12 128111 893 5000 650 50
    /tmp/pell-join 13 309269 993 8000 900 100
    /tmp/pell-join 14 746653 893 15000 650 50
    /tmp/pell-join 15 1802597 993 18000 900 100
