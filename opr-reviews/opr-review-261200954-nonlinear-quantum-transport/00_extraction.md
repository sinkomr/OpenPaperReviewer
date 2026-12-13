# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Nonlinear Quantum Transport in a Ge/SiGe Two-Dimensional Hole Gas
- **Authors (as printed):** Yulei Zhang, Zhanning Wang, Jiankun Li, Zhenzhen Kong, Hongzhang Wang, Wendong Bian, Tianming Chang, Zhengshan Guo, Yongfeng Wang, Guilei Wang, Tian Pei
- **Affiliations (as printed):** Beijing Academy of Quantum Information Sciences; Center for Carbon-based Electronics and Key Laboratory for the Physics and Chemistry of Nanodevices, School of Electronics, Peking University; Instituto de Ciencia de Materiales de Madrid (ICMM)-CSIC; Beijing Superstring Academy of Memory Technology; Hefei National Laboratory
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2612.00954
- **Version reviewed:** v2 (submitted 3 Dec 2026; manuscript dated December 4, 2026). v1 was submitted 1 Dec 2026.
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.00954v2), opened in this run, shows no correction, expression of concern or withdrawal notice. Comments field: "10 pages, 4 figures in article". No ancillary files are listed.
- **Length:** 42-page PDF: main text pp. 1–9 (4 figures, 1 table, 65 references), Supplemental Material pp. 10–42 (sections S1–S10, Figs. S1–S14, Table S1, 18 references).

## 2. Abstract (verbatim)

"Nonlinear transport provides a means of probing physics inaccessible within linear transport. Here, we report both longitudinal and transverse second-order transport in a Ge/SiGe two-dimensional hole gas without an applied in-plane magnetic field. Under a perpendicular magnetic field (B), Landau-quantization-modulated second-order oscillations emerge. For transport along the [100] crystallographic direction, the longitudinal signal predominantly obeys even-in-B symmetry and the transverse signal follows odd-in-B symmetry, whereas an enhanced odd longitudinal component develops along the [110]-oriented channel. In the low-field range, the nonlinear oscillations exhibit an approximately π/2 phase shift relative to the linear Shubnikov-de Haas oscillations. Scaling analysis identifies long-range small-angle scattering from remote charged disorder as the dominant finite-field mechanism. A single-mirror model combining Rashba spin mixing and directional symmetry breaking accounts for the key observations. Rotation of the nonlinear conductivity tensor further explains the parity crossover observed for the [110] crystal direction. These results advance the understanding of nonlinear quantum transport in hole systems and provide a route toward second-order spintronic device design."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | pp. 1–2 | Motivation: disorder, strain and SOI in Ge hole devices; prior nonlinear Hall and nonlinear SdH work [26–47]; question of device-induced symmetry breaking. |
| II.A Measurement setup | p. 2 | Heterostructure (11 nm Ge QW, 34 nm Si0.2Ge0.8 top barrier), Hall bars along [100] and [110], 17.77 Hz harmonic detection, top gate. |
| II.B [100] nonlinear response | pp. 2–3 | Linear SdH/Hall, p, µ, Dingle ratio; second-order Rxxx, Ryxx oscillations and parities; ν = 8/3 feature; quadratic current scaling; B = 0 behaviour; pointer to controls (S3, S4). |
| II.C [110] nonlinear oscillation | pp. 3–4 | Parity crossover of Vxxx along [110]; Vyxx stays odd. |
| III.A Scaling-law analysis | p. 4 | Eqs. (1)–(2): E2ω/Ex² = a σ² + b σ + c, with mechanism assignment of a, b, c. |
| III.B Mechanism | pp. 4–7 | Fig. 3 temperature scaling at finite B; remote-impurity skew scattering; single-mirror Hamiltonian Eq. (3), Table I; role of λkyσz, RSOI, Zeeman; Fig. 4 simulation; B = 0 discussion. |
| III.C Phase shift | p. 7 | π/2 phase shift and its interpretation via energy derivative and spin texture. |
| III.D Angular dependence | pp. 7–8 | Tensor rotation for [110]; voltage-ratio analysis (5.7 expected vs 0.35 measured). |
| IV. Conclusion | p. 8 | Summary of claims, including ν = 8/3, orientation dependence, skew scattering, Zeeman linear growth, significance for hole-spin qubits. |
| Supplemental S1 | SM pp. 4 | Growth (RPCVD), AFM (rms 1.8 nm, cross-hatch along ⟨110⟩), device fabrication (Al ohmics, 50 nm Al2O3, Ti/Au gate). |
| S2 | SM pp. 4–6 | PPMS at 1.7 K; source and lock-ins; p, µ from Hall; mobility-density power law α ≈ 1.52; τt, τq, Dingle ratio, impurity distance d = 35.2 nm. |
| S3 | SM p. 6 | Hall-bar reversal; contact-configuration comparison. |
| S4 | SM pp. 6–7 | Contact I–V; lock-in phase (signal in Y); thermoelectric estimate; frequency dependence. |
| S5 | SM pp. 7–8 | Temperature dependence 1.7–6.4 K at six fields (Figs. S10–S12). |
| S6 | SM pp. 8–11 | Quantum kinetic theory of finite-field second-order transport (formal; no numerical results shown beyond Fig. 4). |
| S7 | SM pp. 11–12 | Symmetry analysis; Table S1 of eight switching configurations; mirror My parity rules. |
| S8 | SM p. 13 | Microscopic origin of λ (strain gradients, lateral potential); λ = 1 meV nm adopted. |
| S9 | SM pp. 13–15 | Zero-field data 1.7–15 K (Fig. S14) and theory (QMD, BCD vanish; clean response vanishes as ω→0). |
| S10 | SM pp. 15–17 | Tensor rotation to [110] basis, Eqs. (S43)–(S49); digitized voltage ratios. |

