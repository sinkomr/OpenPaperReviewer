# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Local Suppression of Superconductivity in Niobium Films by Focused Silicon Ion Implantation
- **Authors (as printed):** Rochelle Y. Qu, Shunsuke Nishimura, Max Pröpper, Joseph J. Barrera, Alexander Brooks, Joshua Vande Berg, Achim Nadzeyka, Aravind R. Sreeja, Jay C. LeFebvre, Roger K. Lake, Shane A. Cybart
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier and version:** arXiv:2610.15200v1, submitted 10 October 2026; 9 pages
- **Public:** yes
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2610.15200v1); no ancillary files listed.

## 2. Abstract (verbatim)

"Magnetic flux trapped in a superconducting circuit shifts the critical currents of nearby Josephson junctions and disturbs the operation of the circuit. The usual remedy is a moat etched through the ground plane to hold the flux away from the logic. We report direct write silicon ion implantation with a focused ion beam as a way to make moats without etching the film, by locally suppressing superconductivity in niobium (Nb). Single implanted lines were written across Nb electrodes in films of three thicknesses over two orders of magnitude in ion fluence, and the transition temperature, resistance, and critical current density of each line were measured. The transition temperature of the line falls with fluence while the surrounding Nb is unchanged, and the critical current density falls by about two orders of magnitude before the line becomes resistive at 4.2 K. The product of the critical current and the resistance of the lines follows a single power law in reduced temperature. This gives an estimate of the critical current of a line at any temperature from its transition temperature and resistance. A time dependent Ginzburg-Landau simulation indicates that an implanted region can capture and hold a vortex. From these results we suggest a starting ion energy and fluence for implanted moats in a 100 nm Nb ground plane at 4.2 K and estimate the equivalent broad beam fluence."

The listing abstract matches.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** chip micrograph and line geometry.
- **Table 1 (p. 3):** write parameters. Exp. 1: Si2+ 70 keV, 1.8 pA, ≈6 nm beam, single pass, line fluence 5e11–1e13 /cm, 200 nm film, 750 and 1000 nm electrodes. Exp. 2: 22 pA, ≈10–12 nm beam, repeated scans, 1e11–5e12 /cm, 50/100/200 nm films, 250–1000 nm electrodes.
- **Fig. 2 (p. 3):** trench depth (500 nm electrodes, 200 nm films) vs line and area fluence. Read ±2 nm: Exp. 1: 24, 25, 67, 87 nm at 5e11, 1e12, 5e12, 1e13; Exp. 2: 8, 16, 61 nm at 5e11, 1e12, 5e12.
- **Fig. 3 (p. 4):** AFM of the 61 nm trench.
- **Fig. 4 (p. 5):** R(T). (a) reference electrode, 2×30 µm, R ≈ 3.2 Ω above Tc, ≈15.3 Ω at 300 K. (b) Exp. 1, 750 nm: Tc(line) 8.8, 8.6, 5.3, 3.7 K; plateaus at 8.5 K ≈0.4, 0.6, 2.1, 3.5 Ω (±0.1). (c) Exp. 2, 100 nm film, 500 nm: plateaus at 8.5 K ≈1.6 (5e11), 3.4 (1e12), 14 Ω (5e12), ±0.3; the 1e11 curve has a shoulder near 8.7 K at ≈1 Ω.
- **Fig. 5 (p. 6):** (a) I-V at 2 K, 1000 nm, 1e13: switching +710/−790 µA; slope ≈1.4 Ω between 100 and 850 µA and ≈3.5 Ω above 880 µA. (b) Exp. 1 J_C(T): at 2.2 K, 1e13, ≈0.68 (750 nm) and 0.31 MA/cm² (1000 nm); at 8.3 K, 5e11, ≈0.10 and 0.026. (c) Exp. 2, 100 nm: 1e12 line at 4.0 K ≈0.42 (750) and 0.23 (1000), at 4.25 K 0.107 (1000), at 4.5 K 0.107 (750) and 0.051 (1000); 5e11 data only 5.5–6.5 K. Readings ±10 %.
- **Fig. 6 (p. 7):** one TDGL snapshot at 2000 τ0; circular weakened discs; vortex cores in two discs and at the notches.
- **Eq. (1) (p. 6):** I_C R = V0 (1 − T/Tc)^n; V0 = 6.0 mV, n = 1.39; scatter factor 1.9; 58 Exp. 2 points (100 and 200 nm).
- **Fig. 7 (p. 7):** I_C R vs T/Tc; Exp. 1 (200 nm) squares and Exp. 2 100 nm circles; Exp. 2 200 nm points omitted.

