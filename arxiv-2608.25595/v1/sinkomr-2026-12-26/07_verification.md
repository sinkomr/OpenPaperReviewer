# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). Each supporting quotation was matched mechanically against the text of the copy read. Records: `verify_citations.py` gave 8 matches and 1 mismatch (C-007, first author), resolved by hand: the arXiv record lists "CRESST Collaboration" first and the PDF byline starts with Abdelhameed. C-003 and C-004 titles were not in the reference string as written by the record; first author and year agree. The published version of C-003 (Ref. [7]) was tried again and not obtained; E-11 rests on its preprint, at Medium confidence.

Refs. [17] and [27] of the paper are mentioned as not opened. No finding rests on them, so they have no entry in `citations.json`.

A web search for a published CaWO4 baseline resolution below those compared (E-09, E-10) found none.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-08, I-1 | 1.85, 1.36 | 1.85, 1.36 | 4/2.16; 4/2.94 | yes |
| D-03, E-06 | 26.5 %, 36 % | 26.5 %, 36.1 % | 0.78/2.94; 0.78/2.16 | yes |
| E-05 | mean 2.79 eV | 2.79 eV | (2.18+2.46+3.52+2.16+3.13+3.29)/6 = 16.74/6 | yes |
| E-05, I-1 | about 3.8 eV | 3.80 eV | 2.79 × 2.94/2.16 | yes |
| D-03, I-1 | ratios 0.92, 0.70 | 0.92, 0.70 | 3.51/3.81; 2.53/3.6 | yes |
| E-04 | 13.5 % | 13.5 % | mean of 8.4, 12.8, 9.5, 14.6, 14.0, 21.9 | yes |
| E-11 | 3.04 eV, 42 %, 45 % | 3.04, 42 %, 45 % | 2.16/0.71; 1.58/3.74; 1.78/3.94 | yes |
| C-04 | 1.9, 24, 12 | 1.85, 23.8, 12.1 | 0.37/0.20; 13.8/0.58; 44.2/3.66 | yes |
| C-05 | 3.9 % | 3.9 % | 325 × 120e-6 | yes |
| E-12 | 3.2 eV, 16 eV | 3.25, 16.2 | 19.47/6; × 5 | yes |

Figure values checked again: Fig. 10 (E-03), where detectors E and F are indeed exchanged relative to Table 1; Fig. 7 of C-002 (per-channel values).

## 3. Quotations

All 39 claim texts were matched against the paper's text: 30 exact, 6 as words only (B-02, B-05, C-02, E-05, E-06, E-12), 3 not found by the script (C-03, D-01, D-03). C-03, D-01 and D-03 were read by hand in the extracted text and agree; the misses come from line breaks, formulas and ellipses. E-01 was verbatim but stopped before "using test pulses that monitored the TES response", which changed its meaning (correction 1). Paper quotations inside the blocks were not all matched one by one.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No differences in verdict, severity or confidence between blocks and the synthesis table were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Secs 5.3 and 5.5 disclose the truncated fit, nonlinearity and the 26.5 % difference | no | answered with evidence: abstract and conclusion ignore the disclosure | — |
| E-05 | Abstract says "X-ray-based"; scaled by D's ratio the mean (3.8 eV) is still under 4 eV | partly | none: the absolute value still carries no systematic; headline rule gives Major | — |
| E-06 | Error is labelled "stat"; the companion's total uncertainty reaches 2.20 eV, near 2.16 | partly | answered with evidence | — |
| E-08 | Conclusion says "nearly a factor of two" | yes | none: the abstract says "a factor of two"; LED gives 1.36 | — |
| E-10 | No lower published CaWO4 value is known, including to this review | yes | none: the paper offers no comparison for "best" | — |
| E-01 | Test pulses monitored the response (Sec. 5.4) | no | answered: method now quoted; still no data, so verdict and severity stand | — |
| F-01 | Sec. 5.6 states the one-channel, one-crystal scope and consistent behaviour | partly | answered with evidence: abstract and conclusion drop the scope | — |
| F-03 | Fig. 11a's TES pulse shows no veto response | no | answered: wording corrected; it says nothing about veto noise | — |
| F-04 | Hardware built, operated and meets the goal; long-term test is the Technical Run's purpose (Sec. 6) | yes | none: stability and joint-configuration data are still not shown | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 quotation was cut before the named method; review said the 10 % figure had no definition | Full sentence quoted; finding restated as no data and no stated statistic | 02, 03 (E), 06 | E-01 | no |
| 2 | Companion's ± 0.74 eV presented as an independent total uncertainty | Stated that it is derived from the LED–55Fe comparison in this paper | 03 (D, E), 04, 06, citations.json | D-02, D-03, E-05, E-06, E-08 | no |
| 3 | Synthesis said no veto data support the reverse cross-talk direction | Fig. 11a gives one example TES pulse; what is missing is veto noise and resolution data | 03 (F), 06 | F-01, F-03 | no |
| 4 | I-5 said thresholds are not given for the deployed detectors | 5σ estimates are given; measured trigger thresholds are not | 06 | F-04 | no |
| 5 | E-07 and F-01 wording garbled | Rewritten | 03 (E, F) | E-07, F-01 | no |
| 6 | D-02 and F-01 did not record the paper's own disclosures; C-01 did not answer the "illustrative template" reading | Added | 03 (C, D, F) | C-01, D-02, F-01 | no |
| 7 | Citation verification marked partial although no source relied on is unverified | Set to all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where a preprint is listed.
