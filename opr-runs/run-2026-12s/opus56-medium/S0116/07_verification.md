# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001 to C-008 (8 sources). All eight records matched the identifier lookup. The recorded quotations were found in the copies downloaded in this run (C-001 to C-005, C-007 and C-008 full text; C-006 abstract). For C-001 to C-005 and C-007 the passages behind Major findings and Contradicted verdicts were read again. One statement taken from C-003 was worded too broadly and one use of C-002 was added; see section 6. The citations themselves were correct.

## 2. Numbers

Curve values were recomputed from the vector coordinates of the figures.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | 67 meV | 67 meV | 0.554 - 0.487 = 0.067 eV | yes |
| C-04 | FM change could be 27 meV | 24 meV | 0.554 - 0.53 = 0.024; AFM 0.487 - 0.46 = 0.027 eV | no, corrected |
| C-05, C-07, I-6 | E1 (FM) 0.40 ± 0.05 ps, +70%, over 7 standard errors | same | 0.97 - 0.57 = 0.40; sqrt(0.05² + 0.02²) = 0.054; 0.40/0.054 = 7.4 | yes |
| C-08, I-6 | 0.70 ± 0.21 ps | same | 3.10 - 2.4; sqrt(0.05² + 0.2²) = 0.206 | yes |
| B-03, I-4 | +12%, +5%, -10%; total 0.3% | +12.1, +5.1, -9.9%; ratio 1.003 | areas of the Fig. 1g curves, 0 to -3, -3.8 to -6, -6 to -12 eV | yes |
| B-05, I-5 | shift 0.02 to 0.10 eV | 0.021 and 0.097 eV | E = ħ²(3π²n)^(2/3)/2m with m = 0.3: 0.056 to 0.036 eV at 1e19, 0.262 to 0.165 eV at 1e20 | yes |
| D-04, I-1 | share 55% (3d3/2), 61% (3d5/2); about 40% from heights | 55%, 61%; heights 99/(152 + 99) = 39%; equal-width fit 41% (3d3/2) and 48% (3d5/2) | least-squares fit of two doublets to Fig. 5c | yes |
| D-04, I-1 | limit 19% | 19.3% | 0.4/2.07; the assigned share would need 0.8 to 1.1 Sb (0.40 and 0.55 × 2.07) | yes |
| D-04 | height ratio 0.67 and 0.52 | same | 152/228; 99/190 | yes |
| D-06 | 55% to about 6% | 5 to 7% | same fit, treated crystal | yes |
| D-07 | 8% against 65%; depth factor 1.5 | 9/114 = 8%; 99/152 = 65%; 1.51 | exp(-5/8.5)/exp(-5/5) | yes, with assumed escape depths |
| D-02, I-2 | Mn 2p3/2 loses a third of its area | -31%, but Te 3d5/2 loses 46% on its own panel | 638 to 640.5 eV: 328 to 333; 640.5 to 643 eV: 582 to 290 | number yes, inference no; corrected |
| D-03 | width 1.28 to 0.82 eV, peak -0.16 eV | same | half-height width in Fig. 5b | yes |
| C-13 | -30% and a factor of 2 after scaling | -31%; 2.1 | (19/20)/(41/30) = 0.70; (127/38)/(38/24) = 2.1 | yes |
| C-13, I-3 | E1 signals of Figs. 3 and 4 disagree | they agree within about 5 to 8 points | Fig. 4 is taken at the delay of the E2 maximum. E1 in Fig. 3 at those delays: FM 35 and 30%, AFM 37 and 34%; Fig. 4: 37 and 38%, 42 and 41% | no, removed |
| C-11 | 44% to 25% | same; 35% to 24% over 0.5 to 0.78 eV | mean of Fig. 4c curves | yes, window dependence added |
| C-12 | factors 2.6 and 3.3 | same | 142/55; 127/38 | yes |

## 3. Quotations

All 46 claim texts were compared with the paper's text: 43 matched exactly. B-03 and E-04 differ only in the spacing of symbols and formulas, and C-13 only in a hyphen lost at a line break ("stoichiometrydependent"); all three were checked by hand and are correct. Every other quotation of 12 characters or more in the phase files was matched mechanically; those not in the paper are source quotations or coverage-table openings. None was wrong or mislocated.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json`, which was built from the blocks. B-09 listed B-03 under blocked-by although it fails on its own ground (no resonant data after treatment); the line was removed.

## 5. Defence pass

