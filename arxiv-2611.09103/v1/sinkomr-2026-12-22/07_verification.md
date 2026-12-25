# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hong et al. 2015 (paper ref. 11) | none | could not open (earlier phase; not retried) | — | D-10 stays Cannot Evaluate |
| C-010 | Liu et al. 2014 (paper ref. 32) | none | could not open (earlier phase; not retried) | — | C-01 does not rest on it |
| C-011 | Zenodo record 23949233 | none | could not open (host blocked) | — | G-05 stays Cannot Evaluate |
| C-012 to C-015 | paper refs. 34, 36, 35, 37 | none | not opened; were mentioned in blocks without a table entry | — | entries added as unverified |

Valid: C-001 to C-008 (8 sources). Their records match Crossref or arXiv (one arXiv lookup for C-005 timed out and matched on retry), and each recorded quotation was found in the downloaded text. The C-008 quotation did not contain the value it supports (570 meV) and was replaced by one that does. The assignment of the two temperature coefficients in C-007 (E2g −0.013, A1g −0.017 cm⁻¹/K, monolayer) agrees with its text; its table gives −0.016 for A1g, which changes nothing.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Raman slopes | 0.090 and 0.167 cm⁻¹/µm | 0.090, 0.167 | line ends 382.49→383.84 and 402.7→405.19 over 15 µm | yes |
| D-04, ratio to stated | 2.2 | 2.19, 2.22 | 0.090/0.041; 0.167/0.075 | yes |
| D-09 | 1.12×10¹³ cm⁻² | 1.12 | 2.48/2.22 | yes |
| C-01 doping-only E2g | 0.37 cm⁻¹ | 0.37 | 2.48/2.22 × 0.6/1.8 | yes |
| C-01 two-variable | +0.15 %, +1.0×10¹³ | 0.153 %, 1.03 | det 14.25; ε = 2.18/14.25, n = 14.73/14.25 | yes |
| C-01 range for γ 0.64–1.10 | 0.12–0.21 % | 0.12–0.21 | same system | yes |
| D-07 | 2 % strain, 13 cm⁻¹ | 2.1 %, 13.6 | 2.5/1.21; 6.6 × 2.07 | yes |
| D-09 splitting growth | about 39 meV | 38.6 | E_F = πħ²n/2m*, n = 1.13×10¹³, m* = 0.35 m₀ | yes |
| E-06 | 65 K, 0.8 cm⁻¹ | 65 K, 0.84 | 1.1/0.017; × 0.013 | yes |
| B-01 | 195 and 148 counts, 25 % drop | 195, 147 | colour matching of Fig. 2a | yes |
| B-02 | 0.70, 0.87, 30 % above 1 | 0.70, 0.87, 30 % | colour matching of Fig. 2b | yes |
| B-03 | 1.8301, 1.8267 eV | 1.8302, 1.8267 | colour matching of Fig. 2c | yes |
| B-04 | A 1.821, 1.833 eV; trion 1.782, 1.796; heights 201, 97 | same | zoom of Fig. 2d,e | yes |
| D-01, D-03 | E2g 101→180; A1g 175→287 | 100→180; 176→285 | colour matching of Fig. 3a,b | yes |
| E-01 | exponents about 1.2 | about 1.2 | log–log fit of Fig. 4a markers | yes |
| E-04 | E2g +0.25 cm⁻¹ at 10 mW in Fig. 4d | +0.2 | 379.68 − 379.48 | corrected |

The distance axis of Fig. 3e,f follows the arrow of Fig. 3a, from the bottom (defective) edge to the apex, so the sign stated for Fig. 3e is right.

## 3. Quotations

All 42 claim texts were matched against the paper's text: 40 exact, F-07 as words only (a page number falls inside the sentence) and G-01 not found (a hyphen lost at a line break). Both were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. After the changes below, verdict, severity and confidence agree between the blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | PL and Raman indicate electrons; sulfur vacancies are the usual CVD defect | yes, F-01 and C-02 | none. The optical gradient is a different claim (B-01), not a narrower defect claim; this is a judgement, confidence stays Medium | — |
| F-03, E-07 | The abstract hedges ("likely"); the electron-density part of E-07 holds | yes: the electron part is F-02; the vacancy part has no specific evidence, and p. 9 says "confirm" | none | — |
| F-04 | The SI caption says the gradient follows the gas flow, defects downstream; the Conclusion says depletion is directional | no: the review said the orientation was not shown and that depletion predicts a radial pattern | answered with evidence; geometry objection withdrawn. Verdict and severity kept: a stated orientation for one unlocated flake does not establish depletion, and p. 10 says "demonstrate". Lowering to Major as an openly worded proposal was considered and is a close call | — |
| G-02, G-03 | The flake is a usable gradient sample | yes | none | — |
| B-02 | Fig. 2e shows trion dominance in the defective region | yes, B-02 and B-04 | none | — |
| B-03 | Gap narrowing is a side remark | no | severity lowered Major → Minor | Abstract and Conclusion (p. 10) rest on electron density and never use a gap change, so every conclusion stands once "indicating bandgap narrowing" is removed |
| B-04 | The spectra are single illustrative pixels | yes: the text calls them "characteristic" | none | — |
| C-01 | p. 7: strain would not move A1g this much | yes, D-07 covers A1g; the E2g gradient remains | none | — |
| C-02 | Some experiments support vacancy donors | yes | none | — |
| D-06, D-09 | The review's own decomposition puts most of the A1g shift on doping | yes: 10 mW illumination and a strain term narrow it | none | — |
| E-04 | The Fig. 4 spots may not be the ends of the line cut | partly | answered in the block (a smaller offset is possible, the opposite sign is not on this gradient); confidence High → Medium | — |
| F-02 | The maps show the trion rise expected from doping | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-04 and I-2 said the flake's orientation to the flow is not shown and that the proposal does not fit the geometry, without the SI caption's statement or the directional wording | rewritten to quote the statement and say what is still missing | group_F, synthesis, methods | F-04 | no |
| 2 | D-02 was Contradicted, but intensity does decrease along the arrow of Fig. 3a; only the direction is unnamed | Supported; removed from minor points and checklist row | group_D, synthesis, methods | D-02 | yes: Contradicted/Cosmetic → Supported |
| 3 | B-03 rated Major | Minor (defence pass) | group_B, synthesis | B-03 | severity |
| 4 | I-4 said both example-spectrum intensities lie outside the map scale; only 97 counts is at its floor (100), where pixels saturate | reworded | group_B, synthesis | B-04 | no |
| 5 | E-04 confidence High although spot positions are unknown; offset read as +0.25; the −1.35 not marked as end to end | Medium; +0.2; marked | group_E, synthesis | E-04 | confidence |
| 6 | E-01 stated from recall what exponent range ref. 35 assigns to excitons | replaced by a statement that it was not opened | group_E | E-01 | no |
| 7 | Refs. 34–37 missing from the citations table | C-012 to C-015 added | citations.json, group_D, group_E, synthesis | D-09, E-01, E-03 | no |
| 8 | G-04 listed as blocked by F-03 although it also fails on its own (no activation measured) | blocked-by removed | group_G | G-04 | no |
| 9 | C-008 quotation lacked the number; C-011 note incomplete | quotation and notes updated | citations.json | B-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 (D-10, the literature range), C-010 (how growth strain is usually distributed; no verdict rests on it), C-011 (G-05), C-012 to C-015 (only the statements that these references were not read). No Critical severity and no Contradicted verdict rests on an unverified source.

Not checked: the Zenodo data, so all figure values come from pixels and colours; the novelty search behind G-01 was not repeated.
