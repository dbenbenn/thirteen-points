# Every thirteen points in the plane can be covered by disjoint unit disks

Let σ be the largest n such that every n points in the plane can be covered by pairwise disjoint open unit disks. The paper proves **σ ≥ 13**
(previously σ ≥ 12: Bundo–Nakai, [arXiv:2612.13642](https://arxiv.org/abs/2612.13642), and Perrault, [arXiv:2612.16399](https://arxiv.org/abs/2612.16399)).

- **Paper (draft):** [thirteen.pdf](thirteen.pdf)
- **Interactive picture of the main idea:** https://dbenbenn.github.io/dots-and-coins/shifts.html
- **Interactive version of Figure 3 (shortfall and excess):** https://dbenbenn.github.io/dots-and-coins/shortfall.html
- **Newer results, all current bounds and more interactive pages:** https://dbenbenn.github.io/dots-and-coins/ (repository [dots-and-coins](https://github.com/dbenbenn/dots-and-coins))
- **Formal proof in Lean:** [`DisjointUnitDisks.thirteen_points`](https://prove2.me/theorems/b00136e0-4ab2-5053-b318-ef158b4efdca) on prove2.me. Fourteen points can also be covered: [`DisjointUnitDisks.fourteen_points`](https://prove2.me/theorems/28b8887c-8127-5f91-8bbe-7e8f0262cd86), not in the paper

By David Benbennick, using Claude, an AI model by Anthropic. Claude found the proof and wrote the programs, the formal proof and the text; see the last section of the paper.

## Contents

| | |
|---|---|
| `thirteen.tex`, `fig/`, `build.sh` | the paper; `fig/data.py` computes the curves, `plots.py`, `shares.py` and `corner.py` draw the figures |
| `docs/` | redirects: the interactive pages have moved to [dots-and-coins](https://github.com/dbenbenn/dots-and-coins) |
| `search/` | moved to [dots-and-coins](https://github.com/dbenbenn/dots-and-coins/tree/main/search) |
| `referee/` | report of an AI referee on an earlier version of the draft, with its programs; the findings have been addressed |

## License

The programs are under the [Apache License 2.0](LICENSE). This does not cover the paper itself (`thirteen.tex`, `thirteen.pdf` and the figures), whose license will be the one chosen for its arXiv version.
