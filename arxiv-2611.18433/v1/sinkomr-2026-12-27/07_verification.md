# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Miertschin et al. 2026 (Ref. 32) | none | could not open | | keep as unverified; no finding rests on it |

Valid: C-001 to C-013 and C-015 (14 sources). Records: `verify_citations.py` gave 14 matches and 1 entry without identifier (C-014). Full-text quotations for C-001, C-002, C-003, C-004, C-007, C-008 and C-009 were matched against the downloaded arXiv copies; the abstracts of C-005, C-006, C-010 to C-013 and C-015 were re-read through OpenAlex. "Confirmed" covers only the statement quoted; for C-010 to C-013 the full text was not reached.

The B-10 finding depended on a source not read in full (Ref. 36, C-010). Open copies listed by OpenAlex (DORA PSI, CLOK, eScholarship, OSTI) and the APS PDF were refused by the network policy, a second CLOK host name did not resolve, and no arXiv copy was found. A web-search summary gives a T0 near 6,100 K for that work; it is not counted as reading.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-1 | ξ = 1.8 Å (x = 0.8) | 1.79 Å | 2.8 × 14.40 eV·Å / (5 × 8.617e-5 × 52,258 eV) | yes |
| B-08 | ξ ≥ 3.85 Å needs ε ≤ 2.3 | 2.33 | 5 × 1.79 / 3.85 | yes |
| B-09 | U = 1.6 eV; separation 1.8 Å | 1.61 eV; 1.80 Å | 4.503 eV / 2.8; 14.40 / (5 × 1.6) | yes |
| B-11 | ξ = 793, 44.6, 3.6, 1.8 Å; 12-fold step | 793, 44.6, 3.61, 1.79; 12.4 | same formula; 44.6 / 3.61 | yes |
| B-05 | hop length/ξ = 0.34 at 65 K | 0.34 (0.67 with the paper's 1/2) | 0.25 × √(118/65) | yes |
| B-10 | factor 7.5; 2 | 7.47; 2.09 | 52,258 / 7,000; / 25,000 | yes |
| D-07 | electron sphere 0.008 per cell; 0.05 subtracted | 0.0078; 0.41 − 0.36 | (4π/3)(0.2)³ / (2π/3.87)³ | yes |
| D-07 | p_h 0.39, 0.47, 0.41 ± 0.12, 0.15, 0.19 | 0.38, 0.47, 0.40 ± 0.12, 0.16, 0.18 | (2k_F)³ / (2π/3.87)³; 3 δk_F/k_F | yes, to rounding |
| D-08 | ρ = 0.6–1.1 and 1.6–3.2 mΩ·cm; film 200–400 times more | 0.56–1.12; 1.62–3.24; 190–380 | ρ = 6π²ħ/(g e² k_F² ℓ), g = 2 or 1, ħ/e² = 4108 Ω, ℓ = 1/Δk; 618 / ρ | yes (prefactor checked from n = g k_F³/6π²) |
| F-01 | ΔV/W = 0.8–2 | 0.83–2 | 1/1.2; 2/1.0 | yes |
| B-06 (Fig. S3.1c) | p = 0.75±0.006 (x = 0.4), 0.53±0.04 (x = 0.8) | read the same; ln W slope about −0.8 for x = 0.4 over ln T 5.7–6.15 | figure re-read | yes |
| D-10 (Fig. S6.4) | exponents about 2.3 to 1.9 | 2.3, 2.3, 2.3, 2.19, 1.9 for 0.33–0.75 eV | inset re-read | yes |
| D-03 (Fig. S6.1) | x = 0.8 carpet shows no dispersion | horizontal features; no four-pocket map | panel viewed | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 41 exactly, B-13 as words only (checked by hand, S3 p.31). Page numbers were compared with the PDF pages; several were off by one and are corrected (item 6).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after all changes; the Appendix A table was edited for B-10 and D-09 and agrees with it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Absence of grains leaves intrinsic hopping | yes, percolation not excluded | none | — |
| B-06 | The paper states a small deviation for x = 0.4 | partly | answered with evidence: the 500 K fit and p.13 ignore the caveat | — |
| B-08 | R_hop (8.6 Å) exceeds ξ, so ES hopping is admissible | yes, ξ is below the cell | none | — |
| B-09 | Interaction energies above a bandwidth occur | partly | answered: this is a long-range energy at sub-cell distance; gap-width comparison dropped | — |
| B-11 | Agreement is claimed only for x = 0.4–0.8, and x = 0.2 is disclaimed (S3) | partly: x = 0.3 is not disclaimed, and ξ at 0.4–0.8 rests on B-08 | none | — |
| B-12 | Unit-cell localization needs overlap corrections | yes, the cited correction is for T of order T_ES | none | — |
| D-03 | The caption says dispersion is partially conserved, seen in the lower maps | now yes | answered with evidence: the x = 0.8 map and carpet show neither | — |
| D-04 | Bands are preserved where measurable (x ≤ 0.2) | yes, narrowed to that | none | — |
| D-09 | Losing the band at x = 0.8 is what passing the limit looks like | now yes | answered; confidence lowered to Medium (a judgement) | — |
| D-10 | S6 limits the fit to x = 0.8 for stated reasons; the claim says only "consistent with" | now yes | answered: exponent is 2.3±0.1 over the claimed width and no control is fitted | — |
| D-11 | Broadening and suppression are consistent with localization | yes, that narrower form is granted | none | — |
| E-01 | Exponent, spectra and microstructure agree | yes | none | — |
| E-03 | Annealing, Mn, Fe and Cr XPS and hole counting | yes; Fe and Cr fits now mentioned | answered with evidence | — |
| F-01 | The Discussion estimates ΔV and W | yes, the ratio need not exceed 1.5 | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 called the benchmark rejected by its source, but it is cited to two works and Ref. 36 was not read | Cannot Evaluate, Low; synthesis and reference notes rewritten | group_B, synthesis, ref_36, ref_37 | B-10 | yes (Unsupported to Cannot Evaluate) |
| 2 | D-10 implied no fit reaches near E_F; did not report the paper's reason for fitting x = 0.8 only | Text corrected; reply answered | group_D, synthesis | D-10 | no |
| 3 | D-03 said x = 0.8 features lie at similar energies | The intense band near 2 eV is not evident at x = 0.8 | group_D | D-03 | no |
| 4 | B-09 set U against a gap width that is only a lower bound | Comparison removed, reason restated | group_B | B-09 | no |
| 5 | I-3 said vacancies drive "the same behaviour"; the source reports a Mott–Anderson insulator in a nickelate, not ES hopping | Reworded | group_E, synthesis | E-03 | no |
| 6 | Page locations off by one | Corrected | registry, scrutiny, ref_28, ref_32, ref_54 | B-01 to B-07, B-11, C-04, C-05, D-08, E-03, E-04 | no |
| 7 | B-05 "theory does not apply" was too strong; B-06 and E-03 omitted the authors' side | Reworded and added | group_B, group_E | B-05, B-06, E-03 | no |
| 8 | D-09 confidence High for a judgement call | Medium | group_D, synthesis | D-09 | no |
| 9 | Extraction gave tier 2 for the D-09 headline; registry gives 3 | Extraction set to 3 | 00_extraction | D-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (Ref. 32), the paper's muon statement in C-05; C-05 does not rest on it. The T0 value for Ref. 36 mentioned in B-10 is also unverified, and B-10 is Cannot Evaluate for that reason.
