# Verification log

Done in a fresh context: yes (separate agent with the phase files and sources, without the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001 to C-008 (8 sources). Records: seven matched on lookup. C-001 was flagged for year only (arXiv record 2025, journal reference 2026); not an error. Texts read were the downloaded arXiv versions. Quotations matched mechanically for C-002 to C-008; C-001's was checked by eye (two-column layout breaks the match), and its Sec. II, Eq. 2 and Sec. IV were reread for B-09.

No outside source beyond these eight carries a statement in the review. References [1] and [4] to [11] appear only as records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09, I-1 | white levels -100.2, -99.3 dBc/Hz | -100.2, -99.2 to -99.3 | pixel rows of the embedded Fig. 1 right against its gridlines | yes |
| B-09 | +3.9 dB; -96.3, -95.4; margins 1.3, 0.4 | same | 10 log10(1008/410) = 3.91 | yes |
| Methods Topic 1 table | levels at 100 to 1400 tones | same | NSD(410) + 10 log10(N/410) | yes |
| Methods Topic 1 | 100-tone value within 1.4 dB | 1.3 dB | -105 - (-106.3) | corrected |
| B-03 | gains -3.7, -2.8, -3.7 dB; NRZ droop 3.9 dB | same | sin²(u)/u, sinc(f/fs), fs = 5 GSPS | yes |
| B-04 block | raw difference 1.2 dB at 1 Hz; 1.8 dB near 1.9 Hz | 0.8 dB; 1.8 dB | pixel rows of Fig. 1 right | first corrected |
| E-04 | 0.02 to 0.29 hits per detector per sample | same | 7.5 × 0.0025 to 29 × 0.01 | yes |
| E-07 | 15 to 60 times the test rate | same | 7.5/0.5, 29/0.5 | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 34 exact. A-03 was not found only because of a line-break hyphen ("radiation-tolerant") and is verbatim on reading. Short quotations in the synthesis (the B-09 phrase, "above 5-sigma", the wording slips) were compared by eye and agree.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 (Major) | The requirement and the 10 log10 N law are in ref. [12], which the paper cites; applying them puts both modes under -95 dBc/Hz at 1008 tones, and [12] already made the same extrapolation from 100 tones | partly: the extrapolation was there, the earlier 100-tone extrapolation was not | answered with evidence; verdict and severity kept | — |

Severity re-rated on the rubric's tests: Major. B-09 is a headline claim that holds in a narrower form (measured at 410 tones; met at 1008 only if the scaling holds). No passage of the paper gives a requirement, tone count or scaling; Sec. 1 cites [12] for architecture and preliminary measurements only. The PRIMAger margin (0.4 dB) is smaller than the 1.3 dB by which the new data differ from [12]'s own scaling line. A reader who treats the omission as a missing clarification could rate it Minor, so confidence stays Medium. Whether PRIMAger chains will carry fewer than 1008 tones in operation is not established here; fewer would widen that margin.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 was judged on a per-detector reading; the paper says "the detectors", and over an array the statement holds | Supported; per-detector figure kept as a note | group_E, synthesis, claims.json | E-04 | Partially Supported (Minor) to Supported |
| 2 | E-10 was Partially Supported although "above 5-sigma" is true as written; the stated narrower form was not narrower | Supported; inferred level kept as a note | group_E, synthesis, claims.json | E-10 | Partially Supported (Minor) to Supported |
| 3 | B-09 omitted that ref. [12] extrapolates its own 100-tone loopback to -95 dBc/Hz at 1008 tones | added, with what it implies both ways | group_B, synthesis | B-09 | no |
| 4 | Raw-spectrum difference at 1 Hz misread as 1.2 dB | 0.8 dB at 1 Hz, 1.5 dB near 1.15 Hz | group_B | B-04 | no |
| 5 | "within about 1.4 dB" | 1.3 dB above the line | methods | B-07, B-09 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of C-001 to C-008 were not opened; the arXiv versions were read.
