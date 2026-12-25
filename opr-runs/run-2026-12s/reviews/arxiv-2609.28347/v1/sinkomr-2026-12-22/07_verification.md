# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Sources that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Lv et al. 2023 (Ref. 8) | metadata | could not open | none | stays unverified; no finding rests on it |
| C-011 | Eichenberger et al. 2017 (Ref. 29) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001 to C-009 and C-012 (10 sources). Records: the lookup script matched all 12 entries. C-001, C-002, C-003, C-006, C-007, C-008 and C-009 abstracts and the C-004 and C-005 texts were compared with the recorded quotations. C-012 (Ref. 30) had been recorded as unread; its abstract was opened in this phase and is now confirmed.

## 2. Numbers

All recomputed with scripts written in this phase (own digitization of the page images, own resonance solver), not the Phase 3 scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, h.a.-c scan | +5 to +8 GHz | up to about 14 GHz near c; rms 2 GHz beyond 45° from c | 53 dots located individually; Phase 3 used centroids of merged chains | no, corrected |
| C-04, e.a.-c scan | rms 3.5, up to 7.5 GHz | rms 4, up to 6 GHz | against the plotted line, which carries a 4° offset not allowed for before | no, corrected |
| C-03, ab scan | rms 2, +3 at h.a. | rms 2.2, +2 at h.a., max 4 | 47 dots | partly, corrected |
| D-01, D-02, D-04 residuals | 1-4 GHz | up to about 4, 2 and 4 GHz | column centroids against plotted lines | yes, reworded |
| D-03 point-wise Hani | 0.2-0.4 T; e.a. 0.35-0.45 T | 0.23-0.44 T (h.a.; 0.39 at 1.35 T); 0.31-0.47 T (e.a.) | γ²(B∓Ha)(B∓Ha+Hc), Hc = 0.883 T | partly, corrected |
| D-03 joint fit | 0.34 T, c field 0.93 T | 0.344 ± 0.011 T, 0.92 T | least squares, both sweeps | yes |
| D-04 rms | 1.9 to 1.4 GHz | 2.0 to 1.5 GHz | same points | yes |
| C-08 shape and Ku2 fields | 0.207, 0.086 T | 0.207, 0.086 T | μ0 Ms × 0.47; 2 Ku2/Ms | yes |
| C-08 degeneracy | Nzz ≈ 0.81 | Nzz ≈ 0.75 (Nxx 0.15, Nyy 0.09 in paper labels) | ΔN = 2 Ku2/(μ0 Ms²) = 0.195 added to (Nh − Ne), factors kept summing to 0.98 | no, corrected |
| B-04, D-05 linewidth | α 0.113 ± 0.002; offset fit 0.067 ± 0.016 | 0.113 ± 0.002; 0.066 ± 0.015, offset 1.4 GHz | 40 marker positions from the vector figure | yes |
| E-02, E-03, F-03 harmonics | 24/6; 11/5 kA/m | 23.7/5.5; 10.7/4.6 kA/m | Fourier fit of Fig. 4c | yes |
| E-03 peak-to-peak | 20-33 kA/m | 25-33 kA/m | same | no, corrected |
| F-03 canting at 0.9 T | below 0.1 kA/m | 1.3°, 0.09 kA/m | δ = K/(Ms μ0 H) | yes |
| E-04 Ku2 estimate | 7.5 kJ/m³ | 7.5 kJ/m³ | N_h − N_e = H(1/176 − 1/224) | yes |
| E-07 Kshape | −19.6 kJ/m³ | −19.6 kJ/m³ | μ0 Ms²(0.16 − 0.415)/2 | yes |
| D-02 tilt | about 3° | 3° toward e.a. gives 9.4 GHz | solver | yes |
| F-02 shape share | about 70% | 71% | 0.207/0.293 | yes |

## 3. Quotations

All 41 claim texts were matched mechanically: 32 exact, 6 as words only, 3 not found (C-06, D-02, F-03). Those three were checked by hand against the extracted text and are verbatim across line or page breaks. The quotations in the Major blocks (C-08, E-05, F-02 to F-05) are verbatim.

