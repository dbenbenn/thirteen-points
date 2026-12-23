# Referee report on `thirteen.tex` (23 December 2026)

Verdict: the proof of σ ≥ 13 as printed is correct. One claim about fourteen points is contradicted by computation (ERROR 1), and must be changed before posting.
Counts: 1 ERROR, 5 SHOULD FIX, 10 MINOR.

## ERROR

**E1. Section 6: "So better numerical bounds cannot help here; the inequality itself must be improved."** (with the abstract's "For fourteen points the same scheme fails, by a clear margin" and "For fourteen points the scheme fails, and not narrowly.")

The first sentence does not follow, and it appears to be false. What fails for 14 points is the *combinatorial criterion* of Section 4 (one excess per point against the Turán count, slack of all other pairs discarded).
The averaged inequality (2) itself is a statement about configurations, and the table does not test it on any. I did: I maximised the left side of (2) (n = 14, β_14, the best i(k) for each k) over 14-point configurations
by simulated annealing, with my own values of K̄ and Ē. The largest values found, in units 10^-4:

| price c | 0.0154 | 0.0162 | 0.018 | 0.020 | 0.022 | 0.024 | 0.026 | 0.028 | 0.030 | 0.032 | 0.034 | 0.045 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| max of LHS of (2) | +284 | +30 | -518 | -1064 | -504 | -735 | -920 | -1066 | -1171 | -1237 | -1278 | +2020 |

(c = 0.020 and 0.018 come from a weaker search and are probably too low.) For c = 0.022 to 0.034 two independent runs of 70 restarts agree to within 5 %; the maximisers are pieces of the lattice in which points are doubled at
distance about 0.28, with about 32 pairs near distance 2, not 65. For two of them (c = 0.026, 0.032) I re-evaluated the inequality directly, without the table: still negative.
The Turán extremal configuration (clusters of 5, 5, 4 at the corners of a triangle of side 2) is far from critical: its LHS is about -3500 to -11000, because points in tight clusters have a very large excess (Ē(0+) ≈ 36 β_13 at c = 1/50).
So, numerically, (2) is violated by every 14-point configuration for prices around 0.03, i.e. the *unchanged* inequality seems to exclude 14 points, given a finer count. This is a heuristic search, not a proof; but it removes the ground for the printed claim.
For n = 15 configurations with LHS > 0 were found at the three prices tried (0.020: +1559, 0.026: +1905, 0.032: +1704), so there the inequality itself is insufficient at those prices.

Suggested: "The criterion of Section 4 fails for fourteen points, and not narrowly. [...] So sharper values of K̄ and Ē do not help the criterion. This does not show that inequality (2) is exhausted: the criterion
discards the negative terms of all pairs outside the window, and the extremal graph of Turán's theorem needs many points close together, which have a much larger excess. A finer count may well go further; we have not pursued this."
In the abstract: "For fourteen points this simple criterion fails, by a clear margin." The paragraph "Lemma 3 is wasteful in two ways" can stay as further possibilities. (Better still: decide whether to look at 14 before posting.)

## SHOULD FIX

**S1. Section 2, after Lemma 2: "it contains the open unit disk, and reaches beyond the unit circle in every direction."** False for open disks. (1) gives only d(u, x_jk) ≥ 1 for a point u of the unit circle, with equality allowed; then u is on the
boundary of W(x_jk) and U_k need not reach beyond the circle in that direction. (Perrault has the strict inequality, for closed disks; the shortfall region here is defined with ≤ precisely because of this case.)
Suggested: "it contains the open unit disk, and in every direction u some copy-free region W(x_jk) reaches at least to the unit circle."

**S2. Section 5: "(The formal version states a and e for areas divided by √3.)"** Not so. The statement `SigmaThirteen.facts` is `Facts`, which says "there exist a, e with 0 ≤ a, 26a < 3e, and ..."; no value of a or e is in it.
The values 9613333/10^10 and 5373043/625000000 are in the statements `SigmaThirteen.window_means` and `SigmaThirteen.small_means` (and in the proof of `facts`).
Suggested: "(The formal version measures areas divided by √3 and asserts that suitable a and e exist; the values, 9613333/10^10 and 5373043/625000000 in that unit, are in `window_means` and `small_means`.)" Since Theorem 5 is headed "certified by computation" with explicit constants, this matters.

**S3. Fairness to Perrault: "with estimates that can be done by hand" (Introduction), "it lies mainly in the hand estimates of a certain mean area" (abstract).** Perrault's Section 10: "The argument rests on many certified numerical inequalities, summarized in Tables 1 to 6"; the window
uses step majorants with 21 and 16 nodes. Nobody would do these by hand. Moreover the paper has a Lean formalization ("The Lean formalization [11, 12], given in the repository https://github.com/p2perrault/cover12points and the present text were produced with the assistance of Claude (Anthropic)"),
which the present paper does not mention, while it presents its own Lean proof as a distinguishing feature.
Suggested: "with analytic estimates and a modest amount of certified numerics, also formalized in Lean"; in the abstract "in the analytic estimates of a certain mean area".

**S4. Section 3: "The bounds stay just below the budget β_12, except near r = 2".** Perrault's bounds outside the window are 20.6 to 33.5 against β_12 = 40.7 (×10^-4), that is 18 % to 49 % below: not "just". They also exceed β_12 for r < 0.2 (up to 66.3, Table 6), which the caption excludes (r ≥ 0.25) but the sentence does not.
Suggested: "For r ≥ 0.25 the bounds stay below the budget β_12 (by 18 % or more), except near r = 2, ... Below 0.25 they exceed it, and the excess pays."

**S5. Section 4: "nothing left for the other 22 pairs", "For thirteen points this is no longer enough: Turán's theorem allows 56 of the 78 pairs".** The argument is right as a statement about counting, but the wording suggests that 56 window pairs are the obstruction for (2) itself. As in E1, a set with 56 window pairs has tight clusters and a huge excess, so
"Turán's theorem alone no longer compensates" should be said of the counting argument only. Suggested: add "in this count". Same correction as E1; it matters because item 3 of the Introduction repeats it.

## MINOR

1. Section 2: "So on average U_k falls short of the full hexagon by 2√3/n": Lemma 2 is an inequality; write "by at least".
2. Proposition 4 divides by n-1 and needs an index i(k) ≠ k: say n ≥ 2. (Coincident points are harmless in Lemmas 2 and 3: W(x) is empty for x ∈ Λ. A word would help.)
3. Section 5: "Since W(x) is convex and contains 0": not when x ∈ Λ (W(x) = ∅). Add "for x ∉ Λ".
4. Proof of Lemma 3: "Hence |y| ≥ 1" is terse. Add "(otherwise y = su with s < 1 would lie in W(x_jk) for some j ≠ k, so in U_k)"; and say that j ≠ k because d(su, 0) = s < 1.
5. Section 3, "for very small r": the true mean exceeds β_13 only for about 0.012 < r < 0.17 (c = 0.0162) and tends to 0 as r → 0, as the figure for c = 1/50 shows. Say "for small r (about 0.01 to 0.17)".
6. The formal theorem `thirteen_points` is for sets of exactly 13 points, and σ ≥ 13; "at most thirteen" follows trivially (add points). One clause suffices.
7. The 254 theorems are not every kernel computation: `budget_ge` (β > 0 and the lower bound for the budget) sums 1000 trapezoids in the kernel too. Say "apart from one short sum for the budget".
8. "In the window and for small r ... we work directly in narrow polar cells": the outer parts of the window and the strip [15/64, 129/512] are in fact done from the table (`tools/plan.py`, zones fl, fr, strip). Add "mostly", or "near r = 2".
9. "512 × 448 rectangles, a fundamental domain up to symmetry": it is the rectangle 0 ≤ p ≤ 1, 0 ≤ q ≤ 1/2, a quarter of the lattice period, a fundamental domain for the translations and the reflections in the two axes; the full symmetry group has a domain three times smaller. Name the rectangle.
10. Reference [3] points to the puzzle page suuri_4.html; the solution quoted ("gave a beautiful one") is on suuri_ans4.html (both Perrault and Bundo–Nakai cite both).

## Verified

**Proofs.** Lemma 2, Lemma 3, Proposition 4, Lemma 6, Proposition 7 and the induction, line by line, are correct with the definitions as printed.
In particular: "≥ 1" in (1) is right for open disks; the shortfall region with |y| ≥ 1 and ≤ makes Lemma 3 true exactly, including after the limit s → 1 (finitely many j); the summation gives β_n as printed;
for n < 13, |Core| - (n-1)/n·2√3 ≥ 12β ≥ (n-1)β uses β > 0, which Theorem 5 states; in the first case each term is at most (Ē(r_0) - e)/12 ≥ 0, so fewer than twelve small partners do no harm; m_k is a degree, so Σ m_k ≤ 2t²/3;
strictness from 26a < 3e and t > 0, and if t = 0 from the other points; the end points 129/512, 507/256, 1035/512 belong to two ranges without conflict; four points include an angle ≥ 90° (also when collinear), ratio of window ends 1035/1014 = 1.0207 < 1.03 < √2;
connected graph on ≤ 13 points gives diameter ≤ 48; different components give centre distance > 4 - 2 = 2, using that every kept disk contains a point.

**Numbers** (own program from the definitions, checked against pixel counts of the two regions; |Core| from the closed form):
β_11..β_14 at 0.0162 = 71.02, 40.70, 18.81, 2.72; β_13(1/50) = 31.563; torus mean of K 8.92; majorant 14.95 and the identity ∫g = 2π²c²; factors 3.38, 1.68, 2.02; limit 30.18.
Spike 1.391β, 56·1.39 = 77.8; maximum outside [1.96, 2.04] for r ≥ 0.3: 0.770 and 0.665; true a = 0.391β, minimum of Ē over the whole window 4.924β (at the left end), 12a = 4.689β < e holds; true F3 has margin > 5β.
The three conditions hold at c = 0.0162 (F1 maximum 0.849β, a = 0.757β, e = 9.13β, F3 margin 6.5β).
a√3 conversion: 9613333/10^10·√3 = 1.66508e-3 ≤ 1.6651e-3, 5373043/625000000·√3 = 1.489022e-2 ≥ 1.4890e-2 (both rounded the safe way), 26a = 0.043293 < 3e = 0.04467; a = 0.528β, e = 4.718β. Turán 48/66 and 56/78.
Table 2: all entries reproduced (0.032: 47.7, 80.2, 113.9, 2.66, etc.). β_14 > 0 from c ≈ 0.01535; the last column is at least 1.61 for all c from 0.0154 to 0.12; the budget is also below K̄ at other distances for the smaller prices.

**Other papers.** The quotation from Perrault is exact. Dates 8 and 10 December; open disks (Bundo–Nakai) and closed disks (Perrault); fixed orientation and linear programming; σ ≤ 42; "cannot reach thirteen points, whatever the weights"; eleven points from Aloupis et al. with a wrong numerical value for twelve
(both papers say so); budget 18.8 and limit 30.18; Turán with 48 of 66 pairs; excess used only below 0.25: all correct. Figure 2 uses the entries of Tables 1, 2 and 4 correctly.

**Formal proof.** Constants and ranges of `Facts`, `window_means`, `small_means`, `Kbar_lt_budget` agree with Theorem 5 (up to S2). 254 results in `pieces/results.json`, all ok; the six rows of Table 1 and the total 18 530 s are right (68 = 67 circle sums + 1 pooling).
The table is 448 rows of 512 (`TabOK 512 896`). No `native_decide`, no added axiom in `lean/`, `lemmas/`, `pieces/`, `target/`; the pieces use `decide +kernel`. 277 statements and 277 proofs are recorded as live, the target as accepted.
The local axiom listings show `sorryAx` for lemmas that import other statements as stubs; that is how the platform cuts proofs, but I did not compile the assembled proof or query the site.
