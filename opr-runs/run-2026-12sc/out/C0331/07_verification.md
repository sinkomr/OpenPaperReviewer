# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run (arXiv preprints and the OpenAlex record for C-001). Records were looked up with verify_citations.py: 11 match, 2 have no identifier (C-010, C-013).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Price, arXiv:1607.03579v2 | full_text | error | unsupported | Attributions "isolation is quoted as worst case over tone position" (P-8, D-01, Topic 2) and "responses a reader can rebuild" (Topic 1) removed and labelled judgement; kept for aliasing (B-02) |
| C-010 | AMD DS926 | none | could not open (not retried: no Major finding rests on it) | - | stays unverified |
| C-011 | SPIE 13102 (2024) | metadata | could not open | - | stays unverified |
| C-012 | SPIE 14156 (2026) | metadata | could not open | - | stays unverified |
| C-013 | Smith thesis (2024) | none | could not open | - | stays unverified |

Valid: C-001 (abstract), C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). C-002 gained a use (B-02), read in the same preprint.

## 2. Numbers

The coefficient table was rebuilt again from the stated prototype (Blackman-windowed sinc, L = 65 536, cut-off 1 MHz, peak 32 767, truncated towards zero).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Table rebuild | path sum 42 221 | 42 221 | maximum over paths of the sum of absolute values | yes |
| D-01 worst channel | -82.4 dB | -82.39 dB | 1001 tone offsets in +/-0.5 MHz, channels with distance >= 1.875 MHz, abs(n) <= 60; at -51 kHz, n = -3 | yes |
| D-01 share above -94 dB | 29% | 29.4% | same sweep | yes |
| D-01 measured tone | -94.8 dB at n = -2 | -94.79 | offset -125 kHz | yes |
| D-01 centred tone (added) | - | -99.7 dB at n = +/-2 | offset 0; paper measures -99.6 to -119.4 | - |
| D-01 median worst channel | -96 dB | -96.2 | same sweep; the measured position (-94.8) is therefore not a favourable one | value yes; the text "falls where sidelobes are low" was wrong |
| A-02 rates | 1.311e11; 6.4e10 vs 3.2e10 per GHz | same | 32x256e6x16; 16x512e6x8x2; divide by 2.048 and 4.096 | yes |
| A-02 DSP per GHz | 250 vs 96, 2.6x | 250 vs 94-96, 2.6-2.7x | 512/2.048; 0.09x4272 = 384, /4.0 or /4.096 | yes |
| D-05 converter sigma | 0.455 | 0.456 | 14 604 / sqrt(2 x 10^8.71) | corrected |
| D-05 excess over data sheet | 33% | 32% | 1 - (0.456/0.554)^2 | corrected |
| D-05 arithmetic | 0.37 counts, 45% | 0.374, 46% | sqrt(0.59^2 - 0.456^2); divided by 0.554^2 | corrected (46%) |
| D-05 converter residual; truncation floor | -152 dBFS/Hz; 27% | -151.96; 27% | (0.554^2 - 0.374^2) vs 0.456^2; (1/12)/0.554^2 | yes |
| B-02 noise folding (added) | - | about 1.9x in-band density | noise bandwidth 1.94 MHz folded into 1 MHz | - |
| A-03 (sample) | 0.8765 MHz | 0.876 | -0.1 dB crossing | yes |
| A-06 (sample) | 65 534 | 65 534 | largest per-path single-tone gain 32 767 x 2^11 / 2^10 | yes |
| B-04 (sample) | 0.017 dB | 0.0171 | model peak to peak within 0.85 MHz | yes |
| D-02 (sample) | -39.37 dB | -39.37 | table at 1.125 MHz | yes |
| E-03 (sample) | 0.078 deg | 0.0782 | Eq. (7) | yes |

## 3. Quotations

All claim texts were matched against the paper's text by build_claims.py (result under section 7). The quotations from Secs. 4.3 and 4.4 used in A-08 were read in the layout text and are verbatim.

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks; the synthesis table was updated to match and the validator run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (was Major) | The claim is an equality of rate; the body says the input is real and half as wide and gives the DSP cost | only in part | verdict raised to Supported, severity removed; kept as a note | Sec. 4.1 (the sentence after the 1.31e11 comparison), Table 3 rows Input and Real products per second, Secs. 5 and 8. The claim as written is exact and the paper states the limit of the comparison, so nothing needs narrowing; the abstract and Sec. 9 omitting it is a clarification |
| A-08 (was Major) | The system exports every second frame by design, so no delivered sample depends on the other state; the alternation is simulated at RTL, including the complete design without the trigger; restarts are measured | no | verdict raised to Supported, severity removed; kept as a note | Sec. 4.4 (every second frame exported), Sec. 6.4 (RTL simulation of reorder modules and complete design), Sec. 7.1 (result without and with trigger), Sec. 7.2. The review's statement that the symmetric crossovers test the alternation was also wrong: amplitudes do not show a frame-wise sign error |
| B-02 (Major) | The sentence concerns the one tone read in the channel, and it is true of that tone | yes, after adding it | kept Major, confidence High to Medium, answered with evidence | none: the paper mentions neither neighbouring tones nor noise folding; C-002 and C-004 filter first |
| D-01 (Major) | "Measured" limits the claim; Sec. 3 and Table 3 give -82 dB beside it; a centred tone was also measured | no (centred tone had been missed) | kept Major; text corrected | none: Sec. 7.4 adds only n = 2 to 5 at one further position, and the paper does not say leakage can exceed -94 dBc at other positions |
| D-05 (was Major) | The sentence says "to within 1.7 dB", which states the margin; the converter is still the largest term | no | severity lowered to Minor | Sec. 8 (same sentence) and Sec. 7.5: the channelizer's share is inside the stated 1.7 dB and every conclusion stands once the split is given |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated as needing narrowing although the body states the difference | Supported with note | group_A, synthesis, ref_12, methods | A-02 | yes |
| 2 | A-08 rated as not shown; sweep symmetry called a sound test of alternation | Supported with note; simulation evidence restated | group_A, synthesis, methods | A-08 | yes |
| 3 | B-03 lowered for a difference the sentence does not claim | Supported with note | group_B, synthesis, ref_8 | B-03 | yes |
| 4 | D-01 said one tone frequency only and that the measured position falls where sidelobes are low | Centred-tone result added; second statement removed | group_D, synthesis, methods | D-01 | no |
| 5 | D-05 rated Major; small rounding errors | Minor; 0.456 counts, 32%, 46% | group_D, synthesis, methods | D-05 | severity only |
| 6 | Price cited for statements it does not make | Attributions removed, entry marked corrected | group_D, methods, checklist, citations.json | D-01 | no |
| 7 | B-02 lacked the authors' reply and the third-generation precedent | Added; confidence Medium | group_B, synthesis, citations.json, ref_17 | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the data-sheet -151 dBFS/Hz, taken from the paper; D-04 and the D-05 note), C-011 and C-012 (F-06; prior presentation of topology), C-013 (the 4-tap complete readout). No Critical or Major finding rests on an unverified source.

Claim-text match and validator results: see the end of this file.

## Mechanical checks

- build_claims.py: 30 of 30 claim texts found exactly in the paper text; 30 claims written (24 Supported, 3 Partially Supported, 3 Cannot Evaluate; 2 Major, 4 Minor).
- validate_review.py: 0 problems, 0 warnings.
