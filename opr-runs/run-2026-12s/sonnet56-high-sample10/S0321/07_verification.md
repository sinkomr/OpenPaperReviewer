# Verification log

Done in a fresh context: yes (a separate agent with the phase files, scripts, review folder, paper and downloaded sources, not the reasoning that produced them)
Web access: yes (some publisher hosts refused by the network settings)

## 1. Sources

Record lookup (`verify_citations.py`): 16 records match, 1 reported mismatch (C-015: the reference text gave no year; 2021 added, authors, title and identifier agree).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Witte et al. 2002, CeCu2 | metadata | could not open | — | stays unverified; only A-04 (Cannot Evaluate) rests on it |
| C-012 | Čermák et al. 2019 | full_text | error | unsupported | cited in Methods Topics 4 and 5 for requirements it does not state; those are now marked as reviewer judgement. Other uses stand |
| C-017 | Deng and McIntyre 2025 | abstract | error | unsupported | cited in Methods Topics 1 and 2 for requirements it does not state; limited to resolution convolution; quotation replaced by one from the abstract |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-013, C-014, C-015, C-016 (14 sources). Abstracts of C-001–C-006, C-009–C-011 and C-013 were fetched again from OpenAlex and hold the recorded quotations (some differ only in mathematical markup). For C-008, C-012, C-014, C-015 and C-016 the quotation and supporting passages were checked in downloaded copies of the full text. C-008's quotation lacked a comma of the source and was corrected. C-016 states 620 K as background taken from its own reference, not as a new measurement. C-015 offers the 7.5 meV assignment as a speculation that its CF model then supports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: ground-doublet population at 300, 650, 750 K | 0.29, 0.21, 0.20 | 0.292, 0.209, 0.199 | 1/Σexp(−E_i/kT), eight doublets, k = 0.08617 meV/K | yes |
| D-01: p0(T)/p0(300 K) | 0.72, 0.68 | 0.716, 0.681 | ratios of the above | yes |
| D-01, I-1, limits: floor for equal population | 0.30 | 0.43 | (1/8)/0.292 | **no**, corrected |
| E-06: first excited over ground population at 650, 750 K | 0.90–0.91 | 0.90, 0.91 | exp(−5.79/kT) | yes |
| D-06: Debye–Waller expectation | about 0.6 | 0.60 | exp(−ΔB·Q²/8π²), ΔB = 0.6 Å², Q = 4.08 Å⁻¹, times 0.68 (B values assumed) | yes |
| D-06, F-05: transverse area ratios, q = 0.3–0.5 | 0.27–0.65 | 650 K: 0.50, 0.58, 0.65; 750 K: 0.27, 0.52, 0.65 | areas read from Fig. 2b (enlarged; readings confirmed) | yes |
| D-06: peak-height ratios | 0.6–1.8 | 0.58–1.75 | (area/width) ratios | yes |
| D-06: Fig. 2b is integrated area | 2,300 and 1,400 at q = 0.5 | 2,260 and 1,530 | πhΓ/2 with h = 450 and 650 counts from Fig. 1 | yes (area, not height) |
| F-05: "no well-constrained point exceeds its 300 K weight; only q = 0.1" | — | longitudinal areas exceed 300 K at q = 0.2, 0.3 (650 K), 0.4 (750 K) | Fig. 4b read enlarged: 300 K 1340, 1460, 1860, 2000; 650 K 2720, 1750, 1130, 1700; 750 K 2080, 1410, 2510, 1210 (q = 0.2–0.5) | **no**, corrected |
| F-05: longitudinal summed ratios, q = 0.3–0.5 (added) | 0.86 ± 0.21, 0.96 ± 0.21 | same | 4580/5320 and 5130/5320; errors in quadrature | yes |
| F-04: "650 and 750 K agree within errors" | — | longitudinal q = 0.4: 2510±200 against 1130±140 | difference over combined error about 5.6 | **no**, corrected |
| D-07: "q dependence is real" | — | at most about 2 combined errors between q = 0.3 and 0.5 | (1550−640)/√(430²+120²) = 2.0 | **overstated**, corrected |
| D-08: rise from q = 0.4 to 0.5 | 0.4 meV, about 2 errors each | 2.2 (650 K), 1.5 (750 K) | 0.40/√(0.15²+0.10²); 0.45/√(0.25²+0.15²) | partly, corrected |
| D-08: constant-energy χ² | 7 (3 dof), 4 (4 dof) | 7.2, 3.7 | weighted mean; errors read from Fig. 2a | yes; "fits acceptably" softened to "not excluded" |
| E-08: longitudinal fall (added) | about 3 errors | 3.0 (650 K) | (12.33−11.05)/√(0.42²+0.1²), Fig. 4a | yes |
| E-01: LA velocity | 2.2–2.8 km/s | 2.23, 2.75 | E/(ħ·0.204 Å⁻¹) | yes |
| C-01: TA velocity | 3.5 km/s | 3.45 | 3.3 meV/(ħ·0.145 Å⁻¹) | yes |
| D-02: Bose factor, 300 to 650 K | about twofold | 2.1 at 3.3 meV, 2.0 at 9 meV | n+1 ratios | yes |
| F-08, I-6: DFT against data | 50–90% for longitudinal 3.0–3.7 meV | 62%, 50% transverse; 88% against 3.7; 130% against 3.0 | 5.35/3.3, 8.7/5.8, 6.95/3.7, 6.95/3.0 | **no** for 3.0, corrected |
| F-07, I-7: longitudinal 300 K widths | 3.15–3.8, 3.2–3.8 meV | 2.85–3.8 (q = 0.2–0.5) | Fig. 4c | **no**, corrected |

