# Phase 0: Extraction

## 1. Bibliographic header

- Title: Observation of room temperature intrinsic nonlinear thermoelectric effects in low-dimensional semimetals
- Authors as printed: Kurea Nakagawa, Krishnaraajan Sundararajan, Cédric A. Cordero-Silis, Bart J. van Wees, Marcos H.D. Guimarães
- Server: arXiv (cond-mat.mes-hall); identifier arXiv:2607.21808; version v1 (23 Jul 2026), 37 pages including the Supporting Information
- Public: yes (CC BY 4.0 on the listing)
- Notices: the abstract page (https://arxiv.org/abs/2607.21808v1), read through a fetch sub-agent, shows v1 only, no withdrawal or correction notice, no journal reference, no ancillary files.

## 2. Abstract (verbatim from the PDF; the listing was returned paraphrased by the fetch tool, so it was not compared word for word)

"Nonreciprocal control of thermoelectric responses offers a promising strategy for next-generation thermal-management and energy-conversion. While nonlinear electrical transport has recently emerged as an intrinsic property of low-symmetry quantum materials, their thermoelectric counterparts have not been demonstrated. Here, exploiting harmonic detection with gradient-reversal techniques, we report intrinsic nonlinear thermoelectric responses up to room temperature in the low-symmetry type-II Weyl semimetals Td-WTe2 and TaIrTe4 in the absence of magnetic fields or magnetic materials. We resolve all symmetry-allowed components of the second-order thermoelectric tensor, including the nonlinear Seebeck, nonlinear Nernst, and nonlinear mixed-directional thermoelectric effects and demonstrate that both Berry-curvature-related and scattering-induced contributions govern the different nonlinear thermoelectric responses. Our results show that nonlinear thermoelectricity arises intrinsically from reduced crystal symmetry and that engineering effects related to scattering in these materials provides a versatile platform for exploring higher-order heat-to-charge current conversion beyond the linear response."

## 3. Figures, tables, equations

| Item | Page | Shows | Values used (reading uncertainty) |
|---|---|---|---|
| Eqs. 1-3 | 3 | linear and second-order tensors; 4ω response | three allowed second-order components |
| Fig. 1e-g | 2 | WTe2 2ω field vs gradient, 35 K | 1e: 0.46 V/m at 0.4 K/µm |
| Fig. 1h-j | 2 | WTe2 symmetrized 4ω field vs gradient squared, 35 K | dashed-line slopes, mV/m per (K/µm)²: NLS 57±5, NLMT 8.2±0.8, NLN 1.85±0.15 |
| Fig. 2e-g | 4 | TaIrTe4 symmetrized 4ω field, 292.5 K | slopes, same units: NLS 3.0±0.2, NLMT 4.9±0.3, NLN 8.4±0.8 |
| Fig. 3a | 5 | WTe2 coefficients vs T, 5-250 K, inset S vs σ² | at 35 K (10⁻⁶ µV K⁻² cm, ±0.1): NLS 2.7, NLMT 0.0, NLN 0.4. NLS 4.25 at 10 K, 0.35 at 250 K |
| Fig. 3b | 5 | TaIrTe4 coefficients, 15-292.5 K, inset | at 292.5 K: NLS 0.85, NLMT -0.28, NLN -0.47. NLS inset intercept ≈ 0.35±0.2, negative slope |
| Fig. S2, S3, S5 | 14, 16 | linear Seebeck and Nernst | TaIrTe4 S_bb maximum near 150-175 K |
| Fig. S4 | 15 | WTe2 Hall-bar resistivity | ρ_bb 0.37 mΩ cm at 15 K |
| Fig. S6 | 18 | TaIrTe4 NLS heater swap, 292.5 K | 2ω: +360 µV at 2.45 mA (H1), -345 µV at 2.30 mA (H2); antisymmetrized 4ω 8.65 µV and symmetrized 0.205 µV at 11.7 (K/µm)² |
| Fig. S7 | 20 | TaIrTe4 NLN heater swap, 292.5 K | 2ω positive for both heaters (17 µV at 2.17 mA; 12.7 µV at 2.52 mA); 4ω positive for both (0.61, 0.67 µV) |
| Fig. S8 | 22 | WTe2 Hall-bar 4ω, three configurations | sign follows longitudinal gradient |
| Fig. S9 | 23 | antisymmetrized 4ω and estimates, WTe2 | at 10 K measured ≈ -0.68, estimate ≈ -2.1 (axis units) |
| Fig. S10, S11 | 24, 25 | symmetry-forbidden tests, 45 K | abb residual within ±0.04 µV vs 0.15 µV for baa; bab shows 0.85 µV |
| Fig. S12-S15 | 26-28 | odd harmonics, frequency, dc offset | S13 4ω at I⁴≈3.2×10⁻⁷: 0.29, 0.29, 0.37 µV at 7.8, 11.1, 17.8 Hz; S15 V4 2.1 µV, V6 -0.044 µV at 7 mA |
| Fig. S16 | 29 | nonlinear Hall effect | falls monotonically with T from 15 K |
| Fig. S17 | 30 | alternative scalings; σ of TaIrTe4 from SI ref. 9 | σ_bb 360-2900 S/cm |
| Fig. S18-S21 | 32-36 | thermal simulations | heater rise at 0.75 mA: 38 K (5 K base), 9.5 K (300 K) |
| Table S1 | 13 | offsets ≤3°, thicknesses 7.4-32.6 nm | |

## 4. Methods

- Samples (Table S1, p. 13): WTe2 NLN, NLS, NLMT, two "forbidden" devices, anisotropy device(s), Hall bar; TaIrTe4 NLN, NLS, NLMT. One device per configuration. Abstract and conclusions name only "WTe2" and "TaIrTe4".
- Fabrication (pp. 6-7): HQ Graphene crystals, exfoliation in N2, fused silica (some Si/SiO2), Pt heaters ~40 nm, Ti/Au contacts, PMMA cap.
- Measurement (p. 7, SI II): ac heater current at 17.777 Hz, SR830 / AMETEK 7270 lock-ins, 2ω linear, 4ω nonlinear; two heaters; normalization by 2ω then symmetrization (p. 19).
- Temperature gradient: COMSOL, flake omitted, heater temperature from resistance thermometry (pp. 31-33).
- Orientation: polarized Raman.
- Not stated: current range and fit window behind each Fig. 3 point; flake channel lengths; number of sweeps; how Fig. 3 error bars were obtained; uncertainty of the simulated gradient; sample (not base) temperature at the currents used.

## 5. Supplementary material

Supporting Information Sections I-XII are in the PDF (supplied). No item referred to is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Intrinsic nonlinear thermoelectric responses up to room temperature in WTe2 and TaIrTe4 (title, abstract): tier 3.
2. All symmetry-allowed components resolved (abstract, p. 5): tier 3.
3. TaIrTe4 responses in all three geometries up to room temperature (p. 4-5): tier 3.
4. Berry-curvature-related and scattering contributions both govern the responses (abstract): tier 3.
5. Nonlinear thermoelectricity arises intrinsically from reduced crystal symmetry (abstract, conclusions): tier 2.

## 8. Open questions

- Q-1 (pp. 2, 4, 5): Do the slopes in Figs. 1-2 and the coefficients in Fig. 3 follow from one conversion factor?
- Q-2 (p. 18): Is the 2.4% symmetrized remainder larger than what unequal flake heating by the two heaters would leave?
- Q-3 (p. 20): Why does the TaIrTe4 NLN 2ω signal not reverse with the heater if it is a transverse Seebeck voltage?
- Q-4 (p. 27): Why is the 4ω signal larger at 17.777 Hz?
- Q-5 (p. 9): Is the statement on bulk-symmetry selection rules correct?
- Q-6 (p. 10): Is the Berry-dipole constraint S_baa = -S_aab correct?
- Q-7 (p. 30): Which sample gave the TaIrTe4 conductivity?
- Q-8 (p. 31): Is the exclusion of a linear-in-σ term supported by the cited theory?
- Q-9 (p. 2-3): The text calls the NLN panel Fig. 1i and the NLMT panel Fig. 1j; the figure has them the other way round.
- Q-10 (p. 28): Is the sixth-order leakage 4% as stated?

No text addressed to a reviewer or AI system was seen.