## 4. Methods

- Samples: 5×5 mm chips, Nb on SiO2/Si, MIT LL single-layer process, 40 four-terminal electrodes per chip (p. 2). Lists of films: abstract "three thicknesses"; methods "Experiment 1 used a 200 nm film"; "Experiment 2 used 50, 100, and 200 nm films"; conclusion "50, 100, and 200 nm thick ... in two write modes". Data shown: Exp. 1 200 nm (Figs. 2, 4b, 5a, 5b, 7), Exp. 2 100 nm (Figs. 4c, 5c, 7), Exp. 2 200 nm (Figs. 2, 3; transport in text and in the Eq. 1 fit only), 50 nm (text only).
- R(T): 2–300 K, 1 µA rms, 17.3 Hz; Tc = peak of dR/dT after 0.04 K Gaussian smoothing; bracketed from I-V where no R(T). For Fig. 7: Exp. 2 Tc = bracket midpoint; Exp. 1 Tc = zero of a linear fit of J_C(T).
- I_C: 10 µV (or 5σ) criterion, mean of polarities; J_C uses nominal cross section.
- R: Exp. 1, slope over highest 15 % of the I-V bias range; Exp. 2, low-bias R at 8.5 K.
- AFM: tapping, 8 nm tip, after transport.
- SRIM: static; 70 keV Si, energy sweep, 100 keV N.
- TDGL: 2D; ε = 0.667 in discs; η = 6.22/9.33; τ0 = 0.1005 ps.
- **Unstated:** Tc of unimplanted 50 and 100 nm films; J_C of any unimplanted electrode; uncertainties of T, fluence, beam current; number of lines per condition; TDGL code, geometry, ξ, λ, κ, applied field or current; bracket widths.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Focused Si implantation as a way to make moats without etching (abstract). Tier 2.
2. Line Tc falls with fluence, surrounding Nb unchanged (abstract, conclusion). Tier 1.
3. J_C falls about two orders of magnitude before the line is resistive at 4.2 K. Tier 2.
4. I_C R follows a single power law in T/Tc. Tier 2.
5. This estimates I_C at any temperature from Tc and R. Tier 2.
6. TDGL indicates an implanted region can trap a vortex. Tier 1.
7. Suggested energy and fluence for moats in 100 nm Nb at 4.2 K. Tier 2.
8. Estimated broad-beam equivalent fluence. Tier 2.

## 8. Open questions

- Q-1: Do Fig. 2(b) points collapse within the reading uncertainty? (p. 3)
- Q-2: Is the 30 MA/cm² film value measured on these films? (p. 5)
- Q-3: Do the J_C values quoted at 4.2 K match Fig. 5(c)? (p. 6)
- Q-4: Is the 30 % electrode spread consistent with Fig. 5(b)? (p. 6)
- Q-5: Does the 1e12 → 5e12 plateau rise by an order of magnitude in Fig. 4(c)? (p. 4)
- Q-6: Which Tc enters Fig. 7, and does Eq. (1) work with the R(T) Tc? (p. 6)
- Q-7: How sensitive is Exp. 1 R to the 15 % window? (p. 3)
- Q-8: Is the J_C of the recommended implant known at 4.2 K? (pp. 6–7)
- Q-9: What ion and energy per atom did ref. [29] use? (p. 7–8)
- Q-10: Can an undamaged layer remain at low fluence given the stated damage depth? (p. 4)
- Q-11: Are there uncertainties on any fitted or derived number?
- Q-12: Do the "same scale as Fig. 4" colour statements in Figs. 5 and 7 hold? (pp. 6–7)
