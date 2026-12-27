# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind the review)
Web access: yes (arXiv and Crossref reachable; publisher sites not)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Nakamichi et al., J. Phys. Soc. Jpn. 95, 063703 (2026), arXiv:2605.07085 (paper's [67]) | full_text | error (the review misdescribed the source) | other | The review said the source states only the weaker L_SO <~ L_phi and called the paper's ">>" its own strengthening. The opened text also says "the condition Lϕ ≫ LSO required for clear WAL behavior" (Sec. on the temperature dependence of the cusp). Patched C-17, ref_67 and the synthesis; status `corrected`; C-17 keeps Partially Supported (shown for one of three films). |
| C-011 | Li et al., Crystals 12, 773 (2022) ([22]) | metadata | could not open | | stays unverified; B-05, B-06 comparison values for sputtered films rest on it |
| C-012 | Liu et al., npj Quantum Mater. 9, 57 (2024) ([57]) | metadata | could not open | | stays unverified; half of the support for C-14 |
| C-013 | Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) ([10]) | metadata | could not open | | stays unverified; second source for C-17 |
| C-014 | Assaf et al., Appl. Phys. Lett. 102, 012102 (2013) ([59]) | metadata | could not open | | stays unverified; source of the beta term in Eq. (2) |
| C-015 | Sugai, Murase, Kawamura, Solid State Commun. 23, 127 (1977) ([38]) | metadata | could not open | | stays unverified; A-06 on SnTe Raman positions |

Valid: C-001 to C-005, C-007 to C-010 (9 sources; each opened as arXiv full text, the quotation in `citations.json` found in the text, and the statement it supports checked; C-010 supports only "p-type SnTe", as the review already said). Records of all 15 matched by `verify_citations.py` (the first pass flagged the arXiv-versus-print year for C-002, C-004, C-007, C-009 and the missing year for C-008; the references in `citations.json` now give both years). No Critical severity and no Contradicted verdict rests on an unverified source.

## 2. Numbers

