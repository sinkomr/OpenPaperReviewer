# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ye et al., Ni3In | full_text (arXiv v1) | error | unsupported | E-06 cited it as showing sub-linear resistivity without a tuned critical point; its authors instead hypothesise nearby quantum fluctuations. Wording replaced; E-06 verdict re-judged and kept, confidence lowered. Other uses (C-10, D-06) stand |

Valid: C-001, C-002, C-003, C-005 to C-013 (12 sources). C-013 (Dai) had only its record checked before this phase; it was opened here as arXiv:1503.02340v2. All 13 records match (`verify_citations.py`). arXiv dates checked: 2603.08565 v1 9 March, 2603.16625 v1 17 March, this paper 29 March 2026. Quotations were matched against the downloaded text; those for C-009 and C-011 are broken by two-column layout and were read by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-2 | rise 62, 65, 67, 68, 65, 59, 53, 23, 14 | same | A'(10^alpha - 2^alpha), Fig. 4b values checked on the figure | yes |
| E-04, I-2 | uncertainty about +/-12% | about -18/+20% | A' +/-10% and alpha +/-0.03 taken as independent | no, corrected |
| E-04 | 1.3 times ambient at a 10 K unit (added) | 1.31 | A'10^alpha: 95.6/72.7; at 20 K 161 against 164 | yes |
| D-03, summary | "246 is half the C/T measured at 2 K" | 480/246 = 2.0, but the fitted line gives about 409 at 2 K | 246 + 40.8 x 4 | arithmetic yes, comparison misleading, corrected |
| D-04 | 2.8e-3 J/(mol K), 65 times too small; 7 times at 300 MHz | 2.8e-3, 64; 2.5e-2, 7.2 | 9R x 5.25 x (h nu/kT)^2, T = 1.8 K; excess 0.102 x 1.8 = 0.18 | yes |
| C-06 | Fig. 2d = 2.0 x Fig. 2c slope | 1.9 to 2.04 | rho_xy(9 T)/9 T at 1.8-220 K, both panels viewed | yes |
| A-07 | multiplicities from coordinates | same | all V neighbours under 3.35 A generated from Table S1 | yes |
| D-08, F-08 | 2.9; 84.5 | 2.91; 84.5 | 246/84.6; pi^2 k^2 D/3 | yes |
| B-07 | factor 3.0 | 3.0 | 9 x 7.4e-3 x 5585 / 20000 Oe = 0.0186 against 0.0062 | yes |
| B-09, D-06 | 1.7; 0.43 | 1.69; 0.43 | 79.2/47; 170/396 | yes |

## 3. Quotations

All 59 claim texts were compared mechanically: 56 exact, 2 as words only (B-04, C-06: symbols), 1 not found (D-01: a line-break hyphen in "long-range"). All three were checked by eye against the text and are verbatim.

## 4. Consistency

`claims.json` is built from the blocks. The synthesis table agrees for all 59 claims after the E-06 confidence change was carried into it. No other differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The summary already asks for neutron diffraction and NMR | partly | none: the abstract and p. 4 assert the spin-density wave without that caveat | — |
| B-04 | The paper says "possible" and "tentatively" | no | hedge now stated in the block and I-4; severity kept, because p. 4 and p. 5 lean on short-range order and a headline claim held only in narrower form is Major. This is the closest call among the Major findings | — |
| C-05 | The text says only "suggestive of" NFL behaviour, and the exponent is reproduced | yes (reproduction) | none: the abstract says the measurements "demonstrate" it | — |
| D-03 | C/T at 2 K includes the phonon term, so it is not comparable with gamma | no | answered with evidence: excess over the fitted line, 70-100, stated; "half" wording removed. Verdict kept | — |
| E-04 | A' maxima from free-exponent fits are used elsewhere, including ref. 4 | no | answered with evidence: ref. 4 also has fixed-T^2 fits; unit dependence shown; uncertainty widened | — |
| E-05 | The text speaks of possible QCPs | yes | none: the abstract states quantum criticality outright | — |
| E-06 | A sub-linear exponent is a recognised sign of nearby quantum fluctuations (Ni3In) | no (source misdescribed) | answered and corrected; confidence High to Medium, severity kept | — |
| F-03 | Bands near E_F are flat, ARPES is proposed as future work, and a later calculation finds flat bands near E_F | yes | later preprint's own wording added; none otherwise | — |
| F-04 | p. 7 calls the model a rough approximation and lists deviations | yes | none: abstract and summary state the origin without that caveat | — |
| F-05 | Large gamma plus computed narrow bands make the link natural | yes | none | — |
| G-02 | Material and tunability are demonstrated | yes | none | — |

No verdict or severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ni3In use misdescribed its authors' reading | rewritten; confidence Medium | group_E, synthesis | E-06 | no (confidence only) |
| 2 | "246 is half the C/T at 2 K" ignored the phonon term | compared with the fitted line | group_D, synthesis | D-03 | no |
| 3 | Rise uncertainty too small; "no enhancement" and "artefact" too firm; ref. 4's A' use omitted | widened, softened, added | group_E, synthesis | E-04, E-05, E-06 | no |
| 4 | D-07 listed C-001 as finding a magnetic ground state; it assumes one. Same in B-02 | C-002 cited; B-02 reworded | group_B, group_D | B-02, D-07 | no |
| 5 | B-05 omitted that C-002 gives large moments on both V sites | added | group_B, ref_41 | B-05 | no |
| 6 | "The second appears to date from the same month" | both preprints predate the paper | 01, synthesis | A-01 | no |
| 7 | Ref. 28 recorded as not opened | opened; record and text updated; citation verification partial to all | group_B, synthesis, run.json | B-02 | no |
| 8 | C-001 Hall value and C-003 flat-band wording lacked context | context added | group_C, group_F, synthesis | C-06, F-03 | no |
| 9 | Regime of the Loehneysen statement in E-05 stated more sharply than checked | softened | group_E | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misdescribed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where an arXiv copy was read (noted per source in `citations.json`).
