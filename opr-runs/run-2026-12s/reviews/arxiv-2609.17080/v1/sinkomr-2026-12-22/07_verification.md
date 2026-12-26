# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open in a way that changes a finding. Three sources remain unverified (record or abstract only):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ahlheim et al. 1988 | metadata | could not open | — | stays unverified; marked in the synthesis |
| C-010 | Očko et al. 2001 | abstract | could not open (abstract silent on the point) | — | stays unverified; A-06 says so |
| C-011 | Ali et al. 2023 | metadata | could not open | — | stays unverified; marked in the synthesis |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012 (9 sources). The record lookup matched all 12 entries. C-001 to C-004 and C-006 were matched against the fetched full texts; the abstracts for C-005, C-007, C-008 and C-012 were fetched again. The quotations recorded for C-001 and C-007 were not verbatim and were replaced (Section 6). Ref. [10] was relied on in one sentence of E-05 without being opened; the sentence was reworded. The Phase 1 record check of the paper's 50 references was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Fig. 4b | T*max 45.0, 44.1, 43.7, 44.1, 40.3 K | same within reading | Fig. 4b rendered at 300 dpi | yes |
| C-04 | 2.2 K expected, 4.7 K seen | 2.23; 4.7 | 8.9 × 0.25; 45.0 − 40.3 | yes |
| B-03 | θ negative, θc ≈ −82 K | −82 K | Fig. 2: slope (565 − 345)/180 = 1.222; intercept +101 | yes |
| B-05 | 2.0 %, 2.6 %; square roots 0.141, 0.160 | 1.99 %, 2.57 %; 0.141, 0.160 | C/0.375 | yes |
| C-08 | −5.07, −5.93, −4.80, about −3.8 K/x | −5.07, −5.93, −4.80, −3.77 and −3.76 | least-squares lines | yes |
| D-02 | 16.2 ± 5.4; 5.4 ± 4.1 K/GPa | 16.3 ± 5.4; 5.4 ± 4.1 | line fit with and without x = 0.1 | yes |
| E-03 | factor 1.9 | 1.90 | 1/0.527; Fig. 6 point re-read | yes |
| E-04 | 15.8, 14.4, 10.7 % per 1 % La | 15.8, 14.4, 10.7 | (1 − Tc/Tc0)/x | yes |
| E-07 | χ = 0.97 ± 0.17 and 0.41 ± 0.18; 0.69 with Tc0 = 0.37 K | 0.97, 0.41; 0.99 and 0.69 with 0.37 K | Eq. S3 refit; uncertainties reproduced only with the x = 0 point in the residuals | values yes; interpretation amended |
| D-07 | 1.5 and 0.9 K/GPa | 1.53, 0.90 | 0.26/0.17; 0.27/0.30 | yes |
| A-07 | −0.25 GPa | 0.252 | 168 × 0.0015 | yes |
| F-02 | 14 T in [1] | 14 T | read in the source | yes |

## 3. Quotations

All 43 claim texts were matched by script: 38 exact. C-02, C-03, D-01, D-02 and E-07 were not matched (symbols, ellipses) and were checked by hand against the text; all are verbatim. The quotations from the paper in the scrutiny blocks of C-03, C-04, B-05, D-04 and E-07 were checked by hand and are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`, which is built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | All substituted crystals lie below x = 0, the largest shift is at the largest x, and the only inversion (0.4 K) is small; the 3 K offset is between two studies, not within one series | partly: the review states the x = 0.1 drop and the spread | none; re-rated Major: a headline trend stands only in the narrower form "lower at x = 0.1", and no within-series spread is given | — |
| C-04 (Major) | The paper hedges ("likely", p. 2; "consistent with", Summary), the sign follows the measured pressure slope, and pp. 4–5 allow a disorder contribution | the p. 4–5 passage was not cited | answered with evidence: added to C-04 and I-1. Major kept, because the abstract and Summary attribute the shift to expansion without that caveat | — |
| F-01 (Major) | The claim says only "may imply"; [18] also reads the sensitivity of T0 to sample quality as consistent with itinerancy | no | answered with evidence: added to F-01 and I-2. Major kept as a judgement (the Introduction speaks of "the itinerant nature of phase I"); a reader could reasonably rate this hedged pointer Minor | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-07 said the lower bound is not reproduced without saying in the synthesis that Tc0 = 0.37 K reproduces both bounds | stated the dependence on Tc0; summary and strongest reading rewritten | group_E, synthesis, claims.json | E-07 | no |
| 2 | C-001 quotation was not the wording at the URL read | replaced with the arXiv abstract wording | citations.json, ref_1, group_F | F-02 | no |
| 3 | C-007 quotation silently altered the source's spelling | replaced with verbatim text | citations.json | B-09 | no |
| 4 | Methods Topics 3 and 5 attached sources to statements of standard practice they do not make | reworded so each source supports only what it shows | 05_methods | none | no |
| 5 | E-05 asserted a result of the unopened Ref. [10] | reworded as what the paper cites | group_E | E-05 | no |
| 6 | C-04 and I-1 omitted the paper's own disorder caveat | added | group_C, synthesis | C-04 | no |
| 7 | F-01 and I-2 omitted the authors' best reply | added, with [18] | group_F, synthesis, citations.json | F-01 | no |
| 8 | D-04 omitted the older-batch remark in [30] | added | group_D | D-04 | no |
| 9 | Synthesis wording: "measured La content" at x = 0.01 (not measured); "not 2" for a ratio the paper does not state; unclear phrase on low-temperature resistivity | corrected | synthesis | C-08, E-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the replaced wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the CeCu2.2Si2 points of Fig. 6; the review's ranking uses the value quoted in C-004), C-010 (anisotropy of (Ce,La)Cu2Si2 in A-06), C-011 (bulk modulus in A-07, D-05, D-06). No Critical severity or Contradicted verdict rests on them.
