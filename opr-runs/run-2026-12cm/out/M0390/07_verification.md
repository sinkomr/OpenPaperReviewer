# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at the level recorded. The six records match (verify_citations.py).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). C-003 is abstract only.

Ref 21 (C-001, OSTI copy, 12 pages) was checked again: its figures are 1–5 and its table is Table 1; it has resolving power and pulse stretching, no transmitted pulse energy or transmission curve, no flux value, and states that it presents no experimental data.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, E-05: refit of Fig. 11(a) | rms G/PV 0.018/0.009, 0.025/0.023, 0.021/0.014, 0.018/0.009; PV E/ΔE 13.0, 11.3, 11.4, 11.3 ×10³ | same | digitizing script rerun; Fig. 11 viewed | yes |
| E-03: monochromatic time resolution | 0.25 ps Cu L, 0.44 ps O K | 0.248, 0.437 ps | √((2.355×85)² + 146²); √((2.355×175)² + 146²); ref 21 Fig. 5 dashed curve viewed | yes |
| D-06: noise bound | ≈10 fs | 10 fs | 0.0032/0.022 × (2√π×11)^½ = 0.91 pixel × 11 fs; script rerun | yes |
| F-02, F-05: Fig. 14(b) | 27% drop, 7% residual | 26.6%, 7% | 1 − 3.04/4.14; 0.3/4.3; figure viewed | yes |
| F-04: widths | 0.14–0.17 eV | 0.144, 0.146, 0.167 eV | script rerun on Figs. 13(b), 14(b) | yes |
| D-02: broadened UV pulse | ≈120, ≈50 fs | 122, 49 fs | 30×(1+(2.773×GDD/900)²)^½, GDD 1278 and 414 fs² (coefficients recalled) | yes |
| E-08: momentum, counts | 0.908 Å⁻¹; ≈260 s | 0.908; 253 s | 2(937.7/1973.3) sin 72.79°; (0.31/0.035)²/0.31 | yes |
| C-04 | 2.8 ms, 92 pulses, 29% | same | 9.8 − 7.0; 33 kHz × 2.8 ms; 2.8/9.8 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text. Corrected to verbatim: B-02 (ellipsis replaced by the full sentence), and the table rows B-03, B-04, D-02 and D-04 (added column notes moved out of the quotation into the location line). Not matched by the plain-text check and checked by hand: A-02, B-06, C-01, C-02, D-07, E-08, F-06, G-02 (line-end hyphens or symbols); B-05, C-03, D-01 (split across pages by a figure or table); B-03, B-04, D-02, D-03, D-04 (table rows, checked against a layout-preserving extraction). A-01's location corrected to p. 1.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the changes below; claims.json was rebuilt from the blocks. Before this phase run.json said citation verification "partial" and the synthesis said "all"; "all" is correct.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | The sentence states a design purpose, not a measured gain | no | verdict lowered to Supported, confidence Medium | Abstract and Sec. I (design for high rate; hours needed at 120 Hz); Figs. 13, 14 (270 s; 10 s per delay). The statement of purpose holds without a flux value; the flux gap stays under B-03 |
| B-03 (Major) | The Table I caption says the figure refers to ref 21's MEG performance | partly | none; answered with evidence | — |
| E-05 (Major) | Fig. 11 measures the combined resolution on an elastic scatterer above 10⁴ at four energies; 33 kHz is stated in Table I | partly | verdict lowered to Supported, confidence Medium; settings kept as a caveat | Sec. V B 1, Fig. 11, Table I footnote a. The missing settings and uncertainty do not change the measured values' standing above 10⁴; the sample widths include phonons |
| G-01 (Major) | The sentence names three items, all documented; shortfalls and plans are printed | no | verdict lowered to Supported, confidence Medium; block on E-05 removed | Table I (Designed and Achieved columns, footnote a), Table IV, Fig. 11, p. 13 list of planned capabilities |
| G-02 (Major) | Procedures for ultraviolet and mid-infrared timing are described; user experiments followed | partly | none; answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 judged on a gain the sentence does not state | Supported; severity removed | group_A, synthesis, claims.json, 05_methods | A-01 | yes |
| 2 | E-05 rated Major for a documentation gap | Supported; caveat moved to minor points | group_E, synthesis, claims.json | E-05 | yes |
| 3 | G-01 rated Major for shortfalls the paper prints | Supported; block removed | group_G, synthesis, claims.json | G-01 | yes |
| 4 | D-06 did not report the paper's next sentence on further signal-to-noise uncertainty | Sentence added; refs 63–67 remark replaced | group_D, synthesis | D-06 | no |
| 5 | Claim texts not verbatim; one location | See section 3 | registry, claims.json | A-01, B-02, B-03, B-04, D-02, D-04 | no |
| 6 | E-02 omitted a smaller shortfall near −0.07 ps | Added | group_E | E-02 | no |
| 7 | run.json citation verification "partial" | "all" | run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Not established: the 0.5 eV resolution of ref 70 (abstract only; E-07 is Cannot Evaluate); published versions of refs 21, 28, 40, 72, 74 were not opened; the fused-silica coefficients (D-02) and La2CuO4 lattice constants (E-08) are recalled values.
