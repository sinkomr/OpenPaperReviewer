# Verification log

Done in a fresh context: yes
Web access: yes (sources were re-read from the copies downloaded in this run; records were looked up again with `verify_citations.py`)

## 1. Sources

No source has the result error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Niehues et al. 2018 (ref. 38) | metadata | could not open | — | stays unverified; no verdict rests on it (D-06 rests on C-005) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010 (9 sources). Records: 10 of 10 match (the C-005 title was compared by hand, because the registry title carries markup). Recorded quotations were found in the downloaded texts for all nine. The −0.5 cm⁻¹/% slope of C-003 was also read off Fig. 2b of the preprint, and the two drift lengths of C-010 off its text. The paper's references that the scrutiny blocks mention only as records (26–28, SI 2) support no statement in the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | drift 40, 120, 190 nm | 39, 119, 188 nm | µτ = (0.3/0.02585 V) × 1.1 ns = 1.28×10⁻⁸ cm²/V; × 304, 931, 1470 V/cm | yes |
| C-05, I-1 | upper end 0.2 µm | 0.41 µm at 6.5 %/µm (end of Fig. 2e scale) | 6.5 × 49 meV/µm = 3190 V/cm; × µτ | range completed (correction 1) |
| C-02 | 16 nm | 16 nm | 0.25 × 49 meV/µm = 123 V/cm; × µτ | yes |
| D-03, I-4 | 1.72 cm⁻¹; 3.4 %; 3.6 %/µm; 2.0 % | same | 1.81 × 0.95; 1.72/0.5; 1.9 × 0.95/0.5; 1.9/0.95 | yes |
| E-01, I-5, figure | 22.7 µm² (10 µm circle); 27 (scale bar); 30–36 all red | 23.0; 27.2; 30.7–36 | own pixel count of Fig. 5b, fitted yellow circle R = 221 px, 45,163 red pixels inside (29 % of the circle) | yes, within 2 % |
| C-04 | 21 meV; about 25 times centre; 10 times SiN | 20.7 meV; 28 (23–34); 9.5 | Fig. 3d: dashed lines 81 px at 195.5 px per 0.05 eV; peaks about 1980, 210, 70 a.u. | yes |
| B-04, I-1 | AFM SG zero for r < 4.7 µm | same | Fig. S11c read again | yes |
| E-03 | 4×10¹² cm⁻²; Auger/(1/τ) about 60 at 12 µW | 3.8×10¹²; 58 | 3.82×10¹⁴ photons/s × 0.05 × 1.1 ns / 5.55×10⁻⁹ cm²; 0.14 × n × 1.1 ns | yes; density is without Auger loss (correction 5) |
| C-09 | 23 and 38 µm²; drawn radius 2.5 µm | 23.3 and 38.5 µm²; 2.4 µm | π(4.2² − 3.2²), π(4.3² − 2.5²); Fig. 3c circle 133 px = 5 µm, inner 64 px | yes |
| A-07 | text 100 times plot | 75/0.75 = 143/1.43 = 100 | Fig. S4 read again | yes |

## 3. Quotations

All 37 claim texts were matched against the extraction: 33 exactly; A-02, A-03, B-01 and C-06 only differ by end-of-line hyphenation and were matched after removing it. Quoted phrases in the scrutiny blocks and synthesis were matched mechanically; the unmatched ones are the reviewer's own wording or contain math characters. No misquotation was found.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections. No mismatch between blocks, synthesis appendix and `claims.json` remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Point m has the largest SG and enhancement (p. 25); SG and bright region coincide (p. 19); diffusivity rises at high density (p. 22) | partly | answered with evidence: PL SG at m about 0.45 %/µm (drift about 30 nm), S6b gradient alternates in sign, 12 µW map similar | — |
| C-07, F-01 | Three criteria including an 8 meV shift exclude non-funnelled pixels | yes (static thresholds, C-05) | none | — |
| A-05 | Sealed pit and open hole give different shapes, so air matters | yes (other differences; funnelling not shown) | none | — |
| A-04 | A transient pressure difference during stamp release | no | answered: not proposed or modelled in the paper | — |
| A-06 | Similar pull-off on SiO2 and suspended SiN shows adhesion is not the cause (p. 18) | yes: tip on bare surfaces is not flake adhesion | none | — |
| B-01 | PL and Raman also find strain near the rim | yes: they do not validate the AFM distribution | none | — |
| B-03 | Line cuts and PL show a low pit gradient; only pit 1 is the control | no | severity lowered, Major to Minor | Fig. S6a and S11a (within about ±0.3 %/µm), Fig. 4c and p. 5 (< 0.25 %/µm): the pit control stands |
| B-04 | The S6b cut shows SG over 2.4 µm from the trench towards the centre | partly | verdict lowered, Contradicted to Partially Supported; severity stays Major | SI p. 19, Fig. S6b: holds on that cut; not on Fig. 2e or S11c, so the claim survives only in that narrower form |
| B-05 | PL reads low through averaging; Raman and AFM agree (p. 6) | yes (D-03, D-04) | none | — |
| D-03 | The published ref. 36, or 633 nm excitation, may give 0.95 | yes (stated, confidence Medium) | none | — |
| E-01 | The value counts only inside the hole, perhaps at another scale | partly | answered with evidence: red fills 29 % of the circle at any scale | — |
| E-02 | The claim is only relative: hole against pit | yes (narrower form) | none | — |
| F-02 | 3 µm² is an estimate from the reported length | partly | answered: the source gives lengths up to about 2.9 µm, not an area | — |
| F-03, F-04 | Trions are seen only on the rim, funnelling elsewhere | yes: that separation is the narrower form | none | — |
| F-05 | The paper says earlier methods are limited by funnelling efficiency and drift–diffusion competition | no | severity lowered, Major to Minor | pp. 1–2, the paragraph following the claim: the limitation is stated; the failure to show funnelling here is carried by C-05 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Drift range omitted the steepest AFM value and the S6b, S11 and density replies | Added 0.4 µm bound and answers | group_C, group_E, 06 | C-05, E-02 | no |
| 2 | B-04 judged Contradicted although Fig. S6b supports it on one cut | Partially Supported | group_B, 06, claims.json | B-04 | yes |
| 3 | B-03 rated Major | Minor; moved to section 4 | group_B, 06, claims.json | B-03 | severity only |
| 4 | F-05 rated Major without the paper's caveat | Minor; moved to section 4; issue I-7 retitled | group_F, 06, claims.json | F-05 | severity only |
| 5 | Exciton density did not say it ignores Auger loss | Self-consistent value added (about 1.6×10¹¹ cm⁻², Auger still about 25 times 1/τ) | group_E, 05, 06 | E-03 | no |
| 6 | Longest funnelling length of ref. 18 given as about 2.5 µm | About 2.9 µm | ref_18, group_F, 06 | F-01, F-02 | no |
| 7 | Strain-narrowing alternative did not say how large its effect is | Added from C-005 (about 75 % in peak height) | group_C, 06, citations.json | C-05 | no |
| 8 | C-04 did not note that about 25 times matches the paper's "maximum about 30" | Added | group_C | C-04 | no |
| 9 | Two reference notes said records were still to be checked | Updated | ref_X05, ref_X10 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 38), none. The published version of ref. 36 was not opened; D-03 rests on its preprint. Preprints or accepted manuscripts stand in for C-001, C-002, C-005, C-006, C-008, C-009 and C-010.
