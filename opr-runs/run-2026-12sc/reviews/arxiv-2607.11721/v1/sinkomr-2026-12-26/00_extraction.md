# Phase 0: extraction

## 1. Bibliographic header

- Title: High-field Josephson effect enabled by a moiré Hofstadter spectrum
- Authors as printed: A. Díez-Carlón, M. Cárdenes Wuttig, N. Wei, D. Ivanov, P. Altpeter, P. Hakonen, K. Watanabe, T. Taniguchi, L. I. Glazman, D. K. Efetov
- Server: arXiv (cond-mat.mes-hall). Identifier arXiv:2607.11721, version v1 (13 Jul 2026). Public, CC BY 4.0.
- Notices: the abstract page (https://arxiv.org/abs/2607.11721v1) shows only v1; no withdrawal, correction or comment notice.

## 2. Abstract (verbatim)

"Magnetic fields generally suppress phase-coherent Josephson transport, limiting superconducting interferometry to relatively low fields. Here we show that moiré-engineered graphene Josephson junctions can overcome this constraint. Using ballistic graphene/hBN junctions, we establish phase-coherent Andreev transport through Fabry-Pérot oscillations and Fraunhofer interference that persist across both the primary Dirac cone and reconstructed moiré minibands. We then demonstrate phase-coherent Josephson interference up to 6 T in the fractal Hofstadter-butterfly regime, well beyond the range expected for conventional ballistic graphene junctions. Comparison with Hofstadter-spectrum calculations reveals that superconductivity survives where the moiré potential transforms Landau levels with quenched group velocity into dispersive magnetic Bloch bands with finite quasiparticle group velocity, enabling extended electron-hole Andreev trajectories across the junction. Our results show that Hofstadter minibands can stabilize phase-coherent superconductivity deep into the parameter domain conventionally associated with the quantum Hall regime, establishing a new platform for high-field superconducting interferometry."

The PDF prints "∼6 T" and "the reconstructed moiré minibands"; otherwise the two agree.

## 3. Figures, tables, equations

- Fig. 1 (p. 9): a device; b bands, θ=0.21°; c δR_N and δI_c oscillations, −1.8<n/n_s<−1.15 and −0.6<n/n_s<−0.1; d R_N (10 K), I_c (2 K), I_c ≈ 0 for n/n_s from about −1.1 to −0.95 (read ±0.05); e dV/dI map 2 K; f Landau fan; g Fraunhofer at n/n_s≈1.6, I_c(0) ≈ 1.0 ± 0.1 µA.
- Fig. 2 (p. 10): a R(n/n_s, B) with 2r_c=L curve (1.8 T at n/n_s=1, 2.8 T at 2.3); b dV/dI at n/n_s≈1.8: at 2.5, 3.2, 4.1, 5.7 T, zero-bias ≈0, ≈0, ≈10 Ω, ≈75 Ω, plateau ≈330 Ω at 5.7 T (read ±10 Ω); c interference near 4.3 T, I_c ≈ 12–20 nA, period ≈3 mT; d contours; e dV/dI(n) at 4.1 T.
- Fig. 3 (p. 11): a bands at Φ/Φ0=1/5; c <v²>/v_F² (theory) and 1/R at 5.3, 4.1, 3.6 T (6/29, 4/25, 5/36); d theory map, colour 0.1–0.5; e 1/R map, colour 0–20 mS; dashed line = measured maximum field, ≈6.1 T at n/n_s≈1.85.
- Fig. S1: MoRe T_c = 9.0 ± 0.1 K; H_c2 > 8 T.
- Fig. S2–S4: R_N, Landau fans, dV/dI for GH1–GH4.
- Fig. S5–S7: Fabry-Pérot extraction, N(n) fits, normal-state bias spectroscopy (GH1).
- Fig. S8: I_c(T) exponential fits; c δE vs 1/L (0.314, 0.265, 0.209, 0.197 meV at 1/L = 5, 3.33, 2, 1.67 µm⁻¹, read ±0.005) with a line of non-zero intercept (≈0.18 meV at 1/L=1 µm⁻¹); d I_cR_N vs L.
- Fig. S9, S10: low-field patterns and J_c(x); irregular patterns 8–52 mT.
- Fig. S11: interference at 2.5, 3.5, 4.5 T, two scans each, jumps marked (p. 30). Highest field: 4.5 T.
- Fig. S12, S13 (GH2): Fabry-Pérot; R map; dV/dI at 1.0, 3.0, 4.2 T (zero-bias ≈5, ≈35, ≈135 Ω of ≈370 Ω); interference near 3.5 T with colour scale 100–410 Ω.
- Fig. S14: R maps at 200 nA dc bias. Fig. S15: non-aligned graphene junction, L≈300 nm.
- Fig. S16–S22: calculations. Table S1 (p. 20): GH1–GH4, L = 0.20, 0.30, 0.50, 0.60 µm, W = 1.5 µm, θ = 0.21, 0.38, 0.27, 0.22°, ΔB = 2.2±0.3, 1.7±0.3 mT.
- Eqs. 1–4 (pp. 24–26): Fabry-Pérot; Eqs. 5–55: calculations.

## 4. Methods

- Samples: hBN/graphene/hBN aligned to one hBN, MoRe edge contacts. Abstract: "ballistic graphene/hBN junctions". Results: "we focus on device GH1", others "reproduced across multiple additional devices". SI: four devices GH1–GH4, plus one non-aligned control (L≈300 nm). High-field data: GH1, GH2. None at high field in GH3, GH4 (p. 33). Conclusion: "ballistic moiré graphene/hBN JJs".
- Measurement: dilution fridge, 100 mK base; lock-in at 17.777 Hz, 1 nA; series resistance 3447 Ω subtracted; field swept at 0.2 mT/s with three training sweeps (p. 19).
- Processing: I_c at 50% of R_N; Savitzky-Golay filter and fifth-degree polynomial background for Fabry-Pérot (p. 22–23).
- Calculation: Moon-Koshino model, 100 Landau levels, 50×50 k grid, p = 1–6, 205 fluxes, window η = 0.1 meV, v_F = 0.8×10⁶ m/s (pp. 42–48).
- Not stated: Savitzky-Golay window and order; how the maximum-field line and its band in Fig. 3d,e were extracted; how many cooldowns; how the δE fit range was chosen; high-field I_c criterion.

## 5. Supplementary material

Supplied in the same PDF (pp. 17–51). Some calculation panels (Figs. S16–S22) carry placeholder headers ("Figure A1" etc.). No ancillary files.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

Ids as assigned in Phase 2: moiré junctions overcome the field constraint (E-01, tier 3); Fabry-Pérot across Dirac cone and minibands (A-04, tier 2); interference up to ∼6 T (C-02, tier 3); superconductivity up to ∼6 T (C-01, tier 3); field limit of the semiclassical regime extended (E-03, tier 3); calculations correlate with superconducting regions (D-05, tier 2); superconductivity survives because of dispersive Hofstadter bands (D-06, tier 3).

## 8. Open questions

- Q-1: Is any interference pattern shown above 4.5 T? (abstract, p. 1; Fig. S11)
- Q-2: Is resistance zero at 5.7 T? (Fig. 2b)
- Q-3: Is Fraunhofer interference shown in the primary Dirac cone? (abstract; Figs. 1g, S9)
- Q-4: Does δE scale as 1/L, and what v_F does each point give? (Fig. S8c)
- Q-5: Does E_Th = Δ occur at v_H = 0.42 v_F? (p. 6)
- Q-6: Is I_Q = eΔ/h the single-mode limit? (p. 5)
- Q-7: Is the expected Fraunhofer I_c at 4.3 T ∼0.01 nA? (p. 5)
- Q-8: What separates bulk from edge Andreev states at high field? (p. 5)
- Q-9: Do references 13, 20, 21 show bulk Andreev states up to 2.5 T? (p. 2)
- Q-10: Is ±6×10¹² cm⁻² equal to n/n_s ∼ ±2.7 when n_s ≈ 2.5×10¹² cm⁻²? (p. 20)
- No text addressed to a reviewer or an AI system was found.