## 4. Consistency

No disagreement was found between blocks, synthesis table and registry before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (was Critical) | The body offers growth-induced anisotropy only as a possibility needing study | partly | verdict Unsupported to Partially Supported; severity Critical to Major | p. 3 ("might be caused by strain ... or a growth induced anisotropy but further investigations are necessary") and p. 5 conclusion. No other conclusion rests on the attribution, and the narrower "candidate" statement stands. This is a judgement: read strictly as an attribution, it would remain Critical |
| C-08 | p. 4 gives the shape field as (0.206 ± 0.012) T, far below the data | no | answered with evidence (uncertainty of unstated origin, no dimensions, p. 2 non-ellipsoidal); confidence High to Medium | — |
| F-02 | The body says shape dominates | yes | none; abstract and conclusion do not carry the qualification | — |
| F-04 | Three crystals, two batches, two techniques | yes, in I-1 | none | — |
| E-05 | In-plane factors come from measured shapes; magnetization is consistent with them | no | answered with evidence: data support the mean factor (0.40), not the difference; the objection from the Fig. 4b drawing was withdrawn (schematic) | — |
| F-03 | The 0.1 T signal is four times the 360° term and recurs in a second batch | partly | text reframed around shape; 360° term now a caveat; severity unchanged | — |
| C-02 (was Major) | p. 2 states the deviation with H parallel to c | partly | severity Major to Minor | p. 2 ("noticeable deviation ... parallel to the c-axis"). The hard axis follows from the positions of the extrema |
| C-04 (was Major) | Form is reproduced; steep slopes near c; Ku agrees with magnetometry | partly | severity Major to Minor | Fig. 2c and p. 5 (161.5 against 150 kJ/m³). "Accurate" needs qualifying; no conclusion changes |
| D-03 (was Major) | Every data point asks for more than the shape field | partly | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 3a, c and p. 4: the inference of an excess over 0.206 T holds; only the value and its precision are overstated (the shape value itself is C-08) |
| D-04 (was Major) | Lines follow all three sweeps; Ku confirmed independently | partly | severity Major to Minor | Fig. 3a-c, p. 5: consistent to a few GHz; withdrawing "excellent" leaves conclusions standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Angle-scan residuals wrong | New values; plotted-curve offset in Fig. 2c noted | group_B, group_C, synthesis, methods, extraction | B-02, C-02, C-03, C-04 | severity C-02, C-04 |
| 2 | Degeneracy factor ignored the sum rule | Nzz ≈ 0.75 with the other factors | group_C, synthesis | C-08 | no |
| 3 | Paper's ± 0.012 T and mention of shape measurements not reported; unstated assignment of 0.15/0.21 missed | Added | group_B, group_C, group_E, synthesis, methods | B-03, C-08, E-05 | no |
| 4 | Fig. 4b drawing used as evidence against Nzz = 0.16 | Removed | group_E, synthesis | E-05, E-07 | no |
| 5 | A-02 judged Contradicted on a tentative "may be correlated" | Supported; Ref. 30 abstract now read | group_A, ref_19, ref_29, ref_30, citations, synthesis | A-02 | yes |
| 6 | C-07 judged Contradicted although a sixfold lattice has threefold symmetry | Partially Supported, Cosmetic | group_C, synthesis | C-07 | yes |
| 7 | F-05, D-03, D-04 rating (defence pass) | As in section 5 | group_D, group_F, synthesis | F-05, D-03, D-04 | F-05, D-03 |
| 8 | Smaller numbers (E-03 range, D-01, D-02, D-05, B-04) | Corrected | group_B, group_D, group_E | same | no |
| 9 | Main problems regrouped | No Critical; I-1 shape, I-2 magnetometry, I-3 origin | synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Ref. 8, cited prior anisotropy, A-03; the verdict rests on the paper's own data) and C-011 (Ref. 29, absence of Yb order, A-02; the verdict rests on Refs. 30 and 20).
