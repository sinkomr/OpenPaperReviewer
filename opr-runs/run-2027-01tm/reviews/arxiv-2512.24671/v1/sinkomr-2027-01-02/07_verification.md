# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by script; source texts checked in the copies downloaded for this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Luo et al. 2020 (paper's [39]), mentioned by the synthesis and E-02 but missing from the table | metadata | could not open | — | added as unverified; no finding rests on it |

Valid: C-001 to C-011 (11 sources). All 12 records match the registry lookup. The 11 supporting quotations were found mechanically in the downloaded arXiv texts. Statements attached to C-001 (crossover, line nodes or 2D point nodes), C-002 (Table 1, seen on the page image), C-005 (Eq. 21, reference resonators), C-007, C-006 (no vortex temperature dependence found) and C-009 (two gaps, λ values read from its Fig. 5) were checked against those texts. The correction to C-009's record was not opened.

## 2. Numbers

Recomputed independently from the PDF vector graphics.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, fits on Fig. 2B | linear 37, T² 6.8, free n 2.50 (2.23–2.78), χ² 3.5 | 37.0, 6.5, 2.49 (2.22–2.78), 3.3 | weighted least squares, offset free | yes |
| B-02, activated fits | 7.0–9.3; two gaps 2.1; BCS gap 98 | 6.6–8.8; 1.9; 75–104 | three prefactor powers | BCS value depends on prefactor; range now quoted |
| B-02, all 41 points | two gaps 4.0, T² 251, free power 18 (n 3.4) | 3.9, 228, 17.7 (3.39) | same | T² differs by 10 %; now "230–250", window noted |
| B-02, TLS | Fδ 1.3×10⁻⁴, χ² 6.3, 20–30 kHz from 19 to 200 mK | 1.32×10⁻⁴, 5.9, 31 kHz | digamma form | approximately; corrected |
| B-02, Topic 2 | TLS quadratic for T ≪ hf/2k = 85 mK | quadratic only for T ≪ hf/2πk = 27 mK | asymptote of Re Ψ(1/2 + ihf/2πkT) | **no**; corrected |
| B-05, B-08 | slopes 2.6, 2.2, 1.9, 1.7, 1.5 for f(0) −1 to +1 kHz | same unweighted; weighted 2.47, 2.25, 2.05, 1.87, 1.72 | weighted slope on Fig. 2C gives 2.11, the paper's value; f(0) fit error 0.28 kHz | **sensitivity overstated**; the stated central 1.9 does not reproduce the paper's 2.12; B-05, B-08, I-2 rewritten |
| B-05, Fig. 5 | offset 2.64 fH, slope 1.25 | 2.63, 1.23 | Fig. 5 axis ticks | yes |
| B-06 | 1.15–1.58 | 1.15–1.58 | same | yes |
| A-05 | 40 photons = 0.26 µA | 0.26 µA | √(2·40hf/L0) | arithmetic yes; Fig. 7 calibration gives 0.05 µA for KI23 |
| Topic 5, C-03 | threshold 0.081; λ 50–230 nm; table | same | δλ²/λ² ≥ πT/3.52Tc | yes; µSR range 350–480 nm, not 470 |
| C-03, heating model | n 1.12, 1.48, 1.55, 1.75, 1.80, 1.86, 1.92, 1.92; within 20 %; 19 mK | 1.11, 1.48, 1.56, 1.81, 1.85, 1.83, 1.92, 1.91; ratio 0.78–1.29; 18.7 mK | T_eff⁵ = T⁵ + cI², c = 3.3×10⁷ mK⁵/µA²; T⁴, T⁶ worse | exponents yes; **"within 20 %" no** (30 %) |
| C-03, observed Fig. 3G exponents | 1.12, 1.39, 1.52, 1.95, 1.81, 1.83, 2.00, 2.10 by temperature | 1.12, 1.39, 1.52, 1.81, 1.83, 1.95, 2.00, 2.10 | colour scale and inset | **misordered**; corrected |
| C-04 | refit 1.32, 1.48, 1.41, 1.13, 1.00 | 1.37, 1.48, 1.43, 1.13, 1.00 | log-log slope | **no** for two; corrected |
| C-10 | Fig. 7B has 5, 10, 15 points | 6, 11, 18 | marker count | **no**; corrected |
| C-11 | I²/P spread 5×10⁶; Q_l²/Q_c 2×10⁻⁴ to 10³ | same | Eq. 13 at matched δf/f | yes |
| C-11 | δf/f ∝ P^0.43–0.67 | P^0.46–0.58 | Fig. 7A fits | **no**; corrected |
| A-03 | Eq. 1 half of µ0λ²l/(wt); axis ratio 74 nm²/fH | same | London relation; 2wt/µ0l = 74.5 | yes |
| A-09 | Eq. 10 twice the hanger value | Eq. 10 is right for Q_c as Eq. 7 defines it | dip depth 2Q_l/Q_c fixes the coupling rate | **no**; finding withdrawn |

