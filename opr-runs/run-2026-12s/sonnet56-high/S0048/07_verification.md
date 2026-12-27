# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pei et al., arXiv:1602.08174 | full_text | error | unsupported | The review said it shows no anomaly near 120 K; its resistivity covers 175-300 K only. Statement replaced in D-02 and the ref. 52 record; D-02 verdict and severity stand on the single-trace evidence. |
| C-018 | Li et al., ACS Omega 10, 31179 | full_text | error | unsupported | The review said Table S1 is consistent with its mode set; it tabulates 16 peaks. A-07 redone. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-020 (16 sources). Added: C-017 (record for ref. 7, which the synthesis relied on without an entry). C-001, C-003, C-005, C-008, C-014, C-015, C-016, C-017 and C-020 were read as abstracts only. C-002, C-004, C-006, C-007, C-009 to C-013 and C-018 were checked in full-text copies downloaded earlier in this run. Records: `verify_citations.py` matched all 19 after years were added to four arXiv references.

## 2. Numbers

Values were read again from the figures (and Figs. 7, 8 refitted independently).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06 widths, 10-40 K, ~90 and ~104 cm⁻¹ (on / off) | 1.97 / 2.01; 1.10 / 1.17 | 1.97 / 2.01; 1.10 / 1.17 | means of points read from Fig. 8 | yes |
| F-06, 50-110 K agreement | within 0.3 cm⁻¹ | 0.33 at 90 K | 2.75 - 2.42 | no, changed to 0.35 |
| F-04 table, 130 K+ extrapolation residuals | as tabulated | same within 0.02 cm⁻¹ | least squares, a + b·n₂(T), mode's own wavenumber | yes |
| New: whole-range frequency fits | - | rms 0.04-0.10 isolated, 0.04-0.08 on CrPS4 | same form, all points | added |
| New: width fits, mean excess at 40 K and below | - | whole range: 0.02-0.09 both regions; 130 K+: ~104 gives +0.26 / +0.26, ~90 gives +0.44 (on) / +0.14 (off) | Γ = c + d·n₂(T) | added |
| F-04, on-minus-off change below 30-40 K | about 0.1 cm⁻¹ | 0.09-0.16; ~27 changes 0.18 between 130 and 150 K | differences of Fig. 7 points | yes |
| C-03, B1 drop by 120 K required by Eq. [1] | 0.11 cm⁻¹ | 0.109 | A = 0.32/8.78; A·2.98 | yes |
| C-03, 5 K deviations after refit from 140 K (B1, B3, B4, A8) | -0.56, -1.07, -0.41, +0.26 | -0.56, -1.07, -0.41, +0.27 | least squares | yes |
| C-03, deviations at 120 K | 0.03-0.13, comparable to rms | 0.06-0.13 (rms 0.04-0.05); B3 0.29 for a 200 K start | same | partly, sentence rewritten |
| C-08, residual/S² against Table 1 | four values differ 25-35% | B1 0.14/0.105, A3 1.7/1.375, B4 0.08/0.06, A6 0.33/0.49, A11 0.93/0.75: five, 20-45% | 4 K residuals of Fig. S6 / 2.25 | no, corrected |
| B-02, χ_mol at 300 K against Cr³⁺ | 4.6×10⁻⁴; 15 times | 4.65×10⁻⁴; 15.5 | 2.2×10⁻⁶ × 211.25; 1.875/260 | yes |
| D-01, activated ratio R(175)/R(272) | about 50 | 50.7 | exp(1926 × 0.002038) | yes |
| D-06, XAS offset | 9.5 eV | 9.5 | 585.7 - 576.2 | yes |
| E-05, mode energies | 26.7, 28.7, 31.6, 33.0 meV | 26.7, 28.6, 31.6, 33.0 | cm⁻¹ / 8.066 | yes |
| E-04, separation of the 300 K bands | about 90 meV | 85 meV | 1239.84 × (1/914 - 1/975) | changed to 85 |

## 3. Quotations

All 49 claim texts were matched against the paper's text by `build_claims.py`: 47 exact, 2 as words only (E-04, F-01), both checked by hand and verbatim. Citation quotes were matched against the source texts or abstracts; C-002 and C-006 are split by two-column layout and were confirmed by hand. Other quoted strings in the scrutiny blocks and synthesis were matched mechanically; those not found in the paper are quotations of outside sources, apart from E-04's claim text (checked above).

## 4. Consistency

