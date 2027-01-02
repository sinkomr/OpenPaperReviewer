# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's files and scripts, not the reasoning behind them; same model as the other phases, claude-sonnet-5-6)
Web access: yes (record lookups run in this phase; sources checked against the copies opened in Phase 4)

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004 (4 sources). Records match (authors, year, title, identifier; `verify_citations.py --strict`). The C-001, C-003 and C-004 quotations were matched mechanically in the arXiv text; C-002's was matched by hand, because its equation symbols and two-column layout defeat the match. Eqs. 3 and 4 of C-001 were compared with the blockade formula used in the review's scripts and agree; the formula returns N − 1 in the strong-blockade limit. Published versions of C-002, C-003 and C-004 were not opened.

The paper's reference list was triaged by record lookup only (Phase 1). It is not a set of sources the review relies on. Checklist item P-23 names no benchmark source and is marked as judgement; no verdict rests on it. For these reasons the verification line was changed from partial to all.

## 2. Numbers

Marker positions were re-extracted with the Phase 3 script and the refits rerun.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, D-01 to D-05, I-1: slopes at limits 1.5, 2.5, 3.5, all | table in 05 | same | free-intercept least squares, y = J_Q/0.5κ0 against T_M² − T0² | yes |
| Methods, C-01: paper values reproduced to about 0.01 | 4.12, 8.08, 4.01, 5.95, 8.01 and others | same | drawn lines in the fit panels. The Fig. 3e panel was calibrated with its frame edge taken as 2.5×10⁻³ (the 2.0×10⁻³ gridline is at x = 498.5), so raw slopes there are 0.9% low: 3.97, 5.90, 7.94 become 4.01, 5.95, 8.01 | yes, after correction; from the T_M panels within 0.15 |
| D-02: slope through origin, (−3,−2) | 5.53 | 5.58 | 5.534 × 1.0087 (Fig. 3e calibration). No other number in the review uses that panel's raw slopes; the window refits use the T_M panels | no, corrected |
| C-01: 12.5 fW with 4κ0 gives about 90 mK | 90 mK | 89 mK | x = J/(2κ0) = 0.0066 K², T0 = 37 mK | yes |
| C-03, I-1: effect of calibration | 2% gain → 2.5–3.5%; 1 mK → 2–3% | g is the voltage gain: 2% in g → about 5%; 2% in noise power → about 2.4%; 1 mK → about 2% (1–4.5% if the window points change) | T_M − T0 scaled by 1/g², refit | no, corrected |
| E-01, I-2: 2\|t\| − 1 fits all 15 with equal or lower rms | p 4.5–6 | holds with a free offset; without it 2\|t\| is slightly lower for three \|t\| = 2 states | scan of p from 2.5 to 12, with and without offset | in part, qualified |
| E-02, Topic 2: deficits at 40 fF | 0.24–0.40 (N = 4–8), 0.61 (N = 16) | same | Eqs. 3, 4, window fit | yes |
| E-02, I-2: C needed for deficit ≤ 0.1 at N = 8 | 160–400 fF | about 210 fF (0.128 at 160 fF, 0.095 at 220 fF) | same | no, corrected |
| E-03, I-3: predicted slope 8.2 → 9.1–9.2 | 8.2 → 9.2 | 8.14–8.17 → 9.13–9.21 | polynomials of order 2–4 in T², and aT² + bT⁵; narrower windows give 8.5–8.6 at 56 mK | yes, with the window caveat added |
| Fig. 2e value read off the figure | about 8.0 at all four | 8.1, 8.0, 8.1, 7.95 | 300 dpi crop | yes |
| E-05: deficits 0.58 ± 0.17, 1.17 ± 0.23 | same | same | 12 − 11.42, 16 − 14.83 | yes |
| A-01: λ | 14.5, 13.0 nm | 14.5, 13.0 nm | A = 4/n_s, λ = (2A/√3)^½ | yes |
| A-02/E-02: C for 9 µm², 7 nm, ε = 3–4 | 34–46 fF | 34–46 fF | ε0εA/d | yes |
| E-04: T_CB per channel | 7.4 mK | 7.40 mK | e²/(2πk_B·40 fF) | yes |
| C-02: gain of (−1,0) | 1.01×10³ | 1.012×10³ | (1.46×10⁻¹²/4k_B·25813 Ω)^½ | yes |

