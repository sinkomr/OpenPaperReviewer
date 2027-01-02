# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | McIver et al., Nat. Nanotechnol. 7, 96 (2012) | full_text (arXiv v1) | error | unsupported | The review said the source found L2 and D to be a thermoelectric current. It assigns them a bulk origin, possibly photon drag, with L2 being D modulated by absorption, and treats thermoelectric current separately. Statements rewritten (B-03, D-04, synthesis I-5 and section 6, ref_25); verdicts re-judged and kept. |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Record lookup (`verify_citations.py`): 11 of 11 match (C-009's title carries MathML and was compared by eye). Quotations of C-002 to C-008 were found in the saved source texts; C-001's was found by eye (two-column layout, WTe2 application); C-009 to C-011 were found in the OpenAlex abstracts, fetched again. The Xie and Nagaosa polarization formula was read to confirm the transverse and longitudinal angle laws used in I-5 and D-04.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 2, 4a, 5a, 6 fits (B-06, B-09, C-02, D-08) | as in blocks | same | reviewer scripts rerun | yes |
| C-03: optics curve "fits as well", rms 0.024-0.029 against 0.025 | 0.024-0.029 | 0.029-0.038 against 0.027 | the earlier fit dropped theta = +45 and +50 (digitizer missed them); refitted with 0.535 and 0.565 read from Fig. 3a; with 1/cos: 0.034-0.045; one sine 0.035 | no |
| C-03: J_CPGE, J_shift | 0.25, 0.32 | 0.39, 0.24 | same refit | no |
| B-03, I-5: D(0) about twice the largest C | 2 | 1.22/0.57 = 2.1 in Fig. 3; 1.22/0.90 = 1.4 against Fig. 5c | largest C overall is 0.90 | only for the angle series |
| C-05 | factor about 7 | 7.1 | 0.565/0.08 | yes |
| D-08 | -0.54, +0.23; a = -0.27, +0.86 | -0.54, +0.25; -0.27, +0.86 | D+L2+E = -0.42-0.15+0.03; 0.86-0.61; a = D-L2 | yes |
| Methods Topic 4 | 0.09 nA; 2.9e2 nA | same | 1.6e-19 x 1e-14 x 5.1e-11 / (9.11e-31 x 1e-3); 0.57 x 509 | yes, but conditional on the axis being a ratio |
| D-06 | plotted mean 0.76 | 0.763 | rerun | yes |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py --paper`: 31 exact, 1 (D-07) as words only, 4 not found. The five were checked by hand and are verbatim: B-06 and D-09 run across page breaks, C-06 has a hyphen lost at a line break ("spin-momentum"), D-06 is printed inside Fig. 3d, D-07 is a formula. Fig. 1's substrate label and the polar lobes of Fig. 2c,d were checked on the page images.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Appendix A of the synthesis was compared with it by script after the corrections: no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Zero at normal incidence, odd parity and theory all fit photon drag | yes, I-1 | none | — |
| D-09 | Two waveplate methods agree on odd parity | yes, I-1, I-4 | none | — |
| C-03 | CPGE and drag have different angle laws (sin theta, sin 2theta) | partly | numbers corrected, reply answered; verdict and severity kept | — |
| C-04 | The claim is hedged in Sec. III ("can have contribution"); Fermi arcs expected | yes, I-2 (abstract is unhedged; arcs are on a side face) | none | — |
| C-09 | C rises with thickness, which a pure surface current should not | yes, I-3 | none | — |
| C-10 | Hedged "unlikely"; trend opposite to strain relaxation | yes, I-3; no strain measured | none | — |
| E-02 | Theory ties photon drag to quantum geometry | yes | none | — |
| B-01 | PLD from a stoichiometric target | yes, I-6 | none | — |
| B-03 | Polarity reversal toward contacts shows centring is meaningful; helicity term cannot be thermal | partly | reply added to block; Major kept, since D and L2 readings depend on it | — |
| B-09 | The Fig. 5 caption calls the quantity photocurrent; amplitudes scale with power, so only the label is wrong | partly | verdict Contradicted to Partially Supported; severity Major to Minor; confidence High to Medium | Fig. 5 caption (p. 6) and Fig. 5a: proportional amplitudes; the linear-regime conclusion stands once the unit is corrected |
| C-02 | A sign convention; odd parity unaffected | yes; L1 differs in size too, which a sign does not explain | none | — |
| C-08 | Monotonic rise over three films | yes | none | — |
| D-03 | Only "suggests" SPGE; sin theta is predicted by [30, 31] | yes, I-7 | none | — |
| D-04 | McIver saw transverse L2 and D and suggested photon drag | no | answered: needs broken y mirror, not shown; verdict, severity kept (Medium confidence) | — |
| D-07 | The top arrows show the axis is polarization azimuth; data then fit | partly | verdict Contradicted to Partially Supported; severity Major to Minor | top-axis arrows of Figs. 6 and 7b (pp. 7-8): horizontal at 0, vertical at 90; the linear-polarization terms and their parity stand |
| D-08 | Separate runs; qualitative agreement is all that is claimed | yes: the sign reversal for one light state is not covered | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | McIver et al. misdescribed | as in section 1 | group_B, group_D, synthesis, ref_25, citations.json | B-03, D-04 | no |
| 2 | Optics-curve comparison omitted two points and the 1/cos case | refitted and weakened | group_C, synthesis, 05_methods | C-03 | no |
| 3 | B-09 severity and verdict | see section 5; moved from main problems to minor | group_B, synthesis, 05_methods, claims.json | B-09 | yes |
| 4 | D-07 severity and verdict | see section 5; removed from I-4 | group_D, synthesis, 05_methods, claims.json | D-07 | yes |
| 5 | "Twice the largest C" ignored Fig. 5c | restricted to the angle series | group_B, synthesis, 05_methods | B-03 | no |
| 6 | Size estimate compared only under the ratio reading | both readings stated | 05_methods, synthesis | none | no |
| 7 | Redrawn figure titled Fig. 5a as "current / intensity" (that label is Fig. 5b's) | panel retitled | figures/angle_sign_and_power.png | none | no |
| 8 | Fig. 5b D at 40 mW read as 0.66 | 0.64 | 00_extraction | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its old sense.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009, C-010 and C-011 were read as abstracts only; preprints stood in for the published versions of C-001 to C-005 and C-008.
