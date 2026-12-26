# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies saved during this review run; records were looked up again with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Gor'kov and Rashba, PRL 87, 037004 (2001) | full_text (preprint) | error | unsupported (for E-05 to E-07: no Pauli-limit formula in it) | patched: those uses moved to C-011; kept for F-07 with a new quotation |
| C-020 | Klemm, Luther, Beasley, PRB 12, 877 (1975) | metadata | could not open | - | stays unverified; no finding rests on it |

Valid: C-001 to C-004, C-006 to C-019, C-021 (19 sources). All 21 records match. The 20 quotations recorded before this phase were each found in a saved source copy, ignoring white space and line breaks; the replacement quotation for C-005 was taken from its source copy.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, Fig. 2(c,d) | +11.5/−20, +20/−11.5 µA | +11.3/−20.1, +19.9/−11.5 | pixel measurement of the zero-resistance region | yes |
| C-07, Fig. 2(a,b) | +1.4/−1.8, +1.8/−1.4 µA | +1.45/−1.8, +1.8/−1.5 | enlarged crop | within ±0.1; values updated |
| C-02, Fig. 4 | half-resistance Tc 0.34, 0.63 K | 0.345, 0.637 K | (110) minimum about 26 Ω at 0.34 K against 28.5 Ω; (100) interpolated between 4.5 Ω at 0.58 K and 18.5 Ω at 0.66 K against 14.5 Ω | yes |
| E-05 | H_P 0.63, 1.17 T | 0.632, 1.172 T | 1.86 × Tc | yes |
| E-07 | ratios 3.5, 3.0; printed 5.5, 4 | 3.48, 2.99; 5.38, 3.91 | 2.2/0.632, 3.5/1.172, 2.8/0.521, 4/1.023 | yes |
| D-03 | 5, 10 nm (3D); 19, 36 nm (2D) | 5.2, 10.2; 19.2, 37.7 nm | k_F = (3π²n)^(1/3); l = ħk_F/(n e² R_s d) | yes |
| D-05 | 0.0011, 0.0038 | 0.00108, 0.00378 | Δτ/ħ | yes |
| E-09 | d_sc 12, 7 nm | 12.3, 7.1 nm | √3Φ0/(π H ξ) | yes |

## 3. Quotations

All 42 claim texts were matched against the paper text: 40 exact, 1 as words only (F-06), 1 not found (E-04). Both were checked by hand and are verbatim: E-04 differs by the hyphenation of "two-dimensional" at a line break, F-06 by a page number falling inside the sentence.

## 4. Consistency

`claims.json` was rebuilt from the blocks. C-07 severity and headline flag were changed in the block, registry, extraction list and synthesis together. Synthesis statements were traced to claim blocks, reference notes or method topics; the exception is correction 4.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | The paper says the asymmetry reverses with sweep direction and claims no diode effect; abstract and conclusions state no asymmetry | Partly | severity lowered, Critical to Major; headline no. Verdict unchanged, since the paper still treats the asymmetry as a property to explain (Sec. II.B) | Abstract (p. 1) and Conclusions (p. 6): neither states an asymmetry. The anisotropy they state rests on current and field magnitudes (Figs. 2–4), which do not depend on polarity |
| C-02 | The values are offered as estimates and Fig. 2 shows zero resistance ending near them | Yes (strongest reading) | none | - |
| C-05 | Switching currents differ clearly between directions on (100) | Yes (narrower form kept) | none | - |
| C-06 | The paper says the anisotropy is more accentuated on (100) (p. 4) | Yes (narrower form is the (100) one); it does not say that (110) shows no Hc2 difference | none | - |
| E-05 | The arithmetic follows from the quoted Tc | Yes | none | - |
| E-07 | The 0.9 Rn criterion is stated in the Fig. 4 caption | Yes: no criterion is given for Tc | none | - |
| F-01 | "Likely" is hedged and defects are documented | Yes: defects do not produce a sweep-dependent sign | none | - |
| F-04 | Diffraction shows anisotropic planar defects (p. 5) | Yes: no link to transport is measured | none | - |
| F-05 | Spin-orbit scattering is the remaining candidate after exclusions | Yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [59] cited for the Pauli-limit formula | Cite the paper's Fig. 4 caption and [39] (C-011) | group_E, citations.json, ref_59, synthesis | E-05, E-06, E-07 | no |
| 2 | C-07 rated Critical and headline, partly on the journal abstract of a version not reviewed | Major, not headline; journal difference stated in the synthesis | group_C, registry, extraction, synthesis | C-07 | no |
| 3 | [11] credited with a (110)/(100) Tc comparison | Attributed to [12] only | group_C, synthesis | C-02 | no |
| 4 | Synthesis listed [44] as read in full | Removed; record check only | synthesis | none | no |
| 5 | Alignment and verdict text in the nine reference notes was cut to single letters | Written out from the source notes and blocks | 04_references | none | no |
| 6 | Synthesis said comparable studies fit Hc2 to get τ_so; C-019 fits tunnelling spectra | "extract such a time from fits" | synthesis | F-05 | no |
| 7 | Panel (a,b) edge values | Updated within reading uncertainty | group_C, extraction, synthesis | C-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-005 for the Pauli-limit formula. No source is marked removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 ([37]), only the statement that it could not be opened. Other background references of the paper were checked for their record only and carry no finding.