Script checks: axis calibration agrees with the quoted values in every other fit panel; legend-marker exclusion leaves point counts in the T_M panels consistent with the fit panels within two; T0 is the median of points below 0.15 fW (37.1–38.0 mK in Device 1, 45.2–46.6 mK in Device 2).

## 3. Quotations

All 26 claim texts were compared with a plain text extraction: 20 exact, 4 matching as words only (C-02, D-02, D-04, F-01: symbols), 2 not found (B-03, C-01: superscripts and exponents), both checked by hand and verbatim. No location was found wrong. The short paper quotations in the synthesis were checked against the text.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before or after the changes. D-01 to D-05 failed only or partly through C-01 and did not list it as blocking; added.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The fit panels end at 2.5×10⁻³ K², so the window is visible, and the earlier work they follow uses data up to 60–70 mK where the curve is linear | partly | answered with evidence: within that 60–70 mK range (−2,2) still moves from about 3.9 to 4.4; severity kept | — |
| D-01, D-02 | The sentences report what the drawn lines give, which is reproduced | yes (C-01) | none; same root as C-01, marked blocked by it | — |
| D-04 | Rounded to the nearest even integer, most states keep their value at other limits | partly | none: the claim of consistency with 2\|t\| at the stated precision still rests on one analysis choice | — |
| E-01 | Three \|t\| = 4 states give 8, not 7; phonon loss should be common to all states | partly | answered with evidence: one shared phonon term per device also slightly favours 2\|t\| − 1 | — |
| E-02 | Supp. Note 3 says the real capacitance may be larger; calibration could hide a 5% deficit | partly | answered: main text states the explanation as fact; calibration caveat added | — |
| E-03 | The data are flat as measured; a window that changes with T0 would reduce the mismatch | partly | narrower-window result and the weak sensitivity of the test added; severity kept, since the blockade claim lacks these data | — |
| E-05 | The attribution is hedged ("most likely"), measurement uncertainty is allowed for N > 10, and no headline claim rests on it | no | severity lowered, Major → Minor | p. 9 ("most likely due to heat Coulomb blockade effect"; "This may be arising due to the uncertainty in measuring GQ…") and the Supp. Fig. 12 caption ("could be due to"). Conclusions survive because they concern the quantized values and absence of blockade at lower \|t\|, and the shortfall itself is reported (D-05) |
| F-01 | Integer steps in \|t\| are clear in two devices | yes | none | — |
| F-03 | p. 2 cites the monolayer measurement and states the narrower novelty | partly | none: the abstract still states the broad form, and for a headline claim of which a narrower form stands the rubric gives Major | — |
| F-06 | Steps of two channels are resolved, which makes a useful probe | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Effect of a gain error understated for a voltage gain | restated | group_C, 05, 06 | C-03, C-01 | no |
| 2 | (−3,−2) through-origin slope 5.53 carried the Fig. 3e calibration offset | 5.58 | group_D | D-02 | no |
| 3 | 2\|t\| − 1 fit statement omitted the free offset and the scan end | qualified; shared-phonon fit added | group_E, 06 | E-01 | no |
| 4 | Capacitance needed to hide blockade, 160–400 fF | about 200 fF or more; calibration caveat added | group_E, 06 | E-02, E-05 | no |
| 5 | Subtracting two channel numbers proposed to isolate phonon loss; it cancels a full one-channel blockade too | replaced | group_E, 05, 06 | E-01 | no |
| 6 | Bath-temperature finding did not say how it depends on the window or how weak the test is | added | group_E, 06 | E-03 | no |
| 7 | E-05 rated Major | Minor | group_E, 06 | E-05 | severity only |
| 8 | "Equal slopes under any common analysis" overstated | "within a few per cent under common analyses" | group_F | F-02 | no |
| 9 | "Slopes change by 10% or more" not true of every state | "most slopes" | 06 | — | no |
| 10 | Missing blocked-by | C-01 added | group_D | D-01 to D-05 | no |
| 11 | Citation verification marked partial with every relied-on source opened | all | 06, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-003 and C-004 were read as arXiv versions.
