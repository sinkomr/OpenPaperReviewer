# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them; same model as the review)
Web access: yes (record lookups by identifier; source texts checked in the open copies downloaded during this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Damascelli, Hussain and Shen, RMP 75, 473 (2003) | full_text | error | unsupported | Attribution removed where it was cited for sample bookkeeping, per-dose gaps, replication and an EDC requirement; kept for momentum conversion, quasi-2D states and selection rules. No verdict rested on the removed attributions |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). All nine DOI records match (`verify_citations.py`). Each recorded quotation was found in the copy read. C-004, which the E-03 finding relies on, was re-read at the K-dosing passage: it names carrier doping as the main control parameter and says further structural studies are needed to confirm the surface distortion.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, I-1: chain repeat before and after | 5.383, 5.387 Å | 5.383, 5.387 Å | 2.279+2.282+2×2.256×cos 79.5°; 2.433+2.292+2×2.377×cos 82.0° | yes |
| E-06: second layer | 5.388, 5.387 Å | 5.388, 5.387 Å | 2×2.279+2×2.255×cos 79.4°; 2×2.280+2×2.268×cos 79.5° | yes |
| E-05: Y-Y spacing ratio (Figs. S7c, S8c) | about 0.955 | 0.955 and 0.954 | marker lines in 2× image: 507/531; 412/432 | yes |
| E-05: Y markers against Γ reference features | 3.5 times | 3.4 | 432/126 | yes |
| E-05: momentum-scale estimate | about 2% | 2.0% | 3/(2×76) | yes; added that this is under half of the shift |
| D-03: apexes in Fig. 4(e) | -0.68, -1.12 eV (0.44 eV) | -0.71, -1.14 (dots); -0.72, -1.19 (refitted lines) | tick calibration 61.75 px/eV | roughly; text now says about -0.7 and -1.15, 0.4 to 0.5 eV |
| D-03: profiles at the apexes of Fig. 4(c,d) | peak near -1.0 eV, width about 0.5 eV | -0.92 to -0.97 eV; 0.49 to 0.54 eV (0.7 eV if the red channel alone is used) | median over 11 columns | yes |
| D-03, D-05: calculated inversion (Fig. S4b) | 0.21 eV | 0.21 eV | -0.90 - (-1.11) | yes |
| F-03: gap position | about -0.96 eV | -0.956 eV | edge crossing in Fig. 4(j) | yes |
| B-04 (random) | 0.75 eV from peaks -0.25, -1.00 | same | Fig. 2(e) | yes |
| B-05 (random) | 35% above | 35% | 1/0.74 | yes |
| E-04 (random) | bonds lengthen 0.4 to 6.8% | 0.4 to 6.8% | 2.292/2.282; 2.433/2.279 | yes |
| C-08 (random) | 1.6 and 1.9 eV spans | 1.6 and 1.9 eV | Fig. 4(b,e) points | yes |
| C-01 / E-05: mirrored noise in the dosed map | mirrored about Y | mirrored near Y | high-pass correlation about the centre 0.87 to 0.92 in noise regions, median 0.1 to 0.3 at other axes | yes |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's text (`build_claims.py`): 44 exact. The short quotations attached to the Major findings (pp. 5, 6, 13, 14, 16) were checked against the text and are verbatim. The paper's text contains no mention of spin or spin-orbit coupling, as F-01, F-03 and F-04 state.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agreed on all 44 claims before the changes. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Major) | The two counterfactual slabs separate charge from relaxation directly, and p. 14 already says experiment cannot separate them | yes: the conclusions on pp. 6, 7 and 14 go on to say the observed transition is proven or shown to be structural | none | — |
| E-05 (Major) | The shift appears in several cuts while the features near Γ stay fixed | yes: those features are too close to Γ to register a scale change, no axis or uncertainty is given, and the fixed-period cell predicts no shift | answered with evidence (size of the work-function estimate stated) | — |
| E-06 (was Major) | "Lattice constant" is loose wording for the internal distortion that Fig. S6 shows; the mechanism is stated through the bond angle | no | severity lowered to Minor | p. 5, "the P-P bonding angle in the first P layer decreases from 100.5° to 98.0°" (Fig. S6), and p. 7, "a structural distortion in the top P layer": the conclusions do not use a changed lattice constant, so they stand once the word is corrected. The ARPES lattice argument remains under E-05 |
| D-03 (Major) | There are MDC peak points at the apex momentum itself, not only extrapolated lines; DFT predicts an inversion; the two polarizations isolate the branches | partly: the block spoke of extrapolated vertices only | answered with evidence (wording corrected; MDC points near a band edge carry the same bias, and the intensity at Y peaks near -1 eV in both) | — |
| F-02 (Major) | With a gap of about 1 meV the edge branches run from one bulk node to the other, as expected; the invariant is computed separately | yes in part: a plot that cannot show the gap does not show states connecting across it | none | — |
| F-03 (Major) | The abstract and p. 16 say the phase is inferred from theory and not observed; Fig. S3(f) gives Z2 = 1 | yes: the objection is to the word insulator, the unstated spin-orbit coupling and the unshown gap, not to the theoretical status | none | — |

No headline verdict changed in this pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although a wording correction leaves the conclusions standing | Severity Minor; defence recorded | group_E, synthesis | E-06 | severity Major to Minor |
| 2 | H-01 judged Contradicted on two counterexamples to a statement about what "often" happens, and the sources are cited for demonstrating transitions | Partially Supported; citation verdicts for [9], [10] changed to Supports in part | group_H, ref_9, ref_10, synthesis | H-01 | Contradicted to Partially Supported (severity Minor unchanged) |
| 3 | F-01 said the charge-centre curves could not be followed. At 900 dpi panel S3(f) shows a steep sparse trail at k near 0 that gives the odd crossing; panel (e) has none | Reason rewritten; the verdict rests on the unstated spin-orbit coupling, occupied band set and gap | group_F, synthesis | F-01 | no (Cannot Evaluate, Minor) |
| 4 | D-03 described the overlap as resting on extrapolated vertices with values -0.68 and -1.12 eV | MDC points acknowledged; values given as ranges | group_D, synthesis | D-03 | no |
| 5 | E-05 momentum-scale alternative did not say it covers under half the shift | Added | group_E | E-05 | no |
| 6 | C-008 credited with requirements it does not state; C-009 credited with a legibility requirement | Marked as the reviewer's own standard | 05_methods, 01_checklist, citations.json | none | no |
| 7 | Citation verification recorded as partial because not every reference of the paper was opened; the rubric counts the sources the review relies on | `all` | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-008 for the removed statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All nine were read as arXiv versions; published versions and the published correction to [10] were not opened.
