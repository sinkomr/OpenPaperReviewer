# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ren et al. [28] | full_text | error | unsupported | patched in place; E-01 re-judged (verdict and severity unchanged) |

Valid: C-002 to C-011 (10 sources).

How checked: record lookup on all 11 entries. C-001 and C-002 gave a year mismatch because their identifiers were the arXiv preprints (2024) while the references are the journal versions (2025); both journal DOIs were found by Crossref search and set as identifiers, the arXiv URL still being the copy read. The C-006 and C-010 titles were compared by hand and agree. C-001 to C-004 were reopened as text in the passages the review relies on. The quotations of C-005 and C-007 to C-011 were matched by script in the arXiv text; C-006 was matched by hand (accent broke the script match).

## 2. Numbers

Plotted values come from the review's script on the figures' vector paths; it was rerun and compared by eye with Figs. 2, 3 and 4.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, summary | half-intensity 102, 63, 37 K | 101.8, 63.4, 36.5 K | linear interpolation: e.g. 90+20×(14.76−12.33)/(14.76−10.65) | yes |
| D-02 | LNO at 150 K is 10% of 20 K, six errors | 9.8%, 6.2 | 2.41/24.66; 2.41/0.39 | yes |
| D-02 | 7% threshold puts LNO near 170 K | 1.73 against 1.74 at 170 K | 0.07×24.66 | yes |
| A-03, I-3 | Sm peak about 30 times weaker | about 30 | 0.19/0.0065, read from Fig. 3a | yes |
| E-04 | 1.54±0.48 to 2.90±0.46 | same | recovered points, Fig. 3c | yes |
| E-04 | 0.43±0.11 against 2.3±0.14 (20–90 K) | 0.426±0.112, 2.281±0.142 | inverse-variance weighted means; ratio 0.19 | yes ("average" reworded to "weighted mean") |
| G-03 | peak falls about 7%; M 25%, X 15% | about 6–7%, 26%, 16% | read from Fig. 3e: 0.61→0.57, 0.475→0.353, 0.48→0.405 | yes |
| H-01 | sigma about 1/16 of pi (LNO) | 1/16.0 | 24.66/1.54 | yes |
| C-03 | integrated intensity three times higher after annealing | 3.1 | 8.69/2.78 | yes |
| B-01 | annealed LAO sigma exceeds pi | 1.72 against 0.91 | recovered points | yes |

## 3. Quotations

All 38 claim texts were matched by script: 29 exact, 3 as words only (F-01, G-03, H-05; only symbols and subscripts differ), 6 not found (B-02, B-04, C-01, C-05, E-03, E-07). The six were read by hand against the paper's text: each is verbatim, broken by the two-column extraction or a hyphenated line. The one misused quotation from a source is C-001 (section 1).

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt after them. Section 8 of the synthesis said items 1 to 4 covered the major findings, which left out the calculation (G-03) and the volume fraction (E-07); corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | p. 4 states all three films are superconducting and Methods give the annealing protocol | yes (no Tc or R(T) for two films) | none | — |
| D-02 | the values are "characteristic" ones and the downward order is plain in Fig. 3c | yes (trend accepted; no criterion) | none | — |
| E-01 | [28] used azimuthal dependence and found magnetic-only models inadequate | no (and the source was misquoted) | answered with evidence: not repeated on these films; another reading [C-002] not discussed; severity kept | — |
| E-04 | p. 4 itself says LNO retains a weak peak, and the Pr and Sm films show none | yes (abstract and p. 5 still say completely eliminated in the superconducting state) | none | — |
| E-07 | "direct competition of the type" seen in cuprates means a kink at Tc, and none is seen | yes (one film, unknown fraction) | none | — |
| F-02 | weight also grows at the main 527.3 eV peak, apart from the starred feature, and the SLAO films show the same trend without it; the caption discloses the unknown phase | partly | severity lowered Major to Minor | Fig. 4b (out-of-plane peak near 527.3 eV distinct from the starred 526.4 eV one), Fig. 4c,d (dip grows on annealing, no starred feature) and the Fig. 4 caption: the conclusion that annealing adds low-energy out-of-plane weight stands with a caveat |
| F-05 | the calculation shows the gamma pocket changing with compression (Fig. 3d) | yes (the sentence says "as evidenced by" XAS, which covers only annealing) | none | — |
| G-01 | smaller rare-earth ions are expected to shorten c | yes (not measured in these films) | none | — |
| G-03 | chi0 does fall near the ordering vector | yes (small, bare, no transition temperature) | none | — |
| H-01 | the two channels visibly respond differently | yes (needs two identified orders and a sensitivity limit) | none | — |
| H-04 | the authors offer correlations as what the data point to | yes (no band calculation of the sigma signal) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [28] quoted as unable to "pinpoint the source" of the identification; it says this of the ~200 K transition only, and infers a likely charge anisotropy | rewritten; C-001 marked corrected | 06, group_E, 05, ref_28, citations.json | E-01 | no |
| 2 | F-02 rated Major, and "dominated by" the unknown-phase feature | severity Minor; wording narrowed; moved from I-5 to section 4 | group_F, 06, claims.json | F-02 | no (severity Major to Minor) |
| 3 | E-07 block cited Fig. 3a as films "becoming superconducting"; it compares three compositions | now Fig. 2d only | group_E | E-07 | no |
| 4 | section 8 smallest set omitted items needed for G-03 and E-07 | items and sentence corrected | 06 | G-03, E-07 | no |
| 5 | "average" for a weighted mean | reworded | 06 | E-04 | no |
| 6 | arXiv identifiers for two journal references; citation verification "partial" with no unverified source | journal DOIs set; verification "all" | citations.json, 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (C-001 is corrected, not removed; no remaining passage carries the old statement.)

## 7. Outcome

Citation verification: all (every source in the table confirmed or corrected; all read as arXiv copies, published versions not opened).
Sources still unverified and the statements that rest on them: none. References of the paper that the review does not rely on were not opened (synthesis, Appendix C).