There are no Critical findings.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The same gains appear at V1 and V2 in the AFM pair (Fig. 4b) | yes, in B-03: the AFM pair also differs in sign near -2.4 eV | none | — |
| B-06 | Alkali-metal doping shifts bands through a surface field, which bulk hydrogen lacks (p. 2) | yes: bulk donors need no field, and refs. [18] and [26] report doping | none; Major kept, because the paper's contrast between local change and doping rests on it | — |
| B-09 | The arrows in Fig. 1g fall at Mn 3d energies in Fig. 2a | yes: the strongest Mn peak is unchanged and no treated crystal was measured on resonance | wording of the C-003 statement corrected | — |
| B-10 | The sentence says only "suggests", and core levels support it | yes: judged in D-02 to D-06; the abstract drops the hedge | none | — |
| C-05 | The text reports the AFM slowing, and "minor" is a fair word for 11% to 29% | yes: the 70% change at E1 is not mentioned | none | — |
| C-09 | More hot electrons are seen in the AFM crystal, as expected | yes: healing is assumed and the FM E1 change is left out | none | — |
| C-13 | The caption of Fig. 3 defines I0, and that of Fig. 4 states the delay | no | answered with evidence: two objections corrected. Dose, fluence, the near-zero I0 and one pair per composition remain | — |
| C-14 | The valence band shows a similar change in states | yes: the pump signal depends on population and matrix elements | none | — |
| D-02 | The paper names a second, reduced-valence Mn component (p. 5) | partly | area argument replaced by the change in line shape | — |
| D-03 | Two Te sites exist, and a relative shift narrows the sum | yes: no fit is shown, and the change is opposite to the signature in ref. [26] | intensity 1 eV above the peak added | — |
| D-04 | The assignment is called tentative (p. 5) | yes: the conclusions rely on the core levels, and the amount excludes it even at 40% | equal-width fit added | — |
| D-05 | Cleaved in vacuum; Te 3d shows no oxide line and Sb 4d almost no second species | Sb 4d yes; Te no | answered with evidence: in C-005 Sb oxidizes and the Te lines do not change | — |
| D-06 | Hydrogen could act on neighbours of the antisite | yes: depends on D-04; donor character | ref. [26] on removal of oxide by HCl added | — |
| D-07 | Absence in the surface-sensitive mode means bulk | yes: a species buried deeply enough could not give half of the 3d signal | that step added; "do not describe the same surface" softened | — |
| E-01 | Ref. [18] finds hydrogen at Mn-on-Sb antisites | yes, in E-01: the word "only" fails | none | — |
| E-03 | Core levels, valence band and ref. [18] agree | yes: verdict is already Partially Supported | none | — |
| E-04 | Opposite responses with composition point to defects | yes: verdict is already Partially Supported | none | — |
| E-05 | Defect chemistry in ref. [9] makes acceptors the likely sites | yes: likely is not "showed" | none | — |
| E-06 | Ref. [18] reports binding mainly at Mn on Sb sites | yes: the paper's own data do not rank sites | none | — |

All 19 Major ratings were re-rated on the rubric's tests. In each, a headline claim or a substantial conclusion needs narrowing or evidence it lacks. No passage of the paper answers any of them in full, so none was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I0 was called undefined; the Fig. 3 caption defines it as the equilibrium spectrum at negative delays | Objection restated: the ratio is used where I0 is nearly zero | 00, group_C, 05, 06 | C-13 | no |
| 2 | Figs. 3 and 4 were said to disagree on E1; the difference comes from the delay used in Fig. 4 | Removed | group_C, 06 | C-13 | no |
| 3 | The Mn 2p loss of a third of the area was used as evidence, though Te 3d loses more | Replaced by the change in line shape | group_D, 06 | D-02 | no |
| 4 | FM gap change given as possibly 27 meV | 24 meV; summary reworded | group_C | C-04 | no |
| 5 | C-003 was said to find Te p states dominant near the valence band maximum | Now: dominant in the change caused by Mn on Sb sites; the paper's own statement added | group_B, ref_9 | B-09 | no |
| 6 | The Sb 4d spectrum was said to show no second species at all | "almost no"; about 8% remains | group_D, 05, 06 | D-05, D-07 | no |
| 7 | "two sentences earlier" was inaccurate | "earlier in the same paragraph" | group_B | B-06 | no |
| 8 | Blocked-by line on B-09 did not fit the rubric's rule | Removed | group_B | B-09 | no |
| 9 | Evidence was missing on Te oxide, the oxide removal by HCl, the Te 3d tail, the fit width and the C-11 window | Added | group_C, group_D, ref_26, ref_A_ghosh, 06, citations.json | C-11, D-03 to D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there are none) and no remaining copy of the statements corrected above.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The escape depths in D-07 and the band mass in B-05 are general estimates without a source, as the synthesis says in Appendix C.