## 4. Figures, tables and numbered equations

| Item | What it shows | Part of argument relying on it |
|---|---|---|
| Fig. 1(a) | Device and wiring schematic | Measurement geometry |
| Fig. 1(b) | ρxx and normalized Rxy vs B, −6 to 6 T, 1.7 K; p = 1.54×10¹¹ cm⁻², µ = 68.8×10⁴ cm²/Vs | Linear characterization; phase reference |
| Fig. 1(c,d) | R2ω_xxx and R2ω_yxx vs B (×10⁸ Ω/A), insets at |B| < 1.4 T; arrows mark ν = 8/3 feature (≈ ±2.3 T); dashed lines at ≈1.6, 1.85, 2.1 T | Parity (even/odd), π/2 phase shift, ν = 8/3 claim |
| Fig. 1(e,f) | V2ω vs Iω at fixed fields (1.11–3.64 T); insets at B = 0 | Quadratic scaling; B = 0 behaviour |
| Fig. 2(a,b) | [110] device: V2ω_xxx and V2ω_yxx vs B (µV), −3 to 3 T; current not stated | Parity crossover; voltage ratio analysis |
| Fig. 3(a,b) | E2ω vs Ex² at B = 2.25 T, several temperatures | Quadratic field scaling at each T |
| Fig. 3(c,d) | E2ω/Ex² and σxx vs T (1.7–6.4 K) at 2.25 T | Temperature dependence |
| Fig. 3(e,f) | E2ω/Ex² vs σxx² at six fields 1.11–2.75 T | Scaling-law (skew scattering) claim |
| Fig. 3(g,h) | |slope| of (e,f) vs B | "linear in B" and Zeeman claim |
| Fig. 4(a,b) | Simulated R2ω_xxx, R2ω_yxx vs B for λ ≠ 0 and finite RSOI | Model "accounts for key observations" |
| Table I | α1, λ = 1.5, 1 meV nm; α2, α3 = 190, 24 meV nm³; τq, τt = 0.53, 25.5 ps; tQW, tb = 11, 34 nm | Model parameters |
| Eq. (1) | j2ω = Σ χijk Ej Ek | Definition |
| Eq. (2) | E2ω/Ex² = χ/σxx = a σxx² + b σxx + c | Mechanism assignment |
| Eq. (3) | Single-mirror heavy-hole Hamiltonian with Rashba terms, λkyσz and Zeeman | Model |
| Figs. S1–S2 | AFM, fabrication flow, micrograph | Sample |
| Fig. S3 | ρxx vs 1/B | Single carrier |
| Fig. S4 | µ vs p (log), power-law fit 1.0–2.2×10¹¹ cm⁻² | α = 1.52 |
| Fig. S5 | V2ω vs I² for two reversed injection geometries | Reversal sign change |
| Fig. S6 | 8-contact device; V2ω_xxx for pairs 1–5, 2–6, 5–1, 6–2; V2ω_yxx for 3–4, 5–6, 4–3, 6–5, −3 to 3 T | Contact-configuration independence |
| Fig. S7 | Quasi-DC I–V between terminal pairs, 0–1 mV only; I–V 1–5 at several B | Contact linearity |
| Fig. S8 | Lock-in X and Y of V2ω vs B | Phase assignment |
| Fig. S9 | V2ω vs I² at 3.77–777 Hz, B = 1.94 and 2.25 T | Frequency independence |
| Figs. S10–S12 | E2ω vs Ex² at six fields vs T; σxx vs T | Scaling inputs |
| Fig. S13 | Band dispersion and spin texture | Model illustration |
| Fig. S14 | B = 0: E2ω vs Ex², 1.7–15 K; coefficients vs T | Zero-field T independence |
| Table S1 | Allowed χ for eight on/off combinations of λ, cubic RSOI, Vdis | Indispensability argument |
| Eqs. (S1)–(S7) | Even/odd decomposition; p, µ, Dingle, kF, d | Linear characterization |
| Eqs. (S8)–(S25) | Kinetic theory | Model basis |
| Eqs. (S26)–(S31) | Symmetry zeros and parities | Model basis |
| Eqs. (S32)–(S33) | λ from strain and lateral potential | Origin of λ |
| Eqs. (S43)–(S49) | Rotated tensor expressions for [110] | Parity crossover and ratio analysis |

