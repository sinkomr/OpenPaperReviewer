# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Deng et al., PRB 105, 224103 | full_text (preprint) | error | unsupported | One sentence of the F-03 block also hung "materials listed in C-007 are symmetry-indicated" on this source; rewritten. Verdict unchanged. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013 (12 sources).

Record lookup (`verify_citations.py`): 12 match; C-011 has no DOI or arXiv identifier (Zenodo record). Recorded quotations were found mechanically in the downloaded copies (C-001 to C-009, C-012, C-013), in the Crossref abstract (C-010) and in the downloaded Zenodo text (C-011). The passages behind the Major and Contradicted findings (C-001, C-002, C-003, C-004, C-005, C-013) were read at the relevant place.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-10, I-1: FWHM if 2.5 mV is rms | 6.2 meV total | 6.1 meV | Vm = √2·2.5 = 3.54; 1.7·3.54 = 6.01; √(6.01² + 1.30²) = 6.15 | no; corrected |
| D-10, I-1: FWHM if amplitude | 4.4 meV | 4.4 meV | √((1.7·2.5)² + 1.30²) = 4.44 | yes |
| D-10: thermal width | 1.3 meV | 1.30 meV | 3.5·0.0862·4.3 | yes |
| D-11, I-1: side-surface gaps in Fig. 4i | 26 and 6 meV | about 26 and 7 meV | image re-read: lines at about 10 px per meV in an enlarged crop | yes |
| D-11: couplings and single-bilayer gap | t ≈ 8, 5 meV; 10–16 meV | same | t1+t2 = 13, t1−t2 = 3; gaps 2t | yes |
| I-1: single-bilayer gap from ARPES | 18–22 meV | 14–23 meV | Γ̄ 35–40, Z̄ 5–7: 2t1 = (Γ+Z)/2 = 20–23.5; 2t2 = (Γ−Z)/2 = 14–17.5 | no; corrected |
| D-05: second maximum past the step top | 1.8 nm | 1.8–1.9 nm | 15.0–15.1 − 13.2 | yes |
| D-06: spacing over width | 3.3/2.2 ≈ 1.5; about 1 foot to top | same | 15.1 − 11.8 = 3.3; 13.0 − 11.0 = 2.0–2.2; foot to top 3.3 | yes |
| D-12: overlap across 2–3 nm | 0.13–0.26 | 0.13–0.26 | e^(−3/1.48), e^(−2/1.48) | yes |
| B-06: gap excess | about 50% | 54% | 200/130 | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 39 exact. F-02 was not matched because the text extraction joins "non-" and "symmetry-indicated" across a line break; checked by hand (p. 3), it is verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | The sentence says positions "as predicted by calculations"; topology rests on the DFT. | yes | none | — |
| C-01 | The evidence is in Supplementary Note 4. | yes: Cannot Evaluate, not wrong | none | — |
| D-03 | Supplementary Notes 5 and 6 hold the other step types. | yes | none | — |
| D-05 | "Roughly"; profiles from dI/dV maps broaden edges (p. 8); Fig. 4f agrees. | partly | severity lowered to Minor | pp. 7–8 and Fig. 4f: the two-channel observation and Fig. 4f positions do not depend on Fig. 4c's positions. The Contradicted verdict stays. |
| D-06 | Fig. 4f shows about half; other anti-double-tip arguments are independent. | partly | severity lowered to Minor | pp. 7–8 (Figs. S9, S10 arguments) and Fig. 4f: no conclusion rests on the ratio alone. |
| D-07 | The two decisive controls are stated and are in Figs. S9, S10. | yes | severity lowered to Minor | pp. 7–8; D-01 is Supported from Fig. 4, so adding the figures completes the record without changing a conclusion. |
| D-09 | "Rather weak" is qualitative; p. 9 also argues from spin polarization and corner localization. | yes: no resolved gap is not a measured weak coupling | none | — |
| D-10 | The resolution formula is given in Methods. | yes (FWHM, no line-shape model) | number corrected | — |
| D-11 | "Basically consistent" and "~6 meV" are approximate; the (100) surface is not a step. | yes: Fig. 4i reaches about 26 meV | none | — |
| D-14 | "Can be viewed as" is a picture supported by the spin Chern number. | yes | none | — |
| D-15 | Two channels with no visible gap are seen at BB' steps. | yes: narrowed to those steps | none | — |
| E-03 | p. 9 says ±2 was obtained for all kz planes; Sz ≈ 0.93 implies weak spin mixing. | partly: E-02 grants plausibility; the spin gap and spin–orbit statement are still absent | none | — |
| E-05 | Fig. 4i marks 6 meV as the tiny gap. | yes: it is the minimum | none | — |
| F-02 | The sentence rests jointly on STM and calculation. | yes: compatible, does not select | none | — |
| F-03 | "First" and the class follow from the calculation. | yes | none | — |
| F-04 | "Pathway" is prospective and p. 9 states the conditions. | partly | none: a headline claim that stands only in a narrower form is Major by the rubric | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ARPES-based bilayer gap 18–22 meV did not follow | 14–23 meV | 06 | D-11 (I-1) | no |
| 2 | Total width 6.2 meV | 6.1 meV | 06, group_D | D-10 | no |
| 3 | D-05, D-06, D-07 rated Major | Minor; moved from Major problems to section 4, with the figure | 06, group_D | D-05, D-06, D-07 | no |
| 4 | F-01 Partially Supported although the narrower statement equalled the claim ("individual" channels) | Supported, no severity | 06, group_F, ref_32 | F-01 | yes |
| 5 | Overextended use of C-008 | Sentence rewritten; status corrected | group_F, citations.json | F-03 | no |
| 6 | Wording implied the paper omits the whole ARPES result | Says which value comes from the cited work | 06 | D-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Journal versions were not opened where preprints were read; the supplement of the paper under review was not available.
