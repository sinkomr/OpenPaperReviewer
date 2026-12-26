# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Trahan 2005 | metadata | could not open | — | stays unverified; only A-07's note rests on it |
| C-009 | Landau & Lifshitz 1987 | none | could not open | — | stays unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). The record lookup matched all eight identifiers. Quotations of C-001, C-003 and C-004 were matched against the copies read; C-002, C-005, C-006 and C-008 against OpenAlex abstracts fetched in this phase. The C-002 abstract does not itself say "toward matching curvature"; that wording now rests on C-001 (correction 6).

## 2. Numbers

Phase 7 used its own code (numpy): Young–Laplace by arclength shooting; the membrane energy by polynomial Rayleigh–Ritz for the in-plane displacement, with B-spline × cosine interface deflection and a tension-field (wrinkling) membrane law. Nominal set: R = 18.5 mm, h = 3.5 mm, γ = 65 mN/m, ρ = 1220 kg/m³, E = 3.4 GPa, t = 120 nm, W = 4.6 mm.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 centre-value Eq. 2, x = 8, 10 mm | 88, 5.8 pJ | 87.9, 5.79 pJ | πYW⁶K²/384, K from the meniscus solve | yes |
| Methods Topic 3, forced conformity, x = 9 mm | 124 pJ; ratio 5.6 | 124.9 pJ; 5.62 | Rayleigh–Ritz; uniform K returns Eq. 2 | yes |
| I-1, footprint average of K | 3.4 to 3.9 × centre | 3.36 to 3.94 | disk quadrature, x = 5 to 10 mm | yes |
| I-1, "about five times" as the plate-theory prediction | 4.9 to 6.8 × | 80 pJ at 9 mm, 3.6 × (3.1 to 4.1) once the interface deforms and the sheet wrinkles | full minimisation | **no**: omitted terms (correction 1) |
| B-03, I-1 confinement YW²K/γ | 7 and 1.8 | 7.0, 1.80 | x = 8, 10 mm | yes |
| D-02 x(K film), h = 1.1, 2.8 mm | 2.3, 4.8 mm | 2.25, 4.79 mm | K = 1/R film², water | yes |
| D-02 x(H), h = 1.1, 2.8 mm | 3.2, 5.5 mm | 3.19, 5.55 mm | H = 1/R film | yes |
| D-02 inset values | (3.6, 4.5), (4.4, 5.4), (4.8, 5.9) | (3.6, 4.5), (4.35, 5.4), (4.7, 5.9) | 600 dpi crop | yes; offsets 0.9 to 1.2 mm |
| C-02, C-04 Reynolds numbers | 30; 6 to 15 | 29; 14 (1.8 cP), 7 (3.5 cP) | ρvW/μ | yes |
| C-02, "3.5 cP curve falls well below the data" | — | it is the 1.8 cP curve (up to about 2 ×); 3.5 cP stays close | 900 dpi crop of Fig. 3b | **no** (correction 3) |
| A-07 drag prefactor | 30.7 to 31.5 mm | 30.7, 31.5 mm | (16/3)Wc | yes |
| A-09 change with R | about 24% | 27.6/22.2 = 1.24 | Eq. 2 at x = 9 mm | yes |
| B-05 logarithmic slopes | 1.4 and 0.6 per mm | about 1.5 and 0.7 | read from Fig. 3c | corrected |
| C-02 τ on water | about 5 s | 5.1 s | 0.22 W²/ν | yes |

## 3. Quotations

All 30 claim texts were matched with `build_claims.py`: 28 exact, D-04 as words only, B-09 not found. B-09 and D-04 were checked on the rendered pages (both run across a page break) and are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The interface deforms and the sheet relaxes, so forcing it onto the meniscus overstates the energy | no | answered with evidence: recomputed with both; discrepancy falls to about 3 × but remains. Drag scale named as an alternative | — |
| B-03 | The assumption is stated openly (App. B 1) | yes: the conclusions go on to call the agreement excellent | none | — |
| B-08 | The dashed curve matches over 4 to 7 mm with no fit; Fig. 9 checks the model numerically | partly; the non-uniform case was not computed | answered with evidence: full calculation at 6 and 7 mm lies 2.4 to 2.8 × above the data | — |
| C-02 | Parameter-free; shape and scale reproduced; Fig. 10 shows the 69 nm curves following their data, spread set by release position | no (Fig. 10 not used) | verdict lowered to Supported; severity Major removed; caveats listed as minor | Fig. 10 and App. C 2; Fig. 2. The conclusion "well described" survives because the departures are tens of percent in a zero-parameter prediction, larger only where speeds are small |
| C-04 | The overdamped curve fails; only memory keeps the speed where the force is small | partly | verdict lowered to Supported; severity Major removed; Reynolds number kept as a caveat | Fig. 2 (dashed against solid) and p. 4. The conclusion survives because a steady nonlinear drag cannot give the persistence, so fluid memory dominates whether or not its linear form is exact |
| D-02 | The shell samples curvature over its footprint, not only at its centre; the text says "similar" curvature | no | answered with evidence: footprint average computed and added; verdict and severity kept, since the inset's method does not show it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The non-uniform plate calculation held the sheet on the bare meniscus, leaving out interface deformation and wrinkling, which lower the energy by about a third at x = 9 mm | Replaced "about five times" with about 2.5 to 3 times the data; new figure; drag scale named as an alternative | 03 group B, 05, 06, figure | B-02, B-03 | no |
| 2 | B-08 had no estimate of the non-uniformity effect | Added the calculation at x = 6 and 7 mm | 03 group B, 06 | B-08 | no |
| 3 | Wrong series named as departing in Fig. 3b | 1.8 cP, not 3.5 cP | 03 group C | C-02 | no (see 4) |
| 4 | C-02 and C-04 rated Major for caveats; Fig. 10 not weighed | Supported, caveats moved to minor points | 03 group C, 05, 06 | C-02, C-04 | yes: Partially Supported (Major) to Supported |
| 5 | B-04 said nothing of the mean-curvature term in the source's main text | Added the bending-limited term and why it is small here | 03 group B | B-04 | no |
| 6 | D-02 attributed "toward matching curvature" to an abstract that does not say it; footprint averaging not examined | Reworded, C-001 added, footprint result added, "closer" qualified | 03 group D, 06, citations.json | D-02 | no |
| 7 | Small numerical and wording slips (slopes, offsets 0.9 to 1.2 mm, a garbled sentence in D-04) | Corrected | 03 groups B, D | B-05, D-02, D-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Trahan), the note under A-07 that the check of the wall-correction expansion was not opened; C-009 (Landau & Lifshitz), the textbook history force and its low-Reynolds-number condition (C-02, C-04, methods Topic 4). No Major finding rests on either.

The Phase 7 membrane calculation has not been checked by anyone else.
