# Verification log

Done in a fresh context: yes
Web access: yes

Record lookups were run again in this phase (verify_citations.py: 12 of 12 match). Sources were checked in the copies the review opened; no source was fetched again and no publisher version was opened.

## 1. Sources

No source is in error or could not be opened at the level recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-012 (12 sources). Passages re-read in this phase: C-001 (text and Fig. 5), C-002 (Eqs. 2, 3 and the α expression), C-004 (room-temperature band), C-005 (170 µV/K at 47 K). The recorded quotations of C-001 to C-009 were matched against the source texts; those of C-004, C-007 and C-008 are split by column or line breaks. C-003 and C-006 to C-009 were not re-read beyond the quotation. C-010 to C-012 remain abstract-only, as recorded, and no Critical or Major finding rests on them.

C-001 is valid but was described incompletely: the report also states that AFM and FM magnons contribute to the Nernst signal (see correction 3).

## 2. Numbers

Values were re-extracted from the vector data with separate tick-mark calibration.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, E-04: quotient of Figs. 3(c), 1(e) | 1.4–10.5 µV/K | 1.4–10.5 | e.g. 5.90×10⁻⁴ / 81.5 S/m = 7.2 µV/K at 160 K | yes |
| E-04: Fig. 3(d) | 11–24 µV/K | 11.2–23.7 | plotted points | yes |
| E-04: cause of the difference | not identified | 3(d) = \|Sxx\| + σxx S/σA | 2–160 K: 10.7, 13.8, 13.9, 13.8, 17.0, 20.3, 21.8, 23.0, 23.9; subtraction gives Fig. 3(c) | no: correction 1 |
| B-08: parameters of the drawn line | σ≈0.71, a≈2.2×10⁻⁴ | σ=0.61, a=3.0×10⁻⁴ | line at 807, 1108, 1403, 1544: 0.64, 1.08, 1.62, 1.91 | no: correction 2 |
| B-08: quoted parameters at 2 K | 0.54 µΩ cm | 0.543 | 1e-4×807 + 0.71×0.807²  | yes |
| B-09: shares | 77% quoted; 66% refit; skew 40% | same | 0.61/0.92; 3.0e-4×807/0.603 = 40% | yes |
| B-10: 270 K | 2.73 vs 0.54 µΩ cm | 2.73 vs 0.535 | 2.50 + 0.23 | yes |
| B-06 | 0.92 → 0.15 Ω⁻¹cm⁻¹ | 0.922 → 0.147 | Fig. 1(e) | yes |
| D-03: rms of Sxy fit | 0.47–0.50 nV/K for γ 1.6–2.0 | 0.48–0.50 | refit, 60–160 K | yes |
| D-04: αxy fit | γ range about 0.9–2.2 | best 1.6; 1.71: 0.38; printed form at 1.71: 0.94 (10⁻⁴ A/mK) | refit, 60–220 K, Sxx from Eq. (5) | yes |
| D-01 | exponents γ−2, γ−1 | same | derivation from σA = λρ^(γ−2) and Mott | yes |
| C-02 | minimum 1.81 nV/K at 60 K | 1.81 | Fig. 3(b) | yes |
| E-08 | 22 µV/K in Fig. 3(e) | 22.4 | 2.8×10⁻⁴ / 12.5 S/m | yes |
| E-07 | 170 µV/K ≈ 2 kB/e | 1.97 | 170/86.17 | yes |
| E-06 | Δ ≈ 0.76 eV | 0.766 | (π²/3)(kB·270 K)/0.1 | yes |
| C-03 | 1.7–4 times below | 1.7–3.8 | 0.018/0.0106; 0.04/0.0106 | yes |
| B-09 | e²/ha ≈ 970 Ω⁻¹cm⁻¹ | 970 | 3.874×10⁻⁵ S / 3.994 Å | yes |

## 3. Quotations

