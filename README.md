# Homometry Lab

**[Launch the interactive lab](https://hmbown.github.io/homometry-lab/)** · **[简体中文交互实验室](https://hmbown.github.io/homometry-lab/#zh)** · [简体中文说明](README.zh.md) · [Watch the film · 4m 46s](films/homometry-en-1080.mp4) · [Reproduce every check](REPRODUCE.md)

**Six sticks of six different lengths can build two different four-cornered shapes.** Put identical atoms at the corners, and an idealized X-ray detector sees the exact same diffraction spots for both. Put piano keys at the same twelve positions instead, and your ear hears C minor hiding inside only one of them.

That ambiguity is **homometry**: two different structures with the exact same multiset of pairwise distances. Distance lists count how often each gap occurs, and forget which pairs share a corner.

![Two rows of seven dots. Gold arcs mark two pairs a unit apart in each row.](assets/rows.svg)

## Explore interactively (no install)

Open **[the live bilingual interactive space](https://hmbown.github.io/homometry-lab/)** directly in any browser (desktop or phone, English and Simplified Chinese, with procedural upright piano and rhythm audio), or open [index.html](index.html) locally offline.

1. **Six sticks, two shapes:** pull `{0, 1, 4, 6}` apart into six separate lengths, reassemble them into `{0, 1, 3, 7}`, trace individual sticks across both shapes, or print a millimeter-scale cutout sheet.
2. **Your ear vs. an X-ray detector:** drag atoms freely around a 12-position clock while watching simulated X-ray spots, intensity bars, and the Order 6 wave phase update live. Switch between piano chords (and lift D♭ to isolate C minor) and a 12-step rhythm loop.
3. **Four fields, one wall:** how crystallography (Pauling 1930, Patterson 1939), music theory's Z-relation (Babbitt, Forte; bridged to homometry by Callender and Hall 2007), DNA restriction mapping, and modern AI atomic descriptors (Pozdnyakov et al. 2020) all hit the same blind spot.
4. **Flip a switch, break a tie:** toggle 1 to 4 independent Pell switches (7 to 99 dots) keeping every pairwise distance fixed, then use two triangle counts to identify a hidden 17-dot circle out of four look-alikes.
5. **When even every triangle ties:** inspect all 27 triangle shapes across two 9-dot patterns on an 18-step ring where all 36 pairs and all 84 triangles tie, then break the tie with four-in-a-row.

## Additional standalone tools and proofs

| Experiment or guide | Description |
| --- | --- |
| [Main interactive lab](index.html) | Unified bilingual interactive experience (all five chambers plus video theater and printable sticks). |
| [Classic diffraction standalone](results/2026-12-13-pell-crystal/index.html) | Original standalone 12-site crystal and chord workbench. |
| [Four circles standalone](results/2026-12-13-pell-match/circles.html) | Original four-circle triangle puzzle. |
| [The third arrangement](results/2026-12-12-third-arrangement/explore.html) | On a 42-position circle, explore three 9-dot arrangements sharing every pair distance. |
| [One of 128](results/2026-12-12-minimum-measurements/explore.html) | Explore exact counts, 7 binary threshold tests, and a single phase-sensitive bispectrum scalar at modulus 3,769. |

## What is classical, what is ours, and what stays open

* **Classical foundation:** four-dot homometry (`{0,1,4,6}` vs. `{0,1,3,7}`), Z-related chords and the C minor triad ([Childs 2006](https://www.mtosmt.org/issues/mto.06.12.4/mto.06.12.4.childs.html)), diffraction autocorrelation ([Grimm and Baake 2008](https://arxiv.org/abs/0808.0094)), PDF structural ambiguity ([Maffettone et al. 2024](https://doi.org/10.1039/D4FD00106K)), and higher-order correlation reconstruction ([Radcliffe and Scott 1998](https://people.maths.ox.ac.uk/scott/Papers/reconzn.pdf)).
* **Pell switch family (in-house proof, unrefereed):** our [signed-trinomial construction](notes/2026-12-12-pell-shadows.md) gives a uniform $\Omega(n^{0.78644})$ lower bound on homometric family size for every sufficiently large modulus, including primes. This covers a wider range than Lemke, Skiena, and Smith's $n^{0.8107}$ on powers of 13, with a lower exponent.
* **Two-count recovery on this family:** our [computer-assisted line proof](notes/2026-12-13-pell-line.md) shows two fixed triangle counts separate every depth of the standard Pell list on a line (and on [sufficiently large circles](notes/2026-12-13-pell-sharp.md)). At depth 23 (`4,194,304` candidates of `768,398,401` points each), our [dual-engine computation](results/2026-12-13-pell-match/README.md) checks that two fixed counts separate every candidate on the first prime circle. These counts are exact nine-digit integers computed from coordinates, not experimentally measured quantities. Whether two counts suffice at every depth on the first prime circle remains **open**.
* **When all 84 triangles tie:** at `04:27` in the film, `{0,1,2,3,4,6,8,14,15}` and `{0,1,2,3,5,6,7,9,13}` on an 18-step circle agree on all 36 pairs and all 84 triangles (27 shapes), separated by overlapping four-site runs (2 vs. 1). [Check the counts](src/triangle_tie.py) · [Independent test](tests/test_triangle_tie.py).

![Two overlapping groups of four consecutive dots in A, one in B.](assets/fours.png)

[Verification guide](REPRODUCE.md) · [Research notes](notes/) · [Prior work](notes/2026-12-13-pell-music.md) · [Films and credits](films/README.md)

AI tools assisted with the mathematics, code, verification, and presentation. The written reviews are internal. We make no claim of priority or external peer review.
