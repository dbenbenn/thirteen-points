# Every thirteen points in the plane can be covered by disjoint unit disks

Let σ be the largest n such that every n points in the plane can be covered by pairwise disjoint open unit disks. The paper proves **σ ≥ 13**
(previously σ ≥ 12: Bundo–Nakai, [arXiv:2612.13642](https://arxiv.org/abs/2612.13642), and Perrault, [arXiv:2612.16399](https://arxiv.org/abs/2612.16399)).

- **All current bounds, with links to the proofs and the interactive pages:** https://dbenbenn.github.io/thirteen-points/status.html
- **Paper (draft):** [thirteen.pdf](thirteen.pdf)
- **Interactive picture of the main idea:** https://dbenbenn.github.io/thirteen-points/
- **Interactive version of Figure 3 (shortfall and excess):** https://dbenbenn.github.io/thirteen-points/shortfall.html
- **Thirty-nine points that disjoint disks cannot cover (σ ≤ 38), interactive:** https://dbenbenn.github.io/thirteen-points/disjoint.html. This is a separate result, not in the paper; [proved in Lean](https://prove2.me/theorems/e868173e-a219-55c4-aa77-49ec68747604) on prove2.me. An earlier set has [40 points](https://dbenbenn.github.io/thirteen-points/forty.html)
- **Thirty-seven points that disjoint disks cover, but no shifted and turned copy of the densest packing does, interactive:** https://dbenbenn.github.io/thirteen-points/turned.html. Also separate from the paper; [proved in Lean](https://prove2.me/theorems/8469c9b1-764a-5f55-8fdf-a64989c35fbb) on prove2.me
- **132 points that cannot be covered exactly once (σ̂ ≤ 131), interactive:** https://dbenbenn.github.io/thirteen-points/exact.html. Also separate from the paper; [proved in Lean](https://prove2.me/theorems/0f4c549a-3606-5c13-b562-56bffe7d1035) on prove2.me
- **Formal proof in Lean:** [`DisjointUnitDisks.thirteen_points`](https://prove2.me/theorems/b00136e0-4ab2-5053-b318-ef158b4efdca) on prove2.me. Fourteen points can also be covered: [`DisjointUnitDisks.fourteen_points`](https://prove2.me/theorems/28b8887c-8127-5f91-8bbe-7e8f0262cd86), not in the paper

By David Benbennick, using Claude, an AI model by Anthropic. Claude found the proof and wrote the programs, the formal proof and the text; see the last section of the paper.

## Contents

| | |
|---|---|
| `thirteen.tex`, `fig/`, `build.sh` | the paper; `fig/data.py` computes the curves, `plots.py`, `shares.py` and `corner.py` draw the figures |
| `docs/` | the interactive pages |
| `search/` | programs for related questions: see [search/README.md](search/README.md) |
| `referee/` | report of an AI referee on an earlier version of the draft, with its programs; the findings have been addressed |

The programs in `search/` are not part of the proof.

## License

The programs and the interactive pages are under the [Apache License 2.0](LICENSE). This does not cover the paper itself (`thirteen.tex`, `thirteen.pdf` and the figures), whose license will be the one chosen for its arXiv version.
