# Verification log

Done in a fresh context: yes
Web access: yes (arxiv.org and api.openalex.org; Wiley, Optica, PMC, par.nsf.gov and zenodo not reachable and not attempted)

## 1. Sources

Record lookup on the 13 original entries: all match; C-007 and C-008 failed at first (HTTP 429) and matched on retry. Abstracts of C-001, C-007 to C-011 were reopened; C-002 (ref. 67) was checked against the full-text copy (SH minimum near half depth, pump and NA values). Quotations of C-003 to C-006, C-012 and C-013 were taken as recorded in Phase 4.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Zenodo record 23868415 | none | could not open | — | entry added (it was cited in the synthesis without one); no statement rests on it |
| C-015 | Correction to the paper's ref. 8 | metadata | notice not read | — | entry added (cited in Phase 1); no statement rests on it |

Valid: C-001 to C-013 (13 sources). Ref. 75 of the paper (behind C-09) has no identifier and was not found by a search of OpenAlex or arXiv.

## 2. Numbers

Fits are unweighted log-log fits on points digitised from Fig. 9d (spot-checked against a 600 dpi crop).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | 24, 32, 36, 40 kV/mm; −40 at 4×10^5 | same (−40.5) | Fig. 9c, d | yes |
| C-02 | P 1.6–1.8 P_S at 4×10^3 | 1.57, 1.81 | 1.13/0.72; 1.3/0.72 | yes |
| C-03, I-1 | peak 42.5 kV/mm | 42.5 | 1.7 kV / 40 µm | yes |
| C-04 | α 0.112; 0.115 without fastest | 0.112; 0.115 | joint fit | yes |
| C-04 | bulk α 0.132; 13–21 % above film | 0.132; 13–21 % | bulk fit against the four film points | yes |
| C-04, C-07 | film α 0.095–0.129; 8.8–12.5 kV/mm at 1.8 | same for the subsets used | the two fastest points alone give 0.076 and 15.7 | yes, for those subsets |
| D-06 | E_int 2.0, 3.4; 1, 3, 2 kV/mm | same | (E_C,f − \|E_C,b\|)/2 | yes |
| D-06 | about 3 and 4 kV/mm at half reverse swing | about 3 and 4 | (32 − 26)/2; (30.9 − 23)/2, read from Fig. 8 | yes |
| B-02 | 0.72 C/m^2 | 0.724 | 0.43 nC / (2 × 495 µm × 600 nm) | yes |
| C-08 | about 30 % below curve | 30 % | 25 / 35.8 at 1×10^5 | yes |
| D-02 | 2.7 for a factor of 6 | 2.73 | 17.5 / 6.4 | yes |
| D-03 | about 10 mV | 9.9 | 33 µA × 300 Ω | yes |

## 3. Quotations

All 30 claim texts were matched mechanically: 29 exact. B-04 was not matched because a page break and the Fig. 6 caption split it (pp.13–14); checked by hand, verbatim. The short quotations in the Major blocks were checked by hand.

## 4. Consistency

Before correction, verdicts, severities and confidences agreed between the blocks, Appendix A and `claims.json`. `claims.json` was rebuilt from the blocks after correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | p.16–17 says both extreme rates are at the limits of the setup | partly | kept; the abstract and discussion quote the range without the caveat | — |
| C-03 (Major) | the ramp up to the peak is the same for any peak voltage | no | verdict Contradicted to Unsupported, confidence Medium; severity kept | Fig. 9a, b (linear ramps): the response before the turnaround cannot depend on the peak. The finding survives because the fastest reading falls at the turnaround |
| C-04 (Major) | p.18 states the rate gap; p.17 says "approximately" | partly | answered in block and I-2; kept, since the abstract states one law over five orders | — |
| C-07 (Major) | p.18: every extrapolation lands near bulk, and caveats are stated | partly | answered in block; kept (headline, "showing that" rests on extrapolation) | — |
| D-04 (Major) | three finger devices all give E_C,f = 32 kV/mm (Fig. 7b) | no; the review said no replicate showed forward scatter | block, I-3 and summary corrected; verdict and severity kept (one planar device, difference at the field resolution) | — |
| D-05 (Major) | p.19 says the term was not quantified | yes | kept; abstract and conclusion list it as identified | — |
| D-06 (Major) | electrode length is part of geometry; differences exceed ±0.3 | yes | none | — |
| D-07 (Major) | bulk MgO:LN has 0–0.5 kV/mm; p.12 says "suggests" and asks for more study | no | answered in block; kept, p.19 drops the caveat | — |
| E-03 (Major) | the loop charge selects the SHM branch; open loop up to 100 kV/mm | partly | answered in I-4; kept, burial and isolation were not observed | — |
| F-01 (Major) | p.19 says the field–fidelity trade-off remains to be investigated | yes | none; the abstract claims guidelines for write and erase | — |
| F-02 (Major) | offered in the Discussion as an implication | yes | none; retention not measured | — |

Severity re-rated on the rubric's tests: no change. Headline claims judged Partially Supported are Major by the rubric's headline rule.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 said no replicate showed the scatter of E_C,f; I-3 called devices of different length nominally similar; "one device each" was assumed | Fig. 7b forward values added; wording limited to what is shown | group_D, 06 | D-04 | no |
| 2 | C-03 called the 4×10^5 peak the lowest of the fast ramps (it equals the 4×10^4 peak) and did not meet the causality reply | block rewritten | group_C, 06 | C-03 | Contradicted to Unsupported |
| 3 | C-08 was Contradicted although the paper says "Almost all" and "typical", and accounts for the exceptions (p.18) | narrowed form stated | group_C, 06 | C-08 | Contradicted to Partially Supported |
| 4 | C-09 treated the uncladded recipe as unheated; Table I gives no temperature for it | reworded | group_C, 06 | C-09 | Contradicted to Unsupported |
| 5 | D-07 and C-07 lacked the authors' best reply | added | group_C, group_D | C-07, D-07 | no |
| 6 | C-10 lacked its in-paper basis (Fig. 9d) | added | group_C | C-10 | no |
| 7 | Two outside sources had no citation entry | C-014, C-015 added | citations.json, 06 | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 and C-015; no verdict or severity rests on either.
