# Two clues for 4,194,304 arrangements

[Try it with four circles](circles.html) · [Exact results](../2026-12-12-scaling/panels.json) · [Verifier](verify.py) · [Search log](search.txt)

**[COMPUTED]** Imagine a circle with dots on it. You know every
distance between two dots, including how often each distance occurs.
There are still millions of possible arrangements. You can make two
more observations. Each time, put down a template with three holes
and count how many ways all three holes land on dots. You may turn
the template or flip it. Count each three-dot subset once.

## The small version

**[COMPUTED]** Our four depth-3 examples have 17 dots on a circle
with 47 positions. The distance lists for all 136 pairs are identical.
Try triples with equal gaps, first two steps and then seven steps.

| Circle | Two steps | Seven steps |
|---|---:|---:|
| A | 0 | 2 |
| B | 1 | 2 |
| C | 1 | 3 |
| D | 0 | 3 |

One match for the first clue means B or C. Three matches for the
second means C or D. Only C fits both. The interactive example lets
you take either clue first and inspect each match. The reference
test checks every triple in all four arrangements up to rotation
and reflection.

## The depth-23 result

**[COMPUTED]** Two fixed templates distinguish the standard S23 list
on the first prime circle above its diameter. There are 768,398,401
points per word, diameter 2,080,136,519 and modulus 2,080,136,521.
The list fixes the high bit to zero to quotient by reflection.

| Template | Positions measured from zero | Different answers |
|---|---|---:|
| First | 0, 606441260, 1414893430 | 3,286,820 |
| Second | 0, 615742933, 1414478785 | 3,222,322 |
| Together | Ordered pair of counts | **4,194,304** |

The first count leaves 1,120,985 unordered pairs of distinct words
tied. The second count splits every such pair. Both old panels still
exist as S23-a and S23-b. Their two exceptional pairs now read as follows.

| Former panel | Word | First | Second |
|---|---:|---:|---:|
| S23-a | 2156116 | 195657256 | 199336931 |
| S23-a | 2156216 | 195673211 | 199337781 |
| S23-b | 1752804 | 201170806 | 204949221 |
| S23-b | 1753058 | 201180812 | 204952860 |

**[COMPUTED]** Two suffice on each tested first-prime S list from depths
2 through 23. The guarantee depends on the promised list.

**[OPEN]** Neither
minimality at S23 nor a two-count rule for all depths follows. No
claim is made about additional arrangements outside the list.

## Verification and lookup

From the repository root, with assertions enabled, run

```sh
source .venv/bin/activate
export PYTHONPATH=.
python results/2026-12-13-pell-match/verify.py
python results/2026-12-12-scaling/decode.py S23 195657256 199336931
python -m unittest tests.test_pell_match
```

The verifier recomputes every count using Python block intersections
and the C++ reflected expansion. It compares entire columns, checks
the saved hash, sorts both packed and unpacked count pairs and also
checks every tie on the first reading by direct comparison on the
second. A scalar count verifies the former exceptions. The lookup
above returns word 2156116. Replay does not require a search.

## How we found the templates

**[COMPUTED]** The previous near misses differed only in low bits.
Split the words into 4,096 consecutive blocks of 1,024. For each
candidate template, record every tied pair inside each block. Within
a block, index each tied pair by the templates that have it. Any two
templates sharing a tied pair are disqualified immediately. A pair
that passes this filter still needs a full check across blocks.
The weights and cutoffs in the search affect which templates we try.
They play no part in verifying the winning pair.

The run stopped after generating 2,800 templates and retaining 2,517.
The successful probes were proposals 2,698 and 1,420 in one-based
order. The log uses zero-based retained indices 2425 and 1284.
Its four pattern numbers are consecutive gaps, so add each second
gap to its first to obtain the offsets above. The two probes had
individual search costs 12,651,513 and 12,612,125. Neither was the
individual minimum of 10,068,354. This is one reason to compare
actual shared ties.

Optional discovery replay, using local temporary files and up to
several GB of RAM, takes minutes. Workers process a batch independently
and results are merged in proposal order. The final argument names
a fresh log of the generated gaps and costs, flushed every 100 trials.
The run can be repeated from seed 203. Stop at 2800 to replay the
observed prefix. The command below uses the original cap.

```sh
c++ -std=c++17 -O3 -Wall -Wextra src/pell_match.cpp -o /tmp/pell-match-search
/tmp/pell-match-search 203 5000 4 /tmp/pell-match-proposals.txt
```
