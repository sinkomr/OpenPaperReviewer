# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; no source needed reopening online)

## 1. Sources

No source had the result error. C-009 (Kordyuk 1998): could not open; it was already marked unverified in Phase 4, with the open-copy search logged, and no verdict rests on it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kordyuk, J. Appl. Phys. 83, 610 (1998) | metadata | could not open | none | stays unverified |

Valid: C-001 to C-008 (8 sources). All nine records match (verify_citations.py, Crossref and arXiv). The eight quotations were matched mechanically against the Phase 4 copies in this run. No Major finding or Contradicted verdict rests on an outside source. The publisher correction on C-006 was not opened; no claim depends on a corrected value.

## 2. Numbers

Figure values were re-read in this phase from the PDF's vector path data, with tick positions read from the same data.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, Fig. S5b slope | −0.75 µm⁻² | −0.756 µm⁻² | dashed fit: 0.9205 pt/pt; ticks 383.5 pt per µm², 23.36 pt per 0.05 | yes |
| A-06, λx/(2π)² from S5b | −2.7×10²⁰ | −2.72×10²⁰ Hz²/m² | −7.55×10¹¹ m⁻² × 4 × (16440)² / 3 | yes |
| A-06, from Fig. 1d | −3.4×10²⁰ | −3.38×10²⁰ | 8 × 16440 × (−1000) / (3 × (0.36×10⁻⁶)²) | yes |
| A-06, shift implied by quoted value | −44 kHz | −44.3 kHz | 3 × (−1.5×10²²) × 1.296×10⁻¹³ / (8 × 16440) | yes |
| A-06, ratio | about 50 | 55 | 1.5×10²² / 2.72×10²⁰ | corrected to about 55 |
| A-08, g2 | −8×10¹⁹ | −8.1×10¹⁹ | 0.225 × 1.5 × (14.53/16.44) × λx = 0.298 λx | yes |
| C-04, simulation parameters | 4.86; 14.09/16.03 kHz; 255 Hz | same | 0.304 × 16; diagonalize (0.883, 1, k = 0.03) × 16 | yes |
| C-04, resonance | 145 Hz shift | 145 Hz | (2 × 5.16 − 5 × 2.006)/2 | yes |
| B-08, grid of Fig. 2b | 0.996 kHz, 0.75 kHz above | 0.995 kHz, offset 0.80 kHz | linear fit to 22 strong lines, 9.76–48.60 kHz; largest residual 0.06 | corrected |
| B-08, "shifting by 0.75 kHz restores" | restores | does not | best single shift to n × 1.002 is 0.60 kHz, residual up to 0.15 kHz | no, removed |
| D-02, fit to red trace | 14.45, 16.28, 30.73, 1.84; R² 0.999 | same | independent least-squares fit, 997 points | yes |
| D-02, red spectrum frequencies in trace | R² 0.38 | R² 0.45 (14.157, 16.066, 31.095, 1.909 kHz) | same fit with fixed frequencies | corrected to 0.45 |
| D-01, yellow spectrum | 14.8, 16.7, 31.5 kHz | 14.81, 16.71, 31.53 | peak vertices; 0.880 pt per kHz | yes |

Others checked: A-02 Q = 2π × 16440 × 2.85 = 2.94×10⁵; B-03 30.08/15 = 2.005 and 30.49/16 = 1.906 kHz; D-03 1/499 µs = 2.004 kHz. All agree.

## 3. Quotations

All 36 claim texts were matched with build_claims.py --paper against a plain pdftotext extraction: 30 exact, 1 as words only (D-01), 5 not found (A-07, B-08, C-01, C-02, D-02). The five, which fail on column or page breaks, hyphenation and symbols, and D-01's numbers were checked by hand on the rendered pages and text; all are verbatim and correctly located. The quoted phrase "plausible common mechanism" (p. 5) and the Fig. 4 caption phrase used in D-02 were checked by eye on the rendered page.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis appendix was edited for B-08 and D-02 and matches. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The quoted number uses another convention, or amplitude refers to another coordinate. | yes (4π²); a mixing-angle projection changes λ by about 15 % only | none; stays Contradicted, Major | — |
| A-07 | The error may be specific to x; y may be right. | yes | none; stays Unsupported, Major: the value has no data | — |
| A-08 | g2 comes from a measured slope that is correct. | yes: the slope is, the conversion uses λx | none; stays Contradicted, Major | — |
| B-08 | A plotting or axis slip in one panel; the structure is shown elsewhere. | partly | severity lowered Major → Minor; offset-only explanation removed | Fig. 3a, rows near ωd = 30.03–30.09 kHz, and Fig. 4b (blue) show lines at integer kHz; a corrected panel leaves every conclusion standing |
| D-02 | The red row was taken higher in the same sweep, where the spacing is smaller; the trace is a sum-locked state. | no: the review called 553 µs impossible | verdict Contradicted → Partially Supported; severity Major → Minor; confidence High → Medium | p. 3, sweep starts "well above ω+ + ω−"; Fig. 4 caption; the trace's fitted frequencies satisfy the sum lock at 30.73 kHz, so the stated beat stands |
| C-04 | Fig. 3a marks Ωγ; the text says "plausible"; simulation reproduces the regimes. | partly (not the Fig. 3a mark) | answered with evidence; stays Partially Supported, Major | — (the abstract and conclusion drop the hedge) |

Severity changes: B-08 and D-02, Major → Minor, for the reasons and passages above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02: "553 µs is impossible within the sweep" rested on the plotted window only | Re-judged; remaining issue is the undisclosed drive and the trace–spectrum mismatch | group_D, 05, 06, claims.json | D-02 | yes |
| 2 | B-08: a 0.75 kHz shift was said to restore the grid | Offset plus about 0.7 % scale, or another record; grid fit updated | 00, group_B, 06 | B-08 | no (severity Major → Minor) |
| 3 | C-04 omitted the Ωγ mark in Fig. 3a; its Fig. 2b argument relied on an unreliable, clipped panel | Both restated | group_C, 06 | C-04 | no |
| 4 | B-09 compared Fig. 2a with "the sweep", though only a window is plotted | Wording narrowed to the plotted window | group_B, 05, 06 | B-09 | no |
| 5 | Coefficient discrepancy "about 50 times" | about 55 times | group_A, 05, 06 | A-06, A-07, A-08 | no |

Final sweep: no source was marked as an error.

Checks run at the end: build_claims.py with --paper, then validate_review.py on the folder.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Kordyuk 1998), listed only in the reference notes; no verdict rests on it.

Not verified: the axis mapping of Fig. 2b and Fig. 4b beyond their tick positions (no raw data), and the drive frequencies of Fig. 2a and of the Fig. 4 rows.
