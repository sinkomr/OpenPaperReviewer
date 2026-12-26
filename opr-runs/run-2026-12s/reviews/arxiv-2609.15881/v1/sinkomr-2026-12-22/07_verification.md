# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error, and none cited for a statement was left unopened.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

- C-001: full text reopened (140-hour soak; reverse leakage stabilizes after about 30 h). The arXiv record lookup timed out twice; the published version, doi:10.1063/5.0185566, matched.
- C-002: record matched; the recorded quotation and the 900 °C sensing statement were found in the full text.
- C-004: record matched; the recorded quotation was found in the text.
- C-003, C-005: records matched; the abstract quotations recorded in Phase 4 stand. C-005 supports only the description of the device, and no window is taken from it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | N signal above Mg after about 300 h | yes | Fig. 5b 8-9; Fig. 4b about 7.8 at 300 h, 3.9 at 1085 h | yes |
| D-07 | 39, 17, 27 (signal) | yes | Fig. 6b; 39/17 = 2.3 | yes |
| D-07, I-1 | 64, 32, 46 (sensitivity) | yes | Fig. 7a; 64/32 = 2.0, 46/32 = 1.44 | yes |
| E-09, I-4 | 16-24 mV drop | yes | 0.12 × 0.2 = 0.024 V; 0.032 × 0.5 = 0.016 V. With Rs read as 0.17 at 76 h: 0.020 V; the drop still does not grow | yes; Fig. 7c last point added |
| F-02, I-5 | NO⁻ about tenfold lower | yes | Fig. 8: about 10 against 80-100 counts | yes |
| E-03 | Mg 0.12-0.19 eV after about 830 h | yes | Fig. 7b | yes |
| E-04 | 1.68-1.77 eV | yes | kT = 0.07523 eV; A*T² = 3.125e7; J0 = 2e-3 gives 1.77, 6e-3 gives 1.68 | yes |

## 3. Quotations

All 61 claim texts were matched by script: 49 exact, 10 as words only, 2 not found. A-05 and D-07 were checked by hand: both are verbatim, and the mismatch is a line-break hyphen ("Mg-based", "break-in"). The word-only matches that carry Major findings (D-12, D-13, E-05) were compared by eye and agree apart from symbols and line breaks.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The only change to a rating (D-07 confidence) was made in both the block and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | Rectification and the p-type behavior of the Cr2O3 family | yes: rectification also occurs without a p-layer; cited p-type data are for Mg doping | none | — |
| D-05 | "Performance" means sensitivity (Fig. 7a) | partly | answered in the block; headline claim, stays Major | — |
| D-07 | The text itself calls the Pt device the most variable | no | confidence High to Medium ("stable" undefined); Major kept, since Sec. 5 still says relative stability | — |
| D-11 | The next abstract sentence gives each device's history | yes: the narrower form is stated | none (headline) | — |
| D-12, D-13 | The N failure time is stated in the abstract | yes: Sec. 5 goes on to say otherwise | none | — |
| D-14 | S2 states the device-to-device variance | no | added to block and I-2; conclusions ignore it, Major kept | — |
| E-05 | Sec. 4.1 calls the barrier effective and generic | yes: location at the interfaces and the fit parameters remain open | none (headline) | — |
| E-06 | Sec. 5 says only "consistent with" | yes: the abstract says "confirmed" | none | — |
| E-09 | "Consistent with" is hedged; an interfacial layer need not act as an ohmic resistance | partly | caveat added to block and I-4; headline, stays Major | — |
| F-02 | The thinner film and different reference growth are stated | yes: F-03 and the conclusion go on to claim retention | none | — |
| F-03, F-04 | No N is seen in Ga2O3; one device was flat for about 800 h | yes | none | — |
| F-08, F-09 | TEM shows real restructuring under a reducing gas | yes: cause and the p-n devices are untested | none | — |
| G-01 | "Candidates" is modest and the target streams are hypoxic | partly | answered in block and I-7; headline, stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Confidence too high for an undefined term | High to Medium | group_D.md, 06_synthesis.md | D-07 | no |
| 2 | The paper's own statement on device spread was only partly reported | Added | group_D.md, 06_synthesis.md | D-14 | no |
| 3 | Series-resistance argument omitted the 3.7 Ω cm² point and assumed an ohmic layer; current cited to Fig. 4c instead of 4a | Stated and corrected | group_E.md, 06_synthesis.md | E-09 | no |
| 4 | Author replies not recorded | Added | group_D.md, group_G.md, 06_synthesis.md | D-05, G-01 | no |
| 5 | Citation note did not record the lookup result | Updated | citations.json | A-01, A-05, A-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