## 3. Quotations

All 37 claim texts were matched against the paper text: 28 exact, 9 as words only (symbols and superscripts: A-02, A-03, B-03, C-02, C-05, C-08, D-02, D-03, D-04), none missing. Locations corrected: A-01 and E-02 (and the E-02 citations) are on PDF p.1, not p.2. The cosmetic points on "1520 minutes" and the spelling in reference [21] were checked on the page images and are in the PDF itself.

## 4. Consistency

`claims.json` was built from the registry and blocks. Appendix A, group summaries and issue headings were updated to match. No other mismatch found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | \|I\| turning into I² is the predicted crossover, and controls show nothing | yes: heating and Doppler scale | none | — |
| E-01 | two independent lines agree | yes: neither excludes alternatives; "consistent with" would be a different claim from "smoking gun" | none | — |
| A-05 | the text says only "mitigate"; the Fig. 7 calibration puts KI23 at 0.05 µA | partly | verdict Unsupported → Partially Supported; severity stays Major | p.3 wording "to mitigate" and Fig. 7A (p.10): the power is low, but KI18 is still power-dependent near 0.2 fW |
| B-02 | power law is claimed only below 40 mK | yes, window now noted | none | — |
| B-03 | n = 1 against 2 is what was compared | yes | confidence High → Medium (n = 2 is worse than best by only about 3 in χ²) | — |
| B-04 | "exponential" means the BCS form of a conventional gap | no | verdict Contradicted → Partially Supported; severity stays Major; confidence High → Medium | p.3, δλ² ∼ e^(−Δ/kT) for conventional gaps: the statement holds for that gap, not for free gaps |
| B-05 | 2.12 is an error-weighted slope and is stable to small f(0) shifts | no | numbers redone; confidence High → Medium; Major by the headline rule, since a joint fit gives 2.5 | — |
| B-06 | four devices agree | yes | none | — |
| B-08 (was Major) | "modest" means of the order of the fit error | no | verdict Contradicted → Partially Supported; severity Major → Minor | SI B (p.10) and Fig. 2B: a weighted slope stays 1.95–2.16 for the 0.28 kHz fit error, so the near-quadratic conclusion stands; the joint-fit problem is carried by B-05 |
| C-04 | the spread is within error | no | answered with evidence (95 % bars reject m = 1 in four devices) | — |
| C-07 | an order-of-magnitude remark only | yes: it is offered as consistency with theory [20] | none | — |
| C-09 | "further supports" is modest | yes | none | — |
| C-11 | each device has its own line attenuation | partly | answered with evidence (60–80 dB spans a factor 100, not 5×10⁶); Contradicted kept at Medium | — |
| D-01 | s± is already allowed | yes | none | — |
| D-04 | higher-order point nodes could give \|I\| | no | answered: the proposed A2 form is linear in k | — |
| D-05 | pairing is quasi-two-dimensional, so c = 0 | yes | none; rests on the paper's own C2v premise | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Eq. 10 said to be twice too large, against Eq. 7's Q_c | withdrawn; L0 normalisation noted instead | group_A, methods, synthesis | A-09 | Partially Supported → Supported (severity Minor → none) |
| 2 | A-05 rested on a current the paper's calibration disputes | rebuilt on Fig. 7A | group_A, synthesis | A-05 | Unsupported → Partially Supported |
| 3 | Fixed-gap reading ignored in B-04's verdict | narrowed | group_B | B-04 | Contradicted → Partially Supported |
| 4 | f(0) sensitivity from unweighted slopes | weighted values added | group_B, synthesis, methods | B-05, B-08 | B-08 Contradicted → Partially Supported, Major → Minor |
| 5 | TLS quadratic range wrong by π | corrected | group_B, methods, synthesis | B-02 | no |
| 6 | Fig. 3G exponents misordered; heating magnitudes overstated | corrected | group_C, synthesis, methods | C-03 | no |
| 7 | Fig. 7 refit values, point counts and power-law range | corrected | group_C | C-04, C-10, C-11 | no |
| 8 | Page locations | p.2 → p.1 | registry, group_E, ref_38, ref_40 | A-01, E-02 | no |
| 9 | [39] not in the citations table | C-012 added | citations, synthesis | E-02 | no |
| 10 | I-2 said two activated forms beat T²; only the two-gap sum does | rewritten; B-08 moved to minor points | synthesis | B-02 to B-08 | no |

Final sweep: after corrections, no source is marked as an error, and a search of the phase files found no remaining use of the withdrawn A-09 factor.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (paper's [39]); only the remark that it was not opened, in E-02 and the synthesis. E-02's judgement that the cited conflict concerns pairing symmetry would change if [39] reported a λ measurement disagreeing with another; it is Minor.
