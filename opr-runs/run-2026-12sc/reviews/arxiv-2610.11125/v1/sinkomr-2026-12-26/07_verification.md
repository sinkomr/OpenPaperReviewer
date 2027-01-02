# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not the reasoning behind them)
Web access: yes

## 1. Sources

No citation has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). The record lookup matched all 10. C-001 was read in full in this phase, including Fig. 4(c); for the others the recorded quotation or the passage used was found in the downloaded text. C-010 was checked in its section on false-alarm probability. The publisher page of C-001 returned HTTP 503 again, so the arXiv version (v2) remains the one read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, B-02: rate in [12] | 0.3–1.0 MHz or 0.15 MHz | plotted trace 0.22 MHz | blue curve of [12] Fig. 4(c) rendered at 900 dpi; grid fit of damped cosine plus exponential; decay about 5 µs | added |
| B-02: gain over earlier rate | 1.5–3 | 1.5–2.2; 3 literal | 0.15/0.1, 0.22/0.1, 0.30/0.1 | narrowed |
| B-05: (a) +0.3 MHz | 0.379 against 0.443, error 0.015, 4σ | 0.378 against 0.441, error about 0.02, 3σ | pixel positions on Fig. S1; √(0.323² + 0.3²) | corrected |
| B-05: (a) ±0.2 MHz | 0.324, 0.338 against 0.382 | 0.322, 0.337 against 0.380; 4σ or more, 3σ or more | bar hidden by marker, so at most about 0.015 | yes, significance added |
| B-05: (b) +0.4 MHz | 0.182 ± 0.033 against 0.43, 7σ | 0.181, 0.428, 7.5σ | √(0.151² + 0.4²) | yes |
| B-03: less than one cycle | 14 of 69 | 14; 13–18; 11 with Γrelax = 0 | cycles = (2g/2π in MHz)/(Γv + Γrelax in µs⁻¹); script rerun with smallest, median and largest matched rate | yes; base and range added |
| D-01: Γosc above 1/T2* | 10–16 of 69, median 0.4 | 10–16, 0.42; 26 at 2 µs anchor | script rerun; 1/T2* divided by anchor in µs | yes |
| D-02: anchor for median ratio 1 | 3.5 µs (Γv) | 3.5 µs; 2.4 µs for Γosc | 1.75 × 2 µs; 1 µs / 0.42 | yes |
| C-02 | 15.6 µs, ± 1.6 | 15.62, 1.63 | (2/30 − 1/380)⁻¹; 2T²σ/Trelax² | yes |
| C-01, Fig. S2 values | 1.05, 23.6 µs | 1.053, 23.56 | (2/Trelax − 1/T1Q)⁻¹ | yes |
| C-01: bias bound | about 1.5 | 1.46 | 1/(1 − 0.05/√(0.15² + 0.05²)) | yes |
| C-05 | one in ten | 11% | 12/107 | yes |

The matching of markers between Fig. S3 and Fig. 4(a) is by coupling strength and only 28 of 69 rows are unambiguous in Fig. S3. The counts are approximate.

## 3. Quotations

All 30 claim texts were matched against the paper's text by `build_claims.py`: 29 exact, 1 (B-08) as words only, checked by hand (the difference is the typesetting of Γ with its labels). Other quoted strings in the scrutiny blocks that did not match the paper are quotations from sources or reviewer wording.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before this phase. After the changes, `claims.json` was rebuilt from the blocks. Verdicts: 14 Supported, 13 Partially Supported, 2 Contradicted, 1 Cannot Evaluate. Severities: 8 Major, 8 Minor, 14 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The sentence is about chevron maps; [12] shows time traces only | no | answered with evidence; verdict kept, confidence Medium: the sentence names chevrons as the signal of coherent exchange, and reads as saying that exchange was not otherwise seen | — |
| A-02 | [12]'s g convention is unclear; few dips, no fit | partly | answered with evidence (plotted trace, 0.22 MHz, to 20 µs); confidence raised to High | — |
| B-02 | Same; the comparison is with strongly coupled studies | partly | answered with evidence; confidence raised to High | — |
| B-03 | One fit is excellent; S1 states that one chevron has less than a cycle | partly | answered: the paper's example is now cited; the number of such cases and a null test are still absent | — |
| B-05 | Near-resonance points agree; only the on-resonance slice feeds Fig. 4; S1 says four slices share ωosc | yes, in Topic 3 | none: the flat stretch is stated in S1 but not reconciled with eq. S2 | — |
| D-01 | S3 brackets the anchor and most Tosc exceed T2* at all three | no | answered with evidence; severity kept, since the bracket rests on unshown data | — |
| D-02 | Avoided-crossing protection is established theory | yes, in D-02 | none: the size relative to these qubits' T2* is not measured | — |
| D-03 | S3 states the value and tries three anchors | yes, in Topic 4 | none: no qubit, data or spread is given | — |

No verdict or severity was lowered or raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The rate in [12] was left open between two readings; its plotted trace was not used; A-01 described [12] as showing a fitted T1 trace against field only | Trace frequency added, gain restated as about two, figure added, chevron-map reply stated | group_A, group_B, ref_12, synthesis, citations | A-01, A-02, B-02 | no; confidence of A-02 and B-02 Medium to High |
| 2 | Error bar and significance at +0.3 MHz overstated; ±0.2 MHz points not given significance | Corrected to about 3σ; ±0.2 MHz added | group_B, synthesis | B-05 | no |
| 3 | "About one chevron in five" read as a share of all 118 | Restated as a share of matched chevrons with a resolved Γv, with range; S1's own example cited | group_B, synthesis | B-03 | no |
| 4 | Counts at the other anchors and the reply from S3 were missing | Added | group_D, synthesis | D-01 | no |
| 5 | Nine sources said to be read in full; ref. [25] was also used | Ten | synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions, not published versions.