## 5. Methods summary

- **Samples.** Si0.2Ge0.8/Ge heterostructure grown by RPCVD on 8-inch Si(001): 1.7 µm Ge virtual substrate, graded Si1−xGex buffer, 350 nm Si0.2Ge0.8, 11 nm strained Ge QW, 34 nm Si0.2Ge0.8 top barrier, 2 nm Si cap (S1.A). AFM rms 1.8 nm, cross-hatch along ⟨110⟩ (S1.B).
- **Devices.** Hall bars along [100] and [110], mesa by RIE, Al ohmics (90 nm, 320 °C anneal), 50 nm ALD Al2O3, Ti/Au top gate (S1.C). Channel length between probes L = 200 µm, width W = 35 µm (Sec. III.A). "All Hall bars adopt identical channel width and aspect ratio" (Sec. II.A). Number of devices fabricated and measured is not stated; which device produced which figure is not stated (Fig. S6 uses an "eight-contact Hall bar" whose orientation is not stated).
- **Measurements.** PPMS at 1.7 K (base); temperature series 1.7–6.4 K (finite B) and 1.7–15 K (B = 0). Sinusoidal voltage excitation at 17.77 Hz from an NF LI5650 (described as "source meter"); SR830 lock-ins detect ω and 2ω simultaneously; Keithley 2400 for gate and leakage (S2.A). How the current was measured or set (series resistor, current monitor) is not stated; drive grounding (single-ended or differential) is not stated. Lock-in time constants, sweep rates, sweep directions and gains are not stated. Currents up to ~900 nA at B = 0 and ~70–170 nA at finite B (Fig. 1e,f).
- **Gate voltage / density.** Data at "a constant gate voltage Vg" (value not stated); p = 1.54×10¹¹ cm⁻² from Hall slope within ±0.2 T; µ from S_H/ρxx(0). Mobility-density dependence measured over a gate range (Fig. S4); gate voltages not given.
- **Analysis.** Even/odd decomposition (S1–S2) for linear data; second-order data parity assessed by inspection; Dingle analysis by Eq. (S5) after "subtracting a smooth magnetoresistance background" (fit not shown); m* = 0.065 m0 assumed (source not stated); scaling of E2ω/Ex² against σxx² at six fields; slopes plotted vs B; RMS voltage ratio from "digitization of Fig. 2". No uncertainties are given for any extracted quantity.
- **Theory.** Phenomenological single-mirror heavy-hole Hamiltonian with α1, α2, α3, λ, gz; LL-basis quantum kinetic calculation (S6) for Fig. 4. The value of gz is not given; how α1–α3 were chosen is not stated; λ = 1 meV nm "adopted" (S8). The supplement keeps only α3(SI) = α2(main) and λ and neglects α1 and α3(main) (S9.B), while Fig. 4 caption says "finite RSOI".

