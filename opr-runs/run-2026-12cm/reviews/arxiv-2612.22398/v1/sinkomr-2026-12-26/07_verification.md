# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none was left unopened. Records for all 13 entries were looked up with `verify_citations.py` (13 matches). Quotations for the full-text sources were matched against the downloaded copies. Abstract-only quotations (C-004, C-010, C-011, C-013) were kept as Phase 4 recorded them.

Valid: C-001 to C-013 (13 sources). C-009 was raised from abstract to full text: an open copy of the published article is at OSTI, which Phase 4 had not found. The review's sentence that its abstract did not address canting now says that the article reports no canting measurement.

Sign conventions checked in the sources: C-001 writes H = +Σ J S·S, so Jc < 0 is ferromagnetic (Eq. 1); C-002 writes H = −Σ J S·S with positive (ferromagnetic) interlayer values.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | out-of-phase mode has zero net moment | zero | m1 = −m2 gives m1 + m2 = 0 | yes, for identical layers in a uniform field |
| C-01 | field on layer 1 is +λM2 | +λM2 | −∂(−λM1·M2)/∂M1 | yes |
| D-01, tilted piece at 100 GHz | 3.64 to 4.15 T, mean difference 0.05 T | 3.64 to 4.15 T, 0.046 T | HA/2 + √(HA²/4 + 3.486²), HA = 3.486 − Hr1 | yes |
| D-01, 19 K | rms 0.09 to 0.20 T | 0.088 to 0.203 T | HA 0.95 and 1.11 T, γ 28.35 and 28.69 | yes |
| D-01, added | angle sensitivity | 3.995, 3.89, 3.44 T at 80°, 75°, 60° against 4.084 T at 90° | equilibrium angle and Smit–Beljers frequency, HA = 1.11 T | new |
| D-01, added | line from magnetometry HA | 4.32 T at 100 GHz | HA = 1.5 T | new |
| D-02, I-2 | "order 10 T" | 19 T and 16 T | 3 × 0.730 meV and 3 × 0.61 meV, over 0.1158 meV/T | refined |
| D-03 | unstable below about 0.6 T | 0.58 T | 1.52 − 0.94 | yes |
| A-07, A-08 | 28.7, 28.4 GHz/T; 1.62 ± 0.05 T | same | refit of the Fig. 3 readings | yes |
| A-10 | µ0M ≈ 0.26 T; neutron anisotropy 0.65 T | 0.257 T; 0.65 T | 3 µB per 136 Å³; 2 × 0.025 × 1.5 / 0.1158 | yes |
| B-04 | k = 1.6 × 10⁻⁷ Å⁻¹, Dk² 8 × 10⁻¹³ meV | 1.6 × 10⁻⁶ Å⁻¹, 7 × 10⁻¹¹ meV | π / (2 × 10⁶ Å) | no; corrected, conclusion unchanged |
| E-03 | +59%, +7%, −20% | same | from the six couplings | yes |

Values read from Figs. 1 to 4 were compared with the embedded images; Figs. 2 to 4 readings agree within reading error.

## 3. Quotations

All 42 claim texts were matched by `build_claims.py`: 36 exact, 2 as words only (A-05, F-03), 4 not found (A-10, D-07, E-01, F-04). Those four were compared by eye with the extracted text; they are split by page or column breaks, symbols or hyphenation.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdict, severity and confidence agree with the synthesis table (checked by the validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Equal γ and a shared temperature scale point to one lattice | yes: a second region of the same crystal shares both | none | — |
| B-06, D-01 | The line recurs in samples of other thickness (p. 3) | no | answered in the blocks and I-1: data not shown | — |
| C-03 | Surfaces or stacking faults give a weak allowed intensity, and Hr2 is weak | partly | answered: not proposed or demonstrated | — |
| D-02 | The text does not equate HE with one bond constant (p. 6) | yes: the net coupling still has the opposite sign | none | — |
| D-03 | The paper states H + HA > 2HE is needed (p. 5) | yes: below that field the aligned state is unstable | none | — |
| D-04, D-05, D-06 | The trends are what an interlayer mode predicts | yes: orientation predicts them too | none | — |
| D-08, F-03 | Neutron fits cannot isolate a weak AFM path | yes: the data here do not establish the mode | none | — |
| D-09 | The text says only "likely" | yes: no evidence is offered | none | — |
| D-10 | DFT finds AF stacking competitive | yes: measurement shows a soft ferromagnet | none | — |
| D-11 | Correlations are reported near 60 K [16] | yes: detection limit | none | — |
| E-02 | The claim is about a calculation | yes: the abstract presents it as the microscopic network, and net coupling is not given | none | — |
| E-03 | All three couplings move toward AFM, and the text says what the temperature labels mean | no | verdict Partially Supported → Supported; severity Major → none | p. 6: the couplings for both structures, and "The temperature labels used in these calculations refer to the experimental lattice parameters and the associated thermally induced strain [15]". The direction holds for any coordination numbers |
| E-06 | Both show a rise on cooling | yes: the experimental half is not established | none | — |
| F-01 | Neutron terms are effective and model-dependent | partly | answered in F-01 and I-3 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Neutron sizes called very different; totals per spin are close | Totals given (0.73 and 0.61 meV) | group_F, group_D, synthesis, methods, ref_23 | F-01, D-02 | no |
| 2 | E-03 judged more harshly than its wording and the paper's caveat warrant | Supported, Medium | group_E, synthesis | E-03 | yes: severity Major → none |
| 3 | C-02 Unsupported although its observable conclusion follows from C-03 | Partially Supported | group_C, synthesis | C-02 | yes |
| 4 | Jz1 stated to be the nearest interlayer term; the main text does not say | "presumably the nearest" | group_E, synthesis, methods | E-02 | no |
| 5 | Wave number off by a factor of 10 | Corrected | group_B | B-04 | no |
| 6 | Source [15] read as abstract only | Full text read; wording, access and deep dive updated | citations.json, ref_15, group_D, synthesis | D-05, D-01 | no |
| 7 | Limits of the tilted-piece calculation understated | Angle sensitivity, magnetometry check and the thickness reply added | group_D, group_B, synthesis | D-01, B-06 | no |
| 8 | "Order of 10 T" loose | About 16 to 19 T, with the calculation | group_D, synthesis | D-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Four sources were read as abstracts only (C-004, C-010, C-011, C-013), and several as arXiv versions.
