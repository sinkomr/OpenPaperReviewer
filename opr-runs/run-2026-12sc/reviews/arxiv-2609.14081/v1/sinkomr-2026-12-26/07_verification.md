# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error or could not be opened. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each quotation was matched against the downloaded arXiv text; published versions were not opened.

Record lookup: C-001, C-002, C-004, C-006 and C-007 match. C-003 and C-005 were flagged for year only (arXiv year against journal year). C-003: the journal DOI record (Phys. Rev. Applied 11, 014031, 2019) was confirmed and is now the identifier. C-005: the reference is now written as the 2025 preprint, with the paper's 2026 journal citation in the note; that journal record was not checked.

The correction to the paper's ref. [5] named in Phase 3 (doi:10.1038/s41586-026-10559-8) was confirmed by DOI record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: measured span above 1 ms | 0.92 ± 0.04 GHz | 0.93 GHz | Fig. 3 at 300 and 600 dpi: orange points cross 1 ms at about 4.70, last point about 5.63–5.64 | yes |
| B-04: simulated 1 ms crossing | 5.85 GHz | 5.85–5.86 GHz | dashed curve against the 1 ms line | yes |
| C-09, I-2: formula slope, reset | 0.045 µs⁻¹ | 0.045 µs⁻¹ | κ = 2π·14.4 MHz = 90.5 µs⁻¹; (0.32/14.4)² = 4.9×10⁻⁴ | yes |
| C-09: measured over formula | 23× (91×) | 22.8× (91×) | 1.02/0.0447; 1.02/0.0112 | yes |
| C-09: minimum readout linewidth | 11 MHz | 11.2 MHz | 70.4 µs⁻¹ / 2π | yes |
| C-02: exp(−t/17.6 ns) at 24, 38, 66 ns | 0.26, 0.11, 0.023 | 0.256, 0.115, 0.023 | direct | yes |
| C-02: Fig. 10 maxima and fits | 0.58, 0.38, 0.12; 30 and 25 ns | 0.578, 0.377, 0.122; 29.9 and 25.3 ns | vector paths reread; log-linear fit | yes |
| C-02: κ from fits | 11–13 MHz | 10.6–12.6 MHz | 2/(2πτ) | yes |
| C-06 | 99.6 ± 0.1 % | 99.60 %, 0.11 % | 0.37/92.67; binomial with inferred 3000 shots | yes |
| D-01 | 95.6 % | 95.6 % | (98.60+92.67)/2 | yes |
| B-06 | 124 MHz; 115 MHz for 0.90 m | 124.3; 114.9 | (5.525−4.655)/7; c/(2·0.9·√2.1) | yes |
| B-07 | Γ0 ≈ 0.006 µs⁻¹ | 0.0062 | two-point solution of 1/T1 = Γ0 + kΩ² | yes |
| C-11 | 0.02 and 0.11 rad | 0.022, 0.107 | 0.32/14.4; r²/(1+r²) = 1.02/90.5 | yes |

The two images in `figures/` were opened. Both were cut so that an axis or axis label was missing (Fig. 10 had no time axis). Both were cropped again from the paper's pages.

## 3. Quotations

All 29 claim texts were compared mechanically. 26 matched in the column-mode text; A-06, C-09 and D-04 matched in a second extraction (`pdftotext -raw`). None is non-verbatim. Other quotations from the paper in the Major findings were checked against the text by hand.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The extraction follows the simulation over five decades, so extrapolating above 5.63 GHz is safe | yes, B-04 Alternatives: a prediction, not a demonstration | none (Major) | — |
| C-09 | The excess is on the reset side, so the measured 70 is conservative against theory | partly | answered with evidence: it holds only if both photon calibrations are right, and none is given (Major) | — |
| C-01 | The clause states a design purpose; a qubit reaching the filter only through a detuned resonator is weakly coupled to its neighbour | yes, C-01: no size is calculated or measured | none (Major) | — |
| A-07 | App. B shows the reset frequency moved with the readout frequency restored | yes, A-07: linewidths are coupled, one design built | none (Major) | — |
| D-02 | All three functions work on one device | yes, D-02: scaling not tested | none (Major) | — |
| C-02 | κrst is in Table I, flux pulse distortion is noted, and reset is measured directly at 100 ns | partly | severity lowered to Minor; verdict stays Contradicted | Sec. IV and Fig. 4(d): the 100 ns single-shot result does not use the envelope time; gq,rst > κrst/4 holds with either value. Only the caption's time constant and the κ read from it need correcting. |
| C-11 | Sec. IV says operations "may allow" to begin before depletion; the dephasing per photon is small | partly | severity lowered to Minor; verdict stays Partially Supported | Sec. IV, last sentence, and Fig. 4(e) (C-10): with that conditional wording every other conclusion stands. Not a headline claim. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Major | Minor; authors' reply added; moved from Major findings to Sec. 4, later findings renumbered | group_C, synthesis, claims.json | C-02 | severity only |
| 2 | C-11 rated Major | Minor; reply added; moved to Sec. 4 | group_C, synthesis, claims.json | C-11 | severity only |
| 3 | C-09 did not address the "conservative" reading | Added | group_C, synthesis | C-09 | no |
| 4 | C-003 quotation did not state the dependence; C-004 quotation concerned control lines, not the shared dissipator | Better quotations from the same preprints | citations.json, ref_30 | A-07, C-09, D-04 | no |
| 5 | C-003 and C-005 year mismatch in record lookup | DOI added (C-003); reference restated as preprint (C-005) | citations.json, synthesis | — | no |
| 6 | Figure crops missing axes | Re-cropped | figures/ | B-04, C-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv preprints; the statements about what [30] and [40] contain are limited to the preprints.