## 6. Supplementary material

Supplied: the Supplemental Material is appended to the PDF (S1–S10, Figs. S1–S14, Table S1). All items referred to in the main text (S1–S10) are present. Not supplied: raw data, analysis code, simulation code; no ancillary files on arXiv.

## 7. Data and code availability

No data-availability or code-availability statement appears in the paper.

## 8. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Longitudinal and transverse second-order transport with Landau-quantization-modulated oscillations, without in-plane field | Abstract; Fig. 1(c,d) | 2 |
| H2 | [100]: longitudinal even-in-B, transverse odd-in-B | Abstract; Fig. 1(c,d) | 2 |
| H3 | [110]: enhanced odd longitudinal component / parity crossover | Abstract; Fig. 2 | 2 |
| H4 | ≈ π/2 phase shift relative to linear SdH at low field | Abstract; Fig. 1(b–d) | 2 |
| H5 | Scaling analysis identifies skew scattering from remote charged disorder as dominant finite-field mechanism | Abstract; Fig. 3; Sec. III.B | 2 |
| H6 | Single-mirror model (Rashba + λkyσz) accounts for key observations | Abstract; Eq. (3); Fig. 4 | 2 |
| H7 | Rotation of the nonlinear tensor explains [110] parity crossover | Abstract; Sec. III.D; S10 | 2 |
| H8 | Nonlinear response governed by in-plane symmetry (linear transport lacks crystallographic fingerprint) | Conclusion | 2 |
| H9 | Harmonic nonlinear transport is a symmetry-resolved probe of the device electrostatic environment, linked to remote disorder limiting qubit noise | Conclusion | 2 |

## 9. Open questions

