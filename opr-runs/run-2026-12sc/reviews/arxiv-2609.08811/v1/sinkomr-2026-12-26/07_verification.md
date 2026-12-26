# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened.

Valid: C-001 to C-012 and C-014 (13 sources). Records looked up with `verify_citations.py`: 12 matched; C-005 differed in year only (arXiv 2025 against the journal year 2026 in the entry), and the entry was restated (correction 5). Quotations of the full-text sources were matched mechanically against the downloaded texts; those of C-009, C-011 and C-014 against OpenAlex abstracts. The passages of [19] (C-001), [18] (C-002), Sauer et al. (C-003), [17] (C-004) and [16] (C-007) that the findings rest on were read at those places. There is no C-013.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | 43 %, 16 % | 42.9 %, 15.6 % | 15/35; 15/96 | yes |
| C-08 | class 3 ≈ 4×10^-4 | 4.19×10^-4 | refit of Fig. 4a curves | yes |
| C-08 | ambiguous 2/3 events ≈ 10 % of 3-click window | 7.2–10.0 %; per assigned class 3, 4.1–7.3 % below 0.99; class mean 0.993–0.995 | refit, three sets of weights | restated (correction 1) |
| C-01, C-08 | valleys about 1.5 times the model | 1.40, 1.51 | 228/162; 127/84 | yes |
| C-07 | 9×10^-5 plotted; 5.4–6.9×10^-5 refit | same | Fig. 5; refit | yes |
| C-05 | 6.475 and 9.529 ns | 6.475, 9.529 | refit, area weights | yes |
| D-01, D-02 | 61, 34.5, 39.6; 163, 41.0, 38.4 ps | same within 1 ps | Fig. 6a (Major finding) | yes |
| C-03 | 0.071, 0.037, 0.105 from both ratios | 0.071, 0.037, 0.105 and 0.109 | 2×0.0356; 3×0.0123; 3 ln(1+p/(1−p)) with p/(1−p) = 0.0356 or 3×0.0123 | partly (correction 3) |
| A-02 | mean fall 14.33 ns, spread 13 % | 14.33, 13.3 % | (14.1+13.5+15.4)/3; 1.9/14.33 | yes |
| C-02 | 1.11 MHz | 1.114 MHz | 8 × (1 − e^-0.15) | yes |
| D-07 | 14 % | 13.9 % | 1 − e^-0.15 | yes |
| Cosmetic | factor about 3.7 | 3.66, 3.65, 3.68 | 128/35; 241/66; 353/96 | yes |

## 3. Quotations

The 35 claim texts were matched against the text of the PDF: 33 exact. B-06 matches as words only because a page number falls inside the sentence (pp. 6–7); read against the text, it is verbatim. B-07 (Minor) was not matched because of a line-break hyphen in "photon-number-resolution"; read by eye, it is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py`: no mismatch of verdict, severity or confidence. The synthesis appendix was updated for D-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 | The leakage of 0.01 % is stated, and the 99 % holds as a class average | partly | answered with evidence: the class-3 average is above 0.99 in the refit, but 4–7 % of class-3 assignments are below it, and the abstract says each event. Major kept | — |
| D-01 | Edge data fall at every step; Sec. IV claims only < 41 ps for n ≥ 2 | partly | answered with evidence: the CFD data rise from n = 2 to 3, the abstract is unrestricted, no error bars. Major kept (headline claim has to be narrowed) | — |
| D-04 | The level was not scanned, and the paper says it was not optimized for single photons | partly | verdict kept (the "only ... can be used" consequence fails); severity lowered Major to Minor | p. 4: the threshold is "suitable for all photon numbers, and not specifically optimized for low single-photon jitter"; abstract and Sec. IV report the CFD and edge jitters as measured results, which stand (D-03, D-05), so only the stated reason needs correcting |
| B-06 | "Previously shown techniques" means the statistical and probabilistic ones discussed ([13], [18]) | partly | answered: the sentence is unrestricted and [19], cited by the paper, identifies single events. Contradicted, Major kept: the conclusion it calls most important must be narrowed | — |
| E-02 | Boundaries are robust to the prior (p. 5); windows need no post-processing | partly | answered: that is robustness to the prior only, and no latency is measured. Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The "about 10 % of the 3-click window" figure depended on area weights and did not answer the per-class question | Replaced with per-class fractions below 0.99 (4–7 %) and the class mean; authors' reply added | group_C, 06 | C-08 | no |
| 2 | D-04 rated Major although the paper states the threshold was not optimized and no conclusion changes | Severity Minor; moved from Main problems to Minor points; issues renumbered | group_D, 06, claims.json | D-04 | severity only |
| 3 | "0.105 from both ratios" | 0.105 and 0.109 | 05, 06 | C-03 | no |
| 4 | [19]'s pulse rate given as "1–500 kHz-class, several trigger levels" | 100 kHz, 25 trigger thresholds | ref_19 | B-01, B-06 | no |
| 5 | C-005 entry gave a journal venue and year that were not looked up, under an arXiv identifier | Restated as the arXiv record, journal venue noted as the paper lists it | citations.json, ref_23, 06 | C-01, C-08 | no |
| 6 | Registry said B-06's sentence cites [19]; it carries no citation | Corrected | 02 | B-06 | no |
| 7 | C-014 left unverified at metadata level | Abstract opened; confirmed; citation verification now `all` | citations.json, run.json, 06 | — | no |
| 8 | Replies from the paper not addressed for D-01, B-06, E-02 | Added | group_B, group_D, group_E, 06 | D-01, B-06, E-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the sources read as arXiv copies were not opened; for [17] (B-07, Cannot Evaluate) this matters and is stated.
