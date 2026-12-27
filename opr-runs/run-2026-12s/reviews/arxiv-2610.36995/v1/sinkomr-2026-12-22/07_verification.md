# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Boekholt and Güntherodt 1991 | none | could not open | — | E-08 stays Cannot Evaluate; marked unverified |
| C-014 | Ding et al. 1996 (record of reference 9) | metadata | could not open (record only, no abstract) | — | added to the table; statement marked as a record lookup |

Valid: C-001 to C-012 (12 sources). Abstract-only sources (C-001, C-002, C-005, C-008) were re-read through api.openalex.org; full-text sources were checked in the copies fetched during the review. The record lookup matched 12 entries, failed once for C-007 (HTTP 429; authors, title, volume and article number checked against api.openalex.org instead) and had no identifier for C-013.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | 4.7 at r = 65% | 4.71 | 1.65/0.35 | yes |
| B-07 | 39 at r = 95% | 39 | 1.95/0.05 | yes |
| E-04 | ratios 1.5, 2.2, 1.1 | 1.53, 2.17, 1.09 | √((1+r)/(1−r)) for r = 0.40, 0.65, 0.09 | yes |
| A-01 | −0.07% | −0.074% | (5.397 − 5.401)/5.401 | yes |
| Ref 19 (C-005) | 0.28% | 0.278% | (5.414 − 5.399)/5.399 | yes |
| D-02, D-03, I-3 (Fig. 3b) | 118 cm−1 xx/yy ≈ 1.7 | ≈ 1.45 (this check), 1.7 (Phase 0) | peak heights about 17 and 12 px above local baseline | roughly; now given as 1.5 to 1.7 |
| D-03, I-3 (Fig. 3b) | 460 cm−1 about twice as strong in yy | about 2 | 16 px / 8 px | yes |
| D-03, I-3 (Fig. 3b) | all peaks offset by about 11 cm−1 | 118, 290, 460 and ~61 cm−1 offset by about 11 to 15; Si peak not offset (about 530 in b and d) | pixel columns against the printed ticks | no; corrected |

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 31 exact, D-06 as words only, B-03 and F-04 not found. The last three were checked by hand and are verbatim (a table cell; a sentence broken by a figure and page number; a line-break hyphen). The quotations used for the Critical and Major findings were found in the text.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding. Group D and E summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | the modes activated by the modulation peak along b, 61 cm−1 stays isotropic, and Pb-doping work ties optical anisotropy to the modulation | yes: none of this removes the modulation from the Raman measurement; C-010 reports UV peaks and a chemical change | none; caveat on C-010 added | — |
| E-10 | band replicas are seen only along b | yes | none | — |
| E-02 | Table I shows the 532 nm maximum and the 660 nm collapse | yes: for 118 cm−1 only | none | — |
| E-05 | the change with excitation energy cannot be a structural selection rule | yes: it implicates electronic states but does not isolate a resonance | none | — |
| E-04 | three wavelengths already peak in the middle | yes | none | — |
| E-07 | the excitation dependence shows the contrast is electronic | partly | severity lowered Major → Minor | p.6, Fig. 4d–f, Table I: the dependence on photon energy carries the conclusion (as narrowed under E-05) without the 0.3% sentence |
| D-01 | angles with uncertainties are given and Fig. S4 is cited | yes: the figure was not supplied | none | — |
| D-02 | the yy-only low-frequency line agrees with bulk | yes | none; figure reading corrected | — |
| D-03 | Fig. 3 plainly shows polarization-dependent flake spectra | no | severity lowered Major → Minor | II, p.4–5, Fig. 3b,d,f: the sentence claims anisotropy, which is visible; the weak 118 cm−1 contrast is counted under D-02 |
| F-04 | the paper says one flake was used (p.4) | yes: the conclusion goes on to claim robustness | none | — |
| A-05 | the paper itself cites earlier a/b differences; the novelty sentence carries no result | no | severity lowered Major → Minor | II, p.3 ("previous studies have reported that polarized Raman spectra measured along the a and b crystallographic directions exhibit differences"): no assignment or measurement depends on the novelty sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 treated two symmetry channels as one mode: p.4 assigns the crossed (xy) feature, Table I labels parallel-channel values | Contradicted → Unsupported (Cosmetic), confidence High → Medium; block rewritten | group_D, synthesis | D-06 | yes |
| 2 | E-03 said the caption disagrees with Table I; between 458 and 532 nm it largely agrees | Contradicted → Partially Supported (Minor) | group_E, synthesis | E-03 | yes |
| 3 | A-05 rated above the rubric's test | Major → Minor; issue I-4 moved to section 4; note that ref 52 assigns ~50 cm−1 to Bi vibrations | group_A, synthesis | A-05 | no |
| 4 | D-03 rated above the rubric's test | Major → Minor | group_D, synthesis | D-03 | no |
| 5 | E-07 rated above the rubric's test | Major → Minor | group_E, synthesis | E-07 | no |
| 6 | Fig. 3b described as offset as a whole; Si peak is not offset | wording corrected; ratio given as 1.5 to 1.7 | 00, group_D, 05, synthesis | D-02, D-03 | no |
| 7 | C-010 used without saying its peaks are in the UV | caveat added | group_E, synthesis | E-06 | no |
| 8 | Ref 9 record statement had no citation entry | C-014 added | citations.json, synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use in that sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (reference 42): E-08 stays Cannot Evaluate, and E-04 notes the profiles were not read. C-014: the volume error in the paper's reference 9 rests on the bibliographic record only.