- Q-1. How many devices of each orientation were measured, and which device produced Figs. 1, 2, 3, S5–S9, S14? Are the [100] and [110] devices from the same chip and fabrication run?
- Q-2. Is linear magnetotransport for the [110] device shown anywhere? The claim that linear SdH and Hall data show no orientation-sensitive behaviour (Sec. II.C; Conclusion) has no figure behind it.
- Q-3. Fig. 3(e,f): within each field the data are linear in σxx² but extrapolate to large non-zero intercepts (e.g. B = 1.11 T: ≈0 at σxx² ≈ 0.8 mS², ≈2×10⁴ µm/V at 1.6 mS²). How does this square with "bixx and cixx in Eq. (2) are nearly zero" (p. 6)?
- Q-4. At B = 2.25 T, µB ≈ 155, so classically σxx ∝ 1/τ, and in the SdH regime the temperature dependence of σxx over 1.7–6.4 K is dominated by thermal damping of Landau levels. Does a zero-field scaling law derived for σ ∝ τ (Eq. 2, [62–64]) apply?
- Q-5. The device has a metallic top gate over 50 nm Al2O3. Gate-capacitive modulation of carrier density by the drive and Hall potentials produces V ∝ I² responses in the quantum Hall regime of gated 2DEGs [46], with derivative-like (∂/∂n) field dependence. Was this mechanism estimated or tested (e.g. dependence on gate capacitance, drive grounding, ungated reference device)?
- Q-6. The ν = 8/3 feature (Fig. 1c arrows, ≈ ±2.3 T): what independent evidence identifies it as a fractional quantum Hall state at 1.7 K (temperature dependence, ρxx minimum, Rxy plateau)?
- Q-7. The ΔT of 0.1–1 mK used to bound thermoelectric voltages is attributed to SM ref. [1]; is this value found there, and how was ΔT across the Hall bar estimated?
- Q-8. Contact linearity (Fig. S7) is shown only for positive bias 0–1 mV on a linear scale; a second-harmonic signal of order 10⁻³ of the first harmonic would not be visible. Was dV/dI vs I, or the I–V at both polarities, measured? Was a 2ω component of the drive current measured, given voltage-source excitation?
- Q-9. The second-order data in Fig. S6(b) show a sharp ≈2 µV peak in V2ω_xxx at B = 0, while Fig. 1(c) shows R2ω_xxx close to zero at B = 0. Are these different devices or conditions? What current was used in Figs. 2 and S6?
- Q-10. How were the Table I parameters (α1, α2, α3, λ, gz) obtained (fitted, adopted, literature)? What was varied to produce Fig. 4, labelled "Fitting oscillations"? The supplement neglects α1 and the main-text α3 (S9.B).
- Q-11. The model places the symmetry breaking (λkYσz, broken Mx) along the crystal [100] axis in both devices (S10). Its proposed origins are strain gradients near cross-hatch features, which run along ⟨110⟩ (S1.B), and lateral electrostatic gradients of the device. What selects the crystal [100] axis in the [110]-oriented device?
- Q-12. Fig. 3(g,h): the slope magnitudes rise roughly linearly but extrapolate to zero near B ≈ 0.8 T rather than at B = 0. Is a Zeeman-proportional growth consistent with this offset? No uncertainties are given.
- Q-13. No uncertainties are given for p, µ, τq, α, d, the slopes, the RMS ratio or the phase shift; how large are they?
- Q-14. The Joule-power estimate uses P = Iω²R for a peak amplitude (time average would be Iω²R/2) and Rxx = 9136 Ω (1600 × 200/35 = 9143 Ω). Minor.
- Q-15. Sec. III.B states "including the structures" (p. 6, theory paragraph) with an apparently missing word; main text α3 and supplement α3 denote different terms. Cosmetic.
- Q-16. Field parities depend on accurate ±B: was the remanent field of the PPMS magnet accounted for, and were both sweep directions recorded?
- No text addressed to reviewers or AI systems was found in the paper.

## 10. Summary

The paper measures second-harmonic (2ω) voltages in gated Ge/SiGe hole-gas Hall bars at 1.7 K under a perpendicular field. Along [100] the longitudinal second-order signal is mostly even in field and the transverse one odd; both oscillate with Landau filling, roughly a quarter period out of step with the ordinary Shubnikov–de Haas oscillations. Along [110] the longitudinal signal turns from even to mostly odd as oscillations appear. From how the signals and the conductivity change with temperature, the authors conclude that skew scattering off remote charged impurities dominates. A model with Rashba spin–orbit coupling plus an added directional symmetry-breaking term reproduces the field parities, and a rotated tensor accommodates the [110] behaviour. They also report a ν = 8/3 fractional feature visible only in the second-order signal, and propose the technique as a probe of device electrostatics relevant to hole-spin qubits.
