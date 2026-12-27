# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by identifier; source texts were the copies downloaded in this run, opened again here)

## 1. Sources

No source has the result error or could not open among those a Major finding or a Contradicted verdict rests on.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Minkov et al., Fiz. Tekn. Poluprov. 58, 434 (2024), ref. [8] | none | could not open | — | stays unverified; A-03 and A-04 stay Cannot Evaluate |
| C-008 | Andlauer and Vogl, Phys. Rev. B 80, 035304, ref. [10] | metadata | could not open | — | stays unverified; D-04 confidence stays Medium |

Valid: C-001 to C-006 (6 sources; records matched by identifier lookup; recorded quotations found in the preprint texts; Fig. 1 of the C-002 preprint looked at for the low-field SdH densities).

C-009 to C-014 (the paper's references [2], [3], [5], [6], [7], [9]) were named in Phase 1 by a record check but had no citation id. Entries were added. Records match; content not opened, and no statement of the review rests on it.

## 2. Numbers

Densities in 10^11 cm^-2.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-3: calculated sum at −3.75 V | 0.28 | 0.28 | curves of Fig. 8: 0.17 + 0.11 | yes |
| D-03: measured sum over calculated | 1.75 | 1.75 | 0.49 / 0.28 (0.55 / 0.28 = 1.96) | yes |
| D-03: calculated sum at −3.25 V | 0.43 | 0.42 | 0.27 + 0.16 | yes, within reading error |
| Synthesis summary: shortfall | "about half" | 43–49 % | 1 − 0.28/0.49; 1 − 0.28/0.55 | reworded to "about 40–50 % near −3.75 V" |
| E-02, I-2: clear two-peak totals | 0.8–1.1 | 0.81–1.07 | series 4, −2.5 to −0.75 V | yes |
| C-03: single-branch frequency | about 4 T | 4.14 T | n h/e, n = 1.0 | yes |
| C-02: resolution | 0.41, 0.54, 0.56, 0.42 T | 0.41, 0.54, 0.56, 0.42 T | 1/(1/B_min − 1/B_max) for the stated windows | yes |
| C-02: separation over resolution | 1.4–1.6 | 1.42–1.59 | 0.65, 0.85, 0.88, 0.60 T over the above | yes |
| B-03: sum at label 4.0 V | 4.23 | 4.23 | (7.2 + 10.3) × 0.24180 | yes |
| C-04: gap at −2.75 V | 0.25, 33 % | 0.25, 33 % | 0.76 − 0.51; 0.25/0.76; quadrature of 0.11 and 0.10 = 0.15 | yes |
| B-05: line at −4.75 V | −4.31 | −4.31 | 0.44 − 4.75 (n − p read: 0.45 − 4.5 = −4.05) | yes |

## 3. Quotations

All 23 claim texts were matched against a non-layout extraction of the PDF with `build_claims.py`: 17 exact; 5 (A-02, B-01, B-05, D-01, D-03) match when numbers and symbols are ignored; 1 (C-05) was not matched because it runs across the page break from p. 3 to p. 4. It was checked by hand against the PDF and is verbatim and correctly located; D-03 was also read against p. 4.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agreed with the blocks before the defence pass; C-05 was then changed in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Major) | The sentence means two spin-branch oscillations, and nothing else in the paper depends on it | partly | severity lowered to Minor; verdict stays Contradicted | Abstract (p. 1) and both summaries (p. 4): no novelty statement; they rest on the two-branch result, which C-001 and C-002 do not report, so every conclusion stands once the sentence is corrected |
| D-03 (Major) | The individual branches agree, κ was fixed on positive Vg only, and p. 3 warns that the two-carrier n is uncertain | mostly | answered with evidence (branch values at −3.75 V added); Major stands: the p. 3 caveat does not cover the SdH data | — |
| E-01 (Major) | p. 2 and the conclusions (p. 4) name 32 nm wells | yes | none; the abstract ignores the restriction | — |
| E-02 (Major) | p. 1 defines the idealized model: one branch empties and only single-spin states remain, yet two are seen at all negative Vg studied; p. 3 says the literature assumes single-spin states | yes, but with one error (correction 2) | correction made; Major stands: the paper gives no Vg or density at which the idealized model empties the branch in this structure | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | arXiv:2308.01745 was said to be by the same authors | five of the paper's six authors (Germanenko is not on it; Aleshkin is) | group_C.md, ref_13.md, 06_synthesis.md | C-05 | no |
| 2 | 0.5×10^11 cm^-2 was used as if it showed where the idealized model might empty a branch; it is the paper's extrapolation from [8] | reworded | group_E.md, 06_synthesis.md | E-02 | no |
| 3 | C-05 severity Major | Minor; issue I-4 moved to section 4 of the synthesis | group_C.md, ref_13.md, 06_synthesis.md | C-05 | no (severity only) |
| 4 | "Underestimates by about half" | "by about 40–50 % near −3.75 V" | 06_synthesis.md | D-03 | no |
| 5 | Methods Topic 4 attributed a requirement of standard practice to C-003 | marked as reviewer judgement | 05_methods.md | D-01 | no |
| 6 | Record check of Aleshkin et al. not filled in; six sources had no citation id | filled in; C-009 to C-014 added | ref_14.md, citations.json, 06_synthesis.md | — | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [8]): what the earlier work showed about branch persistence and the 0.5×10^11 cm^-2 extrapolation (A-03, A-04, mentioned in I-2). C-008 (ref. [10]): whether it gives a reason for the dielectric constant (D-04). C-009 to C-014: record only; no statement rests on their content. No Major finding's verdict and no Contradicted verdict rests on an unverified source.