Constants: hbar = 1.0546e-34 J s, e = 1.6022e-19 C. Eq. (1) as printed: ΔG = -(α e²/πh)[ψ(B_φ/B + 1/2) - ln(B_φ/B)] + βB², ΔG in e²/h, so the first term is -(α/π)[ψ - ln]; B_φ = ħ/(4eL_φ²).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08 / I-1: Eq. (1) at the reported α = 1.37, L_φ = 123 nm (200 °C, 2.5 K) | -1.3 to -1.4 e²/h at 2 T | -1.43 at 2 T (β = 0); -1.41 at 1.9 T; -1.31 with β_q = +0.0285 x B² added | B_φ = 1.0546e-34/(4 x 1.602e-19 x (123e-9)²) = 0.01088 T; at B = 1.9 T x = B_φ/B = 0.00572; ψ(0.50573) = -1.9355 (ψ(1/2) = -1.9635 plus 0.0057 x ψ'(1/2) = 4.93 x 0.0057), ln x = -5.163, bracket = 3.227, times α/π = 0.4361 gives 1.407, so ΔG = -1.407 | yes |
| C-08: β from Eq. (2) with L_so = 16.54, L_e = 8.5, L_φ = 123 nm | 0.0285 e²/h per T² | 0.02851 | B_so = 0.6015 T, B_e = 2.2776 T, B_φ = 0.01088 T; -(1/24π)(1/2.879)² + (3/48π)(1/(0.802+0.0109))² = -0.00160 + 0.03011 = 0.0285 | yes |
| C-08: Fig. 3(a), 2.5 K ΔG at B = 0.34, 0.6, 1.0, 1.4, 1.9 T | -0.36, -0.46, -0.54, -0.58, -0.60 (±0.015) | -0.357, -0.458, -0.542, -0.581, -0.602 | re-read from a 300 dpi render of p. 9 (pdftoppm -r 300): the purple 2.5 K trace extracted per pixel column, axes calibrated on the tick labels (0.0 at y = 1340 px, 718 px per e²/h; B = 0 at x = 833 px, 190 px per T), mean of ±B | yes |
| C-08: Fig. 3(b), (c), 2 T | -0.66, -0.92 | -0.67, -0.92 (about 0.93) | same method, calibrations 645 and 488.6 px per e²/h | yes (within ±0.015) |
| C-08: free HLN fit of the three 2.5 K traces (2α; L_φ) | 1.32, 1.40, 1.61 (130, 138, 152 nm) | 1.27, 1.33, 1.67 (138, 152, 150 nm), rms 0.0009 to 0.0011 e²/h | least-squares fit of Eq. (1) to 17 points (0.3 to 1.9 T) read from my own extraction; a fit with α held at the reported 1.37, 1.42, 1.75 and L_φ, β free leaves rms 0.028 to 0.038 e²/h (30 times larger); at the reported α and L_φ the model at 2 T is -1.41, -1.53, -1.89 against the plotted -0.61, -0.67, -0.93 | yes (2α within 5 % of the review's; ratio reported/refit 2.1 to 2.2 against the review's 2.0 to 2.2) |
| C-08 / C-09: Fig. 4(a) at 2.5 K | 2.74, 2.84, ~3.5 | 2.74, 2.84, 3.50 (and 100 °C 3.08 to 3.50 over the range) | read on the 300 dpi render of p. 11; matches the text | yes |
| C-03 / C-16: Fig. 4(b), 200 °C | L_φ 120 nm and L_so 14.5 nm at 2.4 K | 120 and about 14.5 | read on p. 11 render | yes |
| A-08 / I-4: electron range of 15 kV electrons | about 1.5 µm | 1.47 µm | Kanaya-Okayama R = 0.0276 A E^1.67/(Z^0.889 ρ) = 0.0276 x 123.2 x 92.1/(33.0 x 6.45) | yes |
| A-08: Te in the buffer relative to Sn in the film | 22 %; stoichiometric film reads about 1.2:1 | 22.5 %; 1.23 | Te: 7.86/800.76 x 6.022e23 x 3 x 1e-6 cm = 1.77e16 cm-2; Sn: 6.45/246.3 x 6.022e23 x 5e-6 = 7.89e16 cm-2 | yes |
| A-08 / A-09: vacancies implied by the Hall density | 1.7 % | 1.74 % | 5.5e20/(2 x 1.577e22) | yes |
| A-08 / I-4: what Te:Sn = 2:1 means | "a third of the Sn sites empty" | a third (extra Te on Sn sites, fixed site count) or a half (Sn vacancies on a full Te sublattice) | Sn fraction 1/3 against 1/2: (1/2 - 1/3)/(1/2) = 1/3; Sn/Te = 1/2 on a full Te sublattice gives 1/2 | partly: wording was one-sided. Patched in A-08, I-4 and the extraction (Q-6); both readings are far from 1.7 %, so no verdict changes |
| B-03 / I-2: buffer conductance share | 15, 35, 40 % | 15.4, 34.7, 39.9 % | R_buffer = 1/(n e µ t) = 1/(4e19 x 1.602e-19 x 400)/1e-6 cm = 390 Ω; R_SnTe = ρ/50 nm = 71, 207, 259 Ω; share = (1/390)/((1/390) + 1/R_SnTe) | yes (inputs from C-004 are illustrative, as the review says) |
| C-15: mean free path from n and µ at 2.5 K | 5.3, 2.4, 2.2 nm (3D); 3.3, 1.5, 1.4 (4 valleys); 27, 12, 10 (2D, t = 50 nm); B_tr 0.44 T for 100 °C (2D) and 4.6 T for 8.5 nm | 5.3, 2.4, 2.2; 3.3, 1.5, 1.4; 27.3, 11.7, 10.2 nm; 0.44 T and 4.56 T | l = ħ k_F µ/e with k_F = (3π²n)^(1/3), (3π²n/4)^(1/3) or (2πnt)^(1/2), inputs n = 5.5, 3.6, 3.0 x 10^20 cm-3 and µ = 31.5, 16.7, 16.0 cm²/Vs from Fig. 2(e, f); B_tr = ħ/(2eL_e²) | yes |
| A-02 (random) | 6.2 %, 1.7 % | 6.2 %, 1.7 % | (4.759 - 4.462)/4.759; (4.386 - 4.462)/4.386 (lattice constants recalled by the review, not opened by me either) | yes |
| B-01 (random) | RRR 1.49, 1.27, 1.12 | 1.49, 1.27, 1.12 | 5.3/3.55, 13.1/10.35, 14.5/12.95 from the values read in the review | yes (arithmetic only; Fig. 2(a) not re-read, as no Major finding rests on it) |
| B-02 (random) | n = 2.8e20 cm-3 | 2.81e20 | R_H = 20e-6 Ω cm/9 T = 2.22e-6 Ω cm/T = 0.0222 cm³/C; n = 1/(e R_H) | yes |
| B-04 (random) | µ = 32.0 (100 °C, 2.5 K) | 31.97 | 1/(5.5e20 x 1.602e-19 x 3.55e-4) | yes |
| C-05 (random) | exponents 0.76, 0.69, 0.78 | 0.758, 0.694, 0.784 | ln(123/43)/ln 4, ln(123/47)/ln 4, ln(120/40.5)/ln 4 | yes |

Reading of Fig. 3(a to c) and Fig. 4(a, b) at 300 dpi agrees with the review's values within the reading uncertainty; the factor-of-two result of C-08 is reproduced independently (reported 2α is 2.1 to 2.2 times the value the plotted curves require). I also confirmed in Fig. 1(b) (crop at high resolution) the A-04 reading: (222) peak height 100 °C > 150 °C, 150 °C is the film with (200), (220), (222), (422), 200 °C is (222) only and narrow.

## 3. Quotations

All 44 claim texts were matched against the paper text by `build_claims.py`: 39 exact, 1 as words only (B-01), 4 not found by the program (C-02, C-14, D-04, E-04). I checked all five by hand against `paper.txt`: C-02 breaks at the line-end hyphen "Hikami-Larkin-/Nagaoka" (Abstract); C-14 breaks at "three-/dimensional" (p. 8); D-04 continues after a page and figure break ("crossover" ... "toward the low-temperature regime ..." at lines 504 to 509); E-04 breaks at "PLD-/grown" (p. 2); B-01 differs only in symbols ("ρxx (T→ 0)", "100o"). All are verbatim. The claim texts of the Major findings (A-04, A-08, C-02, C-08, C-11, E-01, E-02) are verbatim and correctly located. The quotation "increases progressively" (I-5) and "strongly influences" (I-3) are in the paper. The supporting quotations in `citations.json` were each found in the full text of the source (whitespace-normalised search; the Taskin quotation is split by the extraction's "Bi2 Te3" spacing and was read at line 494 of the text). No misquotation found; no relocation needed.

## 4. Consistency

`build_claims.py --write` rebuilt `claims.json` from the registry and the blocks. Verdict, severity and confidence agree between the blocks, the synthesis table (Appendix A) and `claims.json` for all 44 claims after the edits below (the program flagged one inconsistency during the pass, C-02, a headline claim with verdict Partially Supported that I had temporarily lowered to Minor; the rule requires Major, see section 5, so it was restored). Counts: 19 Supported, 14 Partially Supported, 6 Unsupported, 4 Cannot Evaluate, 1 Contradicted; severities 17 Minor, 7 Major, 1 Cosmetic, 19 none. The synthesis's Appendix B status of C-006 was changed to `corrected`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (I-1) | Eq. (1) is a typo or a notation difference (for example the code used a prefactor of α e²/2πh or fitted 2α), so the reported 2α is right in their convention and the fits are good; the ordering of 2α is unchanged. | yes: the review shows the discrepancy is a factor of 2.0 to 2.2 on all three films, the fit quality of the free fit, that the three opened sources use the same prefactor, and that the ordering survives; it names a normalisation or coding factor as an alternative and asks for the raw data. | none (Major kept: whichever convention applies, the absolute channel count, 2.7 to 3.5, which the paper compares with other SnTe films and reads as valley structure, cannot stand with Eq. (1) as printed; the claim is Contradicted by Eq. (1) and Fig. 3 of the paper itself) | Eq. (1) (p. 8), Fig. 3(a to c), Fig. 4(a) (pp. 9, 11); recomputed above |
| C-02 | The claim describes the analysis (an HLN-form interpretation, "suggestive"), not a 2D or surface origin; the paper itself says "a three-dimensional bulk contribution to WAL has also been reported in SnTe thin films [57] and In-doped SnTe nanoplates [58]", and the HLN form fits the cusps (even by the review's refit). | partly: the review lists four limits, says the HLN line shape is adequate and states the narrower form. | none (kept Major; I tried Minor and the program rejected it, correctly: a headline claim that holds only in a narrower form is Major) | The paper states the caveat (Sec. III, p. 8) but its conclusions go on to ignore it: Fig. 4(a) caption ("weaker coupling between the Dirac-valley transport channels"), p. 10 ("diffusive two-dimensional system"). Limitation stated but not respected, so the rubric rule on stated limitations does not lower it. |
| C-11 (I-2) | The sentence is an aim ("providing insights into ... the contribution of topological surface states"), and the paper admits a bulk contribution is possible (p. 8); no surface-state origin is asserted. | yes: the review answers that nothing in the paper separates surface from bulk or buffer, cites the angle test of C-002 and C-009, and keeps the verdict at "not shown". | none (Major kept: the same conclusions, 2α as a valley count and "lower disorder", rest on the surface-state reading) | Fig. 4(a) caption; p. 10 paragraph on 2α; Abstract first sentences framing the work as characterising the surface states |
| A-04 (I-5) | Intensities in Fig. 1(b) are not normalised so heights cannot be compared; the claim concerns the trend to a single (111)-oriented, sharper film at 200 °C, and the low-temperature films do show several orientations. | yes: the review says the 200 °C film is purely (222) and sharpest, notes the intensities are unnormalised, and narrows the claim to that. | none (Major kept: the claim is written as a progression with temperature, and the title's "structural refinement" rests on it; the figure shows 150 °C with the most mixed texture and the (222) line of 100 °C stronger than that of 150 °C) | Fig. 1(b) and the text on p. 5; re-checked on a high-resolution crop |
| A-08 (I-4) | The numbers are in Fig. S2 and the paper says only "close to 1:1" and "approximately 2:1"; EDS on thin films on substrates is routinely quantified with a thin-film correction. | yes: verdict is Cannot Evaluate because the supplement was not supplied; the three main-text checks (15 kV range, Te of the buffer, vacancy count against 2:1) are computed and flagged as needing Fig. S2. | none (Major kept, verdict Cannot Evaluate: the statement about the vacancy count was widened to "a third to a half", which does not change the argument) | Methods p. 3 (15 kV), Sec. III p. 5 (EDS statement and "phase-pure"); the abstract and conclusion use the composition to explain the carrier density |
| E-01 (I-3) | "Interplay" and "influences" are weak words; n, ρ and µ change strongly, texture changes, and the 2α and L_φ differ between films. | yes: the review lists exactly what changes and by how much, and narrows the claim to the sheet transport. | none | Figs. 2 to 4; the Abstract sentence; L_φ (2.5 K) 123, 134, 134 nm and p unchanged within errors |
| E-02 (I-3) | "Emergence" can mean that WAL is observed in textured annealed films. | yes: the review gives that narrower reading and says it is the one in E-01. | none (Major kept: a title is a headline claim and its natural reading, quantum transport emerging as the structure improves, is not shown) | Fig. 3, Fig. 4(a): WAL is present in all three films and the 100 °C film has the largest 2α and L_φ |

Severities re-rated on the rubric's tests alone: all seven Major findings keep their severity; no severity or verdict was lowered, and none raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said Nakamichi et al. state only the weaker criterion L_SO <~ L_phi and that ">>" is the paper's own strengthening; the source also says "the condition Lϕ ≫ LSO required for clear WAL behavior". | Description patched; citation verdict in the note changed from "Supports in part" to "Supports"; C-006 recorded as `corrected` (error `other`). | 03_scrutiny/group_C.md (C-17), 04_references/ref_67.md, 06_synthesis.md (section 6, Appendix B) | C-17 | no (still Partially Supported, Minor: one film of three) |
| 2 | "2:1 corresponds to about a third of the Sn sites empty" was one-sided (it is a third if the extra Te sits on Sn sites, a half with Sn vacancies on a full Te sublattice). | Reworded in all three places. | 03_scrutiny/group_A.md (A-08), 06_synthesis.md (I-4), 00_extraction.md (Q-6) | A-08 | no |
| 3 | No citations table or claims table existed. | Built `citations.json` (15 entries, including C-007 and C-008 used only as evidence) and `claims.json` (44 claims). | citations.json, claims.json | all | no |
| 4 | Header lines. | `Citation verification: partial` confirmed against `citations.json` (10 confirmed or corrected, 5 unverified); `run.json` `finished` 2026-12-18 (clock read with `date -u +%F`), `citation_verification` partial, `verification_context` separate; `models` untouched. | run.json (confirmed values; unchanged because they already read as the computed ones), 06_synthesis.md header (unchanged) | n/a | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the old description of [67] as a weaker inequality was searched for in all files: "weaker", "Supports in part: generic criterion").

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 ([22], comparison values for sputtered films in B-05 and B-06), C-012 ([57], the other half of C-14), C-013 ([10], second source for the strong-SO criterion in C-17), C-014 ([59], origin of the β term, C-02), C-015 ([38], SnTe Raman positions, A-06). No Contradicted verdict and no Critical severity rests on any of them (there is no Critical finding; the single Contradicted claim, C-08, rests on the paper's own Eq. (1) and Figs. 3 and 4). The supplement of the paper (Figs. S1 to S4, Note S1) was not available to this check either.