## 3. Quotations

All 49 claim texts were matched against the paper's extracted text by `build_claims.py`: 42 exact, 6 as words only (A-05, B-01, B-03, C-03, D-10, E-04: citation numbers, symbols and page breaks), 1 not found (A-08: the superscripts of the term symbol). The numbers of C-03, D-10 and E-04 and the text of A-08 were checked by hand and are verbatim. Other quotations in the synthesis and scrutiny files were searched in the same text; the only unmatched one from the paper is the C-03 sentence, verbatim in the layout extraction.

One statement about the paper was wrong: F-04 and I-4 said the body never discusses a suppression at 750 K. Page 8 says the lower level "becomes strongly suppressed" at q = 0.4–0.5 in the passage on 750 K, and "becomes nearly invisible at 750 K". Corrected: the body does not argue that the coupling weakens.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after rebuilding `claims.json` from the registry and the blocks. The group D summary counts were updated for D-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Against low temperature, about 80% of ground-state weight is gone: "strongly" is right | no | verdict lowered to Partially Supported, Confidence Medium; severity stays Critical (the narrower statement removes F-05's premise) | p. 5: the sentence names no reference temperature; it survives only as suppression relative to low temperature |
| D-06 | "More intense" means peak height (p. 5, "enhanced peak intensity") | partly | answered with evidence | — (Fig. 2 caption calls the plotted areas "peak intensities") |
| D-11 | Narrowing and q dependence together are unusual for an isolated level | partly | answered with evidence; TA shifts at 650 K added | — |
| E-08 | Flat at 300 K, falls by about 1.2 meV at high T; an isolated level should not disperse | partly | answered with evidence; observation now credited in the synthesis | — |
| F-02 | Narrowing on heating and longitudinal dispersion | partly | answered with evidence | — |
| F-04 | Lower transverse areas and fainter lower level at 750 K | no; review also misstated the 650/750 K differences | answered with evidence; text corrected | — |
| F-05 | "Re-emerge" means visibility; some longitudinal areas exceed the population value | no | answered with evidence; statement corrected; Confidence Medium | — |
| F-06 | Single longitudinal areas exceed 300 K | partly | answered with evidence; Confidence Medium | — |
| F-09 | The signatures together are compelling | yes, in F-02 and D-11 | none | — |
| F-10 | "Can couple" needs only one example | yes: the one example is not established | none | — |
| A-07 | 670 against 636 K is a background slip on which nothing is built | no | severity lowered Major → Minor | p. 3: introductory sentence; Sec. III and the conclusion never use the value. The confound with magnetic order arises with either value and is weighed in F-02 and F-04 |
| C-05 | A tentative remark about 300 K | no | severity lowered Major → Minor | p. 11: the conclusion places the signatures mainly at elevated temperatures; p. 7 calls 300 K longitudinal coupling weak. No conclusion needs the 300 K remark |
| D-03 | Thermal effects are only offered as the "main" cause of a peak's loss | no | severity lowered Major → Minor; unfitted excess near 2–7 meV added | p. 11: no conclusion rests on the cause of the transverse loss; the premise that matters is judged in D-01 |
| D-07 | Thermal factors cannot depend on q | partly | answered with evidence (errors added) | — |
| D-08 | The upturn follows the TA trend | yes | significance values corrected | — |
| D-09 | Offered as an interpretation ("can be understood") | yes: there is no gain to interpret | none | — |
| D-10 | The sentence is conditional ("would then provide") | no | answered in the block; Confidence Medium | — |
| E-01 | The peak overlaps the CF level; coupling could soften the mode | no | answered with evidence | — |
| E-05 | 10 meV agrees with DFT 10.5 meV | partly | severity lowered Major → Minor; verdict kept | pp. 8–9: the longitudinal coupling argument uses the values at q = 0.3–0.5 and the calculated branch, not this assignment |
| E-06 | An excited-state line would not depend on q | no | answered with evidence; Confidence Medium | — |
| E-09 | A q-dependent energy is not single-ion behaviour | yes (two energies, no areas) | none | — |
| F-03 | The lower level shifts and vanishes at high T | yes, via D-03 and E-06 | none | — |
| F-07 | The sentence sums up both paths, not each signature on each | yes | width range corrected | — |
| F-08 | Overlap of energies is support | yes (the narrower statement) | DFT percentages corrected | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Equal-population floor given as 0.30 | 0.43 | group D, synthesis | D-01 | no |
| 2 | D-01 judged Contradicted although the suppression is large against low temperature | Partially Supported, narrower statement given; Confidence High → Medium | group D, synthesis | D-01 | yes |
| 3 | D-06 summary "lower at every q"; at q = 0.1, 0.2 fitted values are nominally higher | limited to q = 0.3–0.5 | group D | D-06 | no |
| 4 | F-05 ignored the longitudinal areas and misstated which points exceed 300 K | longitudinal ratios added; Confidence High → Medium (F-05, F-06) | group F, synthesis | F-05, F-06 | no |
| 5 | F-04: 650 and 750 K "agree within errors"; "body never discusses" 750 K suppression | corrected | group F, synthesis | F-04 | no |
| 6 | D-07: q dependence stated as clearly real | at most about 2σ | group D, synthesis | D-07 | no |
| 7 | D-08 significance | 1.5–2.2σ; "fits acceptably" → "not excluded" | group D, synthesis | D-08 | no |
| 8 | D-10, D-11: TA branch description omitted the 650 K shifts | corrected and added; D-10 Confidence High → Medium | group D, synthesis | D-10, D-11 | no |
| 9 | DFT percentages and 300 K width range | corrected | group F, synthesis, methods | F-07, F-08 | no |
| 10 | E-06 reply on q dependence missing | added; Confidence High → Medium | group E, synthesis | E-06 | no |
| 11 | Severities of A-07, C-05, D-03, E-05 above what the rubric's tests support | Major → Minor | groups A, C, D, E; synthesis | A-07, C-05, D-03, E-05 | no |
| 12 | C-012 and C-017 attributed requirements they do not state | rewritten; marked corrected | methods, citations table, synthesis | none | no |
| 13 | C-008 quotation punctuation; C-015 year | fixed | citations table, reference 8 note | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support, and no remaining copy of the wrong numbers above.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (reference 3 of the paper, Witte et al. 2002); only the verdict Cannot Evaluate on A-04 and the synthesis note that reference 3 was not reached. No Critical or Major finding and no Contradicted verdict rests on it.
