# arXiv submission, version 1

Upload `arxiv.tar.gz` (made by `./build.sh`; TeX source and five PDF figures; processor pdfLaTeX).

- **Title:** Every thirteen points in the plane can be covered by disjoint unit disks
- **Authors:** David Benbennick
- **Primary category:** cs.CG (Computational Geometry), as for Bundo–Nakai; needs an endorsement for cs. Cross-list: math.MG (Metric Geometry). (Or the other way round, with an endorsement for math.)
- **MSC classes:** 52C15 (Primary) 05B40, 68V20 (Secondary)
- **Comments:** 11 pages, 5 figures. Draft; a revised version is planned. Proof found, formalized in Lean, and written up using Claude (Anthropic); see the last section
- **Abstract** (1060 characters; the limit is 1920):

Let $\sigma$ be the largest $n$ such that every $n$ points in the plane can be covered by pairwise disjoint open unit disks. We prove $\sigma\ge13$; the best previous bound was $\sigma\ge12$, due to Bundo and Nakai and, for closed disks, to Perrault. The proof is Perrault's averaging over rotations of the densest lattice packing. Perrault remarks that this method does not extend directly to thirteen points. We locate the obstacle: it lies mainly in the estimates of a certain mean area, which are too large by a factor of about three at long range. We restate the method as a short comparison of areas, replace the estimates by certified values of the means, and let pairs of points at distance near $2$, where the means really are too large, pay for themselves through a term that Perrault uses only for very close points. The complete proof, including the numerical part, is checked by the kernel of the Lean proof assistant. For fourteen points our counting argument fails, by a clear margin, but the averaging inequality behind it may not be exhausted.