`claims.json` was built from the registry and blocks by `build_claims.py`. No difference was found between blocks and the synthesis table before the changes below; the table was updated with them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 (Critical) | Two modes on CrPS4 turn down below 30 K; the isolated ones do not (Fig. 7). | partly | answered with evidence; confidence High to Medium | - |
| F-06 (Critical) | Widths on CrPS4 lie above the drawn curve; isolated ones do not. | yes | answered with evidence (same fit for both, ~90 caveat) | - |
| F-07 (Critical) | Room-temperature shift plus low-temperature features show proximity. | yes | none | - |
| C-07 (Critical) | b-axis anomaly [29], and Raman is a local probe (p. 14). | partly | answered with evidence | - |
| G-02 (Critical) | Abstract says "results indicate"; b anomaly, phonons and PL agree. | yes | none | - |
| E-04 (Critical) | T* is 120-140 K (Sec. 1), and Fig. 5(f) steps just above 140 K. | no | answered with evidence; the location argument dropped. No rise of a Huang-Rhys factor is shown in any narrower form, so Critical stands | - |
| F-02 (Major) | The claim says only "coupling"; a repeatable shift shows the layers interact. | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Major to Minor) | Fig. 6(b) and Fig. 7: the shift recurs over the temperature series. The sentence on p. 12 does not say the coupling is magnetic, so it needs only a clarification; the magnetic claim is judged in F-07. |
| C-03 (Major) | B1 and B3 show the departure without a model. | yes | none | - |
| C-05 (Major) | The four modes shown in Fig. 2 as CrS6 do depart. | yes (Fig. S5 counter-examples, checked) | none | - |
| C-06 (Major) | B1, B3, B4 widths deviate, A9 does not. | yes (A8 does) | none | - |
| C-08 (Major) | The table only ranks the couplings. | yes | numbers corrected | - |
| C-10 (Major) | Anomalies reach above 100 K. | yes | none | - |
| B-03 (Major) | Data visibly leave the line near 120 K. | yes | none | - |
| D-02 (Major) | The plateau is unmistakable. | yes (one trace) | source statement corrected | - |
| D-04 (Major) | The current falls threefold from 150 to 50 K. | yes (gradual fall granted) | none | - |
| D-05 (Major) | Stated as interpretation in the discussion. | yes | none | - |
| D-06 (Major) | Claimed only as "subtle". | yes | none | - |
| E-03 (Major) | Structure grows below 150 K. | yes | none | - |
| E-05 (Major) | 29 meV matches B4. | yes | none | - |
| E-07 (Major) | A schematic model. | yes | none | - |
| G-01 (Major) | Every probe changes above TN. | yes | none | - |
| G-03 (Major) | Outside mPDF supports correlations. | yes (first half granted) | none | - |
| G-06 (Major) | The heterostructure shows the transfer. | yes (F-07) | none | - |

Each Critical and Major severity was re-rated on the rubric's tests. One changed: F-02, Major to Minor (table above). B-04 and A-07 changed verdict in step 2; neither was or became Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 credited with showing no anomaly near 120 K | Says its range is 175-300 K | group_D, ref_52, synthesis, citations | D-02 | no |
| 2 | C-018 said to agree on the 19-mode set | A-07 rewritten: Supported to Partially Supported, Minor, High | group_A, synthesis, citations | A-07 | yes |
| 3 | B-04 "Contradicted": the cusp at 2 T is weakened, which "suppressed" can mean | Partially Supported, Minor, Medium | group_B, synthesis, methods | B-04 | yes |
| 4 | F-02 over-rated (see defence pass) | Partially Supported, Minor, Medium; left issue I-1 | group_F, synthesis | F-02 | yes |
| 5 | F-04 did not state the best case | Added with whole-range fit; confidence Medium | group_F, synthesis, methods | F-04, F-05 | no (confidence) |
| 6 | F-03 departure depends on the fit window | Noted; confidence Medium | group_F, synthesis | F-03 | no (confidence) |
| 7 | F-06 agreement figure; no same-fit width test | 0.35 cm⁻¹; test and ~90 cm⁻¹ caveat added | group_F, synthesis | F-06 | no |
| 8 | E-04: location argument ignored the paper's 120-140 K range; "change of fit" shown only at 300 K | Rewritten; synthesis summary and I-3 reworded | group_E, synthesis | E-03, E-04 | no |
| 9 | C-03 "comparable to the fit rms" at 120 K | Window dependence stated; "every phonon" sourced to Table S1 | group_C, synthesis | C-03 | no |
| 10 | C-08 λ comparison incomplete (A6) | Five values, 20-45% | group_C, synthesis | C-08 | no |
| 11 | C-014, C-015 abstracts said to state Δω ∝ ⟨Si·Sj⟩ | Attributed to exchange-modulation theory and the paper | group_C, methods | C-08 | no |
| 12 | C-07 did not answer the "Raman is a local probe" argument | Answer added | group_C | C-07 | no |
| 13 | "Behaves the same with or without the magnet" overstated (shifts differ) | Narrowed | synthesis | F-07 | no |
| 14 | No citation entry for the ref. 7 record; references lacked years or titles | C-017 added; references completed; C-009 v2 title noted | citations, synthesis | - | no |
| 15 | Ref. 29 record gave p. 3 for the lattice parameters | p. 4 | ref_29 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 30's two statements (A-08, E-06) remain Cannot Evaluate because only its abstract is open.
