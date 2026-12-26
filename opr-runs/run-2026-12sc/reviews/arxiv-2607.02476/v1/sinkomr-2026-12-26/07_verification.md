# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kreps et al., SRF 2009, TUPPO036 | full_text | error (incomplete description) | other | statement amended in D-02, D-03, ref_14 and synthesis; verdicts unchanged |
| C-012 | Ballantini et al., CQG 20, 3505 | metadata | could not open | none | stays unverified; search for an open copy already logged |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Records with a DOI or arXiv identifier were looked up; the one mismatch (C-008, year) is the 2024 preprint against the 2025 journal year. C-002, C-004 and C-007 have no such identifier; their copies were matched by their quotations. The C-003 abstract was fetched again from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-05, switch-off | τ ≈ 0.060 s, Qm ≈ 1400 | 0.060–0.062 s, 1410–1460 | log fit over three windows of the Fig. 9 vector trace; axis ticks re-read (64 units per s); ωm = 2π·3750 | yes |
| F-05, plotted Qm | about 3900 | about 3900 | marker height on the log axis of Fig. 9 | yes |
| F-05, re-fit of the rise | about 3300 | 3260 | Eq. (1) re-run | yes |
| Synthesis, Topic 6: ratio to fitted value | about 2.5 times | 2.7 (2.3 to the re-fit) | 3900/1420; 3260/1420 | no, corrected |
| Topic 4, threshold formula | 2MΩ²V^(2/3)/(C²QsQm) | same | from 4g0²n/(κγ) = 1, g0 = (ωC/2V^(1/3))·(ħ/2MΩ)^(1/2), n = U/ħω; units kg m² s⁻² = J | yes |
| Topic 4, units statement | "rad s⁻¹ per metre times ω-normalisation" | rad s⁻¹ m⁻¹, C dimensionless | from Eq. (A.3) | no, reworded |
| Topic 4, volume | 4.4 L (one cell) | 8.9 L (both cells) | C is normalised over the cavity volume (C-008 Eq. 5.5); two spheres of radius 0.102 m | no, corrected |
| Topic 4, mass | 4.4 kg | 4.4 kg | 2 × 2.2 kg, C-001 Table III; the wording "2 mm sphere" clarified | yes |
| D-02, synthesis: U_th at C = 0.1, Qm = 3e3 | 6 mJ | 10 mJ | formula with V = 8.9 L; table rescaled by 1.59 | no, corrected |
| D-02: U_th at C = 0.5 | 0.2 mJ | 0.4 mJ | same | no, corrected |
| D-02, synthesis: detuning factor at 10 Hz | 85 | 26 | 85 used the linewidth at Qm = 5e3 and omitted the 0-mode linewidth; at Qm = 3e3, Δf = 3.63 + 0.34 Hz | no, corrected |
| F-08, back-action | 350·U0 s⁻¹ | 220·U0 s⁻¹ | C² ω0 U0/(2MV^(2/3)ωm²) with V = 8.9 L | no, corrected |
| D-07, energies | none at ≤ 0.6 J, always at ≥ 0.8 J | same | p. 7 text | yes |
| A-03 | BCS about 39 nΩ; Rs 78–87 nΩ | 39; 78–87 | 15 × (2.1/1.3)²; 823/Q0 | yes |
| D-10 | 11 % in field | 11 % | √(1.6/1.3) | yes |
| D-05 | about 105 RF periods | 105 | 50 ns × 2.1 GHz | yes |

## 3. Quotations

All 36 claim texts were matched by script: 28 exact, 5 as words only (D-01, D-02, E-01, F-04, F-06), 3 not found (F-03, F-05, G-01). The three were checked by hand against the layout text: each is verbatim, broken by a column, a figure or a line-end hyphen.

## 4. Consistency

`claims.json` rebuilt from the registry and blocks; the synthesis table was updated for D-03 and F-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The exchange is reported as an observation that blocked the π-mode measurement | yes | none (headline claim holding only in narrower form is Major) | — |
| D-02 | p. 5 says neither hypothesis can be confirmed or excluded | yes: abstract and §V still name multipacting, and no non-electron cause is considered | none | — |
| D-04 | p. 7 says "assuming it to be the cause" and that the proof is not conclusive | yes: the type is inferred after assuming the mechanism, and §V repeats it | none | — |
| D-07 | p. 7 states the 0.6 J mismatch and attributes it to surface defects | yes: §V drops the gap; defects were not simulated | none | — |
| D-03 | p. 5 already names field emission beside multipacting; the conclusions do not rest on [13, 14] | no | severity lowered Major to Minor | p. 5, "field emission and/or multipacting"; §V, p. 8, rests the conclusion on observations and simulations, so it stands with the citation corrected to electron current from field emission |
| F-05 | 6 % is the fit spread; only the order of magnitude is concluded | partly | severity lowered Major to Minor | §V, p. 9, "of the order of Qm ∼ 10^3", and p. 6 comparison with [11]: a factor of 2–3 leaves these, the comparison with 1e6 and the rise with frequency standing |
| F-09 (Contradicted) | the ideal geometry mostly has C below 0.1; the scanned model does not yet match measured mechanical modes | partly | reply added to the block; verdict and severity unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cavity volume taken as one cell | 8.9 L; table and values recomputed | 05_methods, group_D, group_F, synthesis | D-02, F-08 | no |
| 2 | Detuning factor inconsistent with the threshold's Qm | 26-fold at 10 Hz | 05_methods, group_D, synthesis | D-02 | no |
| 3 | Kreps et al. described as linking the effect to field emission only | added the growth without measured radiation | group_D, ref_14, synthesis, citations | D-02, D-03 | no |
| 4 | "About 2.5 times" | about 2.7 times | synthesis, 05_methods | F-05 | no |
| 5 | Severity of D-03 and F-05 | Minor; moved to section 4 of the synthesis | group_D, group_F, synthesis, claims.json | D-03, F-05 | severity only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (reference [1]), the report of an antenna breakdown in the earlier cavity (D-09, D-10).
