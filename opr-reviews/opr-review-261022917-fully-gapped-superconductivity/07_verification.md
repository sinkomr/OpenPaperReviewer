# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent (the orchestrator's brief allowed this). The checks below were done by re-opening every source and re-deriving every number rather than from memory, but a checker that wrote the review is not independent; this is a limit of the review.
Web access: yes
Run status: not a resumed run (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Lei et al. 2024 [paper ref 29] | metadata | could not open | n/a | kept as unverified; no verdict rests on it (D-02, D-05 judged on the paper's own numbers; F-01, E-04 use only its title and say so) |
| C-006 to C-014 | Records of paper refs [32], [25], [26], [27], [34], [35], [37], [12], [13] | metadata | could not open (not attempted beyond the record; background, low priority) | n/a | kept as unverified; used only for record mismatches and titles, stated as such |
| C-004 (use in C-01, C-04, C-05, C-07) | Prozorov and Giannetta 2006 | full_text | error in three attached statements | unsupported | corrected: see Section 6, rows 1-3 |

Valid: C-001, C-003, C-004 (after correction), C-005 (4 sources, all opened in full text in this run; records re-checked with `scripts/verify_citations.py` on `citations.json`: 14 matches, 0 mismatches). Every bibliographic field written from the records (pages, article numbers, author initials) was re-checked against Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | ξ = 35.44 nm, 36.66 nm | 35.44, 36.66 nm | ξ = [Φ0/(2π Hc2)]^½, Φ0 = 2.067e-15 Wb, Hc2 = 0.26194 T, 0.24481 T | yes |
| B-06 | Hp = 10.78 T | 10.78 T | 1.84 × 5.86 | yes |
| B-09 | λ ≈ 71 nm self-consistent, κ ≈ 2.0 | 70.7 nm, κ = 2.00 | iterate λ² = Φ0(ln(λ/ξ) + 0.5)/(4π Hc1), Hc1 = 0.039183 T, ξ = 35.43 nm | yes |
| B-09 | λ ≈ 81 nm at κ = 2.88 | 80.9 nm | λ² = Φ0(ln 2.88 + 0.5)/(4π × 0.039183) | yes |
| B-09 | λ = 101.9 nm needs Hc1 ≈ 247 Oe | 246.6 Oe | Hc1 = Φ0(ln 2.876 + 0.5)/(4π (1.019e-7)²) | yes |
| B-09 (defence) | no ln κ makes 101.9 nm consistent with Hc1 = 391.83 Oe and κ = 2.88 | needs ln κ + 0.5 = 2.47, κ ≈ 7.2 | 4π λ² Hc1/Φ0 | yes |
| B-08 | 1/(1−N) = 1.066, 1/(1+N) = 0.942, ≈12% apart | 1.0661, 0.9416 | N = 0.062 | yes |
| D-02 | θD(N = 6) ≈ 106 K, θD(N = 3) ≈ 84 K | 105.93 K, 84.08 K | θD = (12π⁴NR/5β)^⅓, β = 9.81e-3 J mol⁻¹ K⁻⁴ | yes |
| D-05, D-06 | McMillan λe-ph: 1.049 (106.11 K), 1.23 (84 K), 1.12 (95.2 K), 1.045 (106.65 K) | 1.049, 1.226, 1.124, 1.045 | Eq. 14, Tc = 5.69 K, μ* = 0.13 | yes |
| D-03 | N(EF) = 4.50 | 4.505 states/(eV f.u.) | 3γ/(π² kB² NA), γ = 10.62e-3 J mol⁻¹ K⁻² | yes |
| D-07 | 9R = 74.83 | 74.83 J mol⁻¹ K⁻¹ | 9 × 8.314 | yes |
| D-01 | Cn/T ≈ 416 at T² = 36; ≈ 1360 at T² = 98 | 416.4; 1357 | 10.62 + 9.81 T² + 0.04 T⁴ | yes |
| D-10 | α = 2.025 predicts jump ≈ 1.88 | 1.879 | 1.426 (2.025/1.764)² (Johnston Eq. 50) | yes |
| D-10 | measured 1.61 ↔ 2Δ0/kBTc ≈ 3.75 | 3.749 | 2 × 1.764 × (1.61/1.426)^½ | yes |
| D-10 | jump ratio ≈ 2.4 with γ ≈ 7.2; 2Δ0/kBTc ≈ 4.5 | 2.36; 4.54 | 17/7.2; 2 × 1.764 × (2.36/1.426)^½ | yes |
| D-10 | plotted fit curve tends to ≈ −7.2 mJ mol⁻¹ K⁻² | read from Fig. 7 at 250 dpi: ≈ −7.1 to −7.2 | graph reading | yes (graph reading; Medium confidence kept) |
| D-10 | curve areas balance with the −7.2 limit | negative ≈ −18, positive ≈ +17 mJ mol⁻¹ K⁻¹ | trapezoid on curve read at 0, 1.5, 2, 2.5, 3, 3.25, 3.5, 4, 4.5, 5, 5.5, 5.7 K | yes, roughly (labelled "my estimate") |
| D-09 | 17/10.62 ≈ 1.6 | 1.60 | graph reading of jump | yes |
| A-04 | RRR ≈ 58 from figure | 58.5 | 76/1.3 μΩ cm read from Fig. 2 | yes |
| A-05 | full shielding ≈ −0.10 emu/g at 10 Oe | −0.107 emu/g | 10/(4π × 0.938 × 7.9 g cm⁻³); density 7.9 assumed, stated as my estimate | yes |
| C (Check 1) | λ(0) = 70.7, 80.9, 130 nm → 2Δ0/kBTc ≈ 3.46, 3.65, 4.46 | 3.460, 3.653, 4.463 | synthetic ρs from Eqs. 8-9 (4.02), Δλ = λ0(ρs^−½ − 1) with λ0 = 101.9 nm, re-derived ρs with new λ0 and refitted | yes |
| C (Check 2) | free power law n ≈ 3.1, rms ≈ 0.4 Å; T² rms ≈ 1.9 Å; λ(0) = 70.7/80.9 nm → 3.33/3.52 | n = 3.06, 0.44 Å; 1.87 Å; 3.335, 3.517 | synthetic Eq. 10 data (3.82, 1019 Å) on 0.27-0.54, zeroed at first point; least squares | yes |
| E-05 | ℓ ≈ 1 μm, ξ0 ≈ 80 nm (free-electron Ef); ℓ ≈ 60 nm, ξ0 ≈ 400 nm (n ≈ 10²⁹ m⁻³) | 1.4 μm, 80 nm; 59 nm, 392 nm | kF from Ef or n; ℓ = ħkF/(n e² ρ0), ρ0 = 1.01 μΩ cm; ξ0 = 0.18 ħ vF/(kB Tc) | yes (order of magnitude) |

## 3. Quotations

All 48 claim texts in `claims.json` were compared programmatically with two text extractions of the PDF (alphanumeric-normalised match), and the nine that failed the automatic match because of Greek letters, superscripts and column breaks (A-09, B-08, C-02, D-01 to D-04, D-08, D-09) were compared by eye with the rendered pages 3, 4, 6 and 8. All are verbatim apart from typographic rendering of sub- and superscripts (e.g. "Tc^onset", "γn", "K2"). Locations were checked against the page images. Quotations from sources (C-001, C-003, C-004, C-005) were checked against the downloaded text.

## 4. Consistency

Verdicts, severities and confidences were compared across the six scrutiny files, the synthesis Appendix A and `claims.json`: no differences. Registry headline flags match `claims.json` (15 headline claims). One registry change made during Phase 3/7: B-02's headline flag was set to "no" (its extrapolated values are not in the abstract; the abstract's Hc2 sentence is covered by B-05 and B-06). This was a correction of the registry's flag on the merits, not a change made to satisfy the validator; the verdict (Partially Supported, Minor) was not changed. Blocked-by entries were reduced to cases where the dependency is the main reason (C-04 ← C-03, C-05 ← B-09, D-06 ← D-02); C-02, E-01 and F-05 fail for other reasons as well, so the entries were removed there.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-09 λGL(0) | A different but standard form of the Hc1 relation, or the uncorrected Hc1, was used. | yes: no form with the stated κ = 2.88 and Hc1 = 391.83 Oe gives 101.9 nm (needs κ ≈ 7.2, Section 2); the paper states neither alternative | none |
| C-02 | Eq. 10 is commonly fitted up to ≈ 0.5 Tc in the literature. | yes: [C-003] sets ≈ Tc/3 as the accepted limit; and the λ(0) dependence holds regardless of range | none |
| C-03 | n = 1 and n = 2 are the physically motivated nodal exponents; n ≈ 3 has no nodal meaning, so excluding T and T² is enough. | partly: the strongest reading already credits exclusion of line nodes and T²; but the abstract says "does not have any power law dependency", and [C-003] shows fully gapped states with pair breaking give power laws | none (verdict already Partially Supported) |
| C-04 | Three probes together give strong evidence, not Δλ alone. | yes: the multi-probe case is judged in E-03 (Partially Supported); C-04 is the statement drawn from Δλ only | none |
| C-05 | λ(0) uncertainty mainly shifts the gap, not the "fully gapped" shape. | yes: the verdict separates the two (consistent with a nodeless gap; gap ratio not robust) | none |
| D-06 | McMillan values of 1.0-1.25 all mean strong coupling, so the headline is unaffected. | yes: severity reflects only that the stated value is not established; E-02 treats coupling | none |
| D-10 | The curve below 1.9 K is an extrapolation and was not fitted; the jump may be reduced by broadening. | partly: the plotted curve is the model curve and must tend to −γn; the jump in Fig. 7 is sharp and the fit curve's own jump (≈ 17) matches neither α = 2.025 with γ = 10.62 (≈ 20) nor with γ = 7.2 (≈ 13.5) | answered with evidence (Section 2); verdict kept, confidence Medium because it rests on graph reading |
| E-01, E-02 | ΔC/γnTc = 1.61 and λe-ph ≈ 1 are conventional strong-coupling indicators. | yes: the review grants moderate-to-strong coupling as the narrower statement | none |
| E-03 | All four probes independently fit a single nodeless gap; that is the standard evidence. | yes: granted above 0.3 Tc; the full-gap test needs lower T ([C-003]) and model comparison | none |
| E-05 | Hc2 twice that of clean crystals shows the polycrystal is dirtier. | yes: noted in E-05; dirtier is not the dirty limit, which needs ℓ ≪ ξ0 | none |
| F-04 | Agreement of four single-gap fits argues against two distinct gaps. | yes: two weakly coupled gaps of similar size are not excluded ([C-001]: Hc2 fits insensitive to the couplings); no two-gap fit is shown | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 attributed to [C-004] a statement that Hc1-derived ρs is semi-quantitative; the source does not say this | statement now labelled as the review's judgement, no source | 03_scrutiny/group_C.md | C-01 | no |
| 2 | C-04 cited [C-004] "on the limits of λ(T) in fixing symmetry"; not found in the source | replaced with the [C-003] statement on pair-breaking power laws; C-004 removed from C-04's basis | 03_scrutiny/group_C.md, claims.json | C-04 | no |
| 3 | C-05 and C-07 attributed "intergranular effects" and "grain surfaces" wording to [C-004] | reworded to what the source says (granular samples analysed with a grain-size distribution; calibration by moving the sample in situ) | 03_scrutiny/group_C.md | C-05, C-07 | no |
| 4 | A-02 said [24] gives no polycrystal pattern; its Supporting Information does include one | corrected | 03_scrutiny/group_A.md | A-02 | no |
| 5 | Author initials of [29] written "N. I. Chen" | "I. N. Chen" per the record | citations.json | none | no |
| 6 | E-02 included elemental gap-ratio values from general knowledge, not from an opened source | sentence removed | 03_scrutiny/group_E.md | E-02 | no |
| 7 | B-02 headline flag (see Section 4) | set to "no" | 02_claims_registry.md, claims.json | B-02 | no |
| 8 | B-09 severity was Major, on the reasoning that type-II survives as a narrower form; but type-II is B-10's content, not a narrower form of the value claim. The validator flagged it; the change is made on the merits: the abstract's λGL(0) = 101.9 nm and κ = 2.88 do not stand on the paper's own inputs, and the value propagates into the headline TDO gap (C-05). The rubric makes a headline claim that does not stand Critical, with a checkable basis (Eq. 7, p. 5) | severity Critical; synthesis 3.1 now lists it | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-09 | severity only (Major → Critical); verdict unchanged |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (`grep C-004` in all phase files shows only uses that match the source text).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-002 (Lei et al., paper's [29]): the statement that its title calls In2Bi "conventional" (F-01, E-04); whether the paper's θD and λe-ph = 0.67 agree with it (D-02, D-05) is left open. No verdict rests on it.
- C-006 to C-014 (records only): record mismatches for [25], [26], [32] and the remarks that [12], [13], [34], [35], [37] look misplaced or loosely described (F-05, Section 4 of the synthesis). These rest on titles only.

Sub-agents used: none (no sub-agent tool in this session).