build_claims.py matched 15 of 40 claim texts exactly and 7 as words only; 18 were not found. The 25 were compared with the page images and plain-text extraction. The differences are Greek letters, sub- and superscripts and line breaks in the extraction; no claim text needed changing.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json after claims.json was rebuilt. The synthesis table was updated for the seven claims changed below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | p.1 says surface states are only "expected"; transport does not need a nodal line | yes | none: title and conclusion state it as fact | — |
| B-04 | p.2 names "side contributions" | yes | none: later sentences and conclusions drop it | — |
| B-06 | The paper analyses 2–180 K only, where the AHC is roughly constant | partly | severity lowered, Major → Minor | Sec. II.A, p.2, restriction to 2–180 K; the scaling conclusion rests on that window (0.92 → 0.75 Ω⁻¹cm⁻¹) |
| B-07 | A qualitative symmetry argument | yes | none | — |
| B-08 | The quoted value is a typographical slip | partly | none; block corrected | — |
| B-09 | "∼0.71" is close to 0.61 and intrinsic still dominates | yes | none: headline number must be narrowed | — |
| B-10 | The fit is stated to cover 2–180 K | yes in substance | severity lowered, Major → Minor | Sec. II.A, p.2; within 2–180 K the ρ² term dominates with either parameter set, so E-01 is unaffected |
| C-02 | "Peaks" means extrema, as in \|αxy\| | yes | severity lowered, Major → Minor | Fig. 3(c), extremum at 60–80 K; the anomaly the conclusion mentions exists, and its attribution is judged under C-07 and F-02 |
| C-06 | Extrapolation is the usual method; Fig. 3(a,b) agree | yes | none | — |
| C-07, C-08, F-02 | Hedged attribution, following [19] | yes | none | — |
| D-02 | The claim is about applying Mott's relation | yes | none | — |
| D-03 | The fit follows the points | yes | none: γ is still unconstrained | — |
| D-04 | 1.71 is a good fit and near the AHE exponent | yes | none; note added that it rests on Fig. 3(c) | — |
| E-01 | γ = 1.75 and a nearly constant AHC | yes | none | — |
| E-02 | Mott ties an intrinsic-like AHE to an intrinsic-like ANE | now | answered in the block; stays Critical | — |
| E-03 | Fig. 3(d) gives 0.28 kB/e | no | answered: both readings given; confidence High → Medium | — |
| E-04 | Fig. 3(d) is right and Fig. 3(c) has the sign error | no | verdict lowered, Contradicted → Unsupported | Fig. 3(d) with Eq. (5), p.4: adding the terms reproduces the panel, and the paper states no sign convention that rules this out |
| E-05 | Fig. 3(d) does rise with temperature | no | verdict lowered, Contradicted → Unsupported; severity Major → Minor | Fig. 3(d), p.5; the trend is used only as a comparison and no conclusion rests on it |
| E-06 | 0.27 kB/e at 270 K lies in the band of [33] | no | answered: compatible with, not evidence for, Berry origin; stays Critical | — |
| E-08 | Fig. 3(e) puts the compound inside the band | no | verdict lowered, Contradicted → Unsupported; confidence High → Medium | Fig. 3(e), p.5; the band placement holds if that panel is right, but does not confirm an intrinsic origin |
| F-01 | [19] already says magnons contribute to the Nernst signal | no | answered in block and synthesis; stays Critical | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review treated Fig. 3(c) as right and Fig. 3(d) as underivable, and drew a maximum ratio of 0.12 kB/e, a non-monotonic trend and a 270 K value below kB/5e from that | The panels differ by the relative sign in Eq. (5); neither is established. Both readings now given | group_D, group_E, 05, 06, ref_29, citations | E-02, E-03, E-04, E-05, E-06, E-08, D-02, D-04 | yes: E-04, E-05, E-08 |
| 2 | The drawn line in Fig. 1(f) was said to correspond to σ≈0.71, a≈2.2×10⁻⁴ | It corresponds to σ=0.61, a=3.0×10⁻⁴ | 00, group_B, group_E, 05, 06 | B-08, B-09, E-01 | no |
| 3 | [19] described without its statement that magnons contribute to the Nernst signal | Added, with the point that its fits cover resistivity and Seebeck data only; phonon-drag dismissal marked as for the Seebeck signal | group_F, ref_19, 06 | F-01 | no |
| 4 | Severity above the rubric's test | B-06, B-10, C-02, E-05 set to Minor | group_B, group_C, group_E, 06 | as listed | severity only |
| 5 | "About a thousand times" for the Nernst scale | "Hundreds to thousands of times at 1–8 T" | 05, 06 | C-06 | no |

claims.json was rebuilt from the registry and blocks. Issue numbers in the synthesis were renumbered after the C-02 issue moved to the minor points.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as preprints, accepted manuscripts or abstracts, as recorded in citations.json.
