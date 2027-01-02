# Phase 0: Extraction

## 1. Bibliographic header

- Title: the arXiv listing reads "…Mn3Sn Studied by Coherent Acoustic Phonon"; the PDF (main and supplement) reads "…Mn3Sn Revealed by Coherent Acoustic Phonon".
- Authors as printed: Yuchen Wang, Takuya Matsuda, Yuta Murotani, Hanyi Peng, Takumi Matsuo, Tomoya Higo, Satoru Nakatsuji, Ryusuke Matsunaga.
- Server: arXiv:2602.20686, version v2 (18 Jun 2026; v1 24 Feb 2026). Publicly available. 22 pages.
- Notices: the abstract page shows no correction or withdrawal notice; no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"We investigate the role of ultrafast strain on the electronic and optical responses in topological antiferromagnet Mn3Sn thin films using near-infrared femtosecond pump-probe spectroscopy. Coherent acoustic phonons are generated and exhibit remarkably large oscillations in differential transmission exceeding 1% in amplitude. Our quantitative analysis reveals that Mn3Sn possesses an unusually large near-infrared photoelastic coefficient, several times greater than those in conventional materials, indicating a remarkable sensitivity of the electronic states to lattice distortions. This work establishes a quantitative framework for understanding and utilizing strain-induced responses in Mn3Sn, paving a foundation for exploring coupled electron-phonon-magnon dynamics for ultrafast straintronics."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 14): spin structure; sample and pump-probe schematic.
- Fig. 2a (p. 15): ΔT/T, 20 nm No. 2, 0.12–2.97 mJ/cm², bi-exponential backgrounds.
- Fig. 2b: oscillation amplitude against fluence, seven samples (No. 2–8). At 2.97 mJ/cm², read ±0.02%: No. 4 (25 nm) 1.33; No. 2 (20 nm) 0.99; No. 3 (20 nm) 0.94; No. 5 (25 nm) 0.72; No. 6 (30 nm) 0.57; No. 7 (30 nm) 0.54; No. 8 (40 nm) 0.42. No. 4 exceeds 1% also at 2.56 (1.07%).
- Fig. 2c: traces for No. 1 (15 nm, 0.10 mJ/cm²), 2, 5, 7, 8 (2.56 mJ/cm²).
- Fig. 2d: frequency (THz), experiment 15–40 nm: 0.116, 0.092, 0.070, 0.058, 0.051 (±0.002); calculation 0.123, 0.095, 0.078, 0.067, 0.051. Damping rate (THz), experiment 0.127, 0.118, 0.088, 0.071, 0.054 (±0.004); calculation 0.122, 0.093, 0.075, 0.063, 0.046.
- Fig. 3a (p. 16): geometry sketch.
- Fig. 3b: calculated Δd/d, "25 nm"; first peak 3.1e-3 at 6.3 ps (2.97 mJ/cm²), background ≈1.8e-3; period ≈12.7 ps.
- Fig. 3c: temperature rise (≈200 K at the surface) and strain maps; film/substrate interface drawn near 28 nm, not 25 nm.
- Fig. 3d: strain profiles (offset) at 3, 6.3, 12.6, 18.9 ps; first-peak strain ≈0.35%.
- Fig. 4a (p. 17): global fits, 20 (No. 2), 25 (No. 5), 30 (No. 7), 40 nm (No. 8), 2.97 mJ/cm².
- Fig. 4b: ∂ñ/∂η: Mn3Sn 23.9 − 8.4i (1030 nm); GaAs ≈ −17 + 7.7i (410 nm); Cr ≈ 5.8 − 4.0i (830 nm); Ni ≈ 0.6 − 1.8i (830 nm); black phosphorus ≈ −0.2 + 4.0i (800 nm) (read ±0.5).
- Fig. 4c: amplitude against base temperature, 15 nm, 0.10 mJ/cm²: ≈0.025% at 15 K, 0.027% at 200 K, 0.037% at 250 K, 0.0385% at 300 K, 0.041% at 340–460 K.
- Eq. (1): damped cosine. Eq. (2): heat equation. Eq. (3): elastic wave equation with source −(βK/ρ)∂ΔT/∂z. Eq. (4) = (S13): ΔT/T from strain.
- Fig. S1 setup; Fig. S2 two-temperature model (295 K → ≈500 K at 3 mJ/cm²); Fig. S3 Δd/d for η = 0.1, 1, 10 mPa·s; Fig. S4 optics sketch.

## 4. Methods

- Samples (S1, p. 18): DC-sputtered polycrystalline films on 500 μm quartz, 3 nm AlOx cap, annealed 500 °C. Mn3.1Sn0.9 (SEM-EDX): No. 1 (15 nm), 2 (20), 5 (25), 7 (30). Mn2.98Sn1.02: No. 3 (20), 4 (25), 6 (30), 8 (40). Abstract and conclusion list no samples; main text says "15-40 nm-thick".
- Optics: 1030 nm, 160 fs, 3 kHz; pump spot 0.45 mm, probe 0.16 mm at 50 μJ/cm²; chopper 1.5 kHz, balanced detector, lock-in.
- Analysis: bi-exponential background; damped cosine fit; 1D heat and elastic equations; ρ = 7440 kg/m³, E ≈ 139 GPa, ν = 0.129, c_p = 431 J/(kg K), β = 3.8e-5 K⁻¹, K = 62 GPa, η = 1e-3 Pa s.
- Global fit of one complex coefficient to four samples, 1000 runs from perturbed initial guesses (S6).
- Not stated: optical constants ñ of Mn3Sn and the substrate index; absorptance and heat-source profile; substrate elastic and thermal parameters; thickness actually used in the calculation; role of the AlOx cap; how thickness was measured; uncertainties on thickness, fluence, frequency, damping; temperature-control details for Fig. 4c; how the "values for other materials" were taken.

## 5. Supplementary material

S1–S6 are appended to the PDF (pp. 18–22). Nothing referred to is missing.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. CAP oscillations in ΔT/T exceed 1% (abstract; Fig. 2). Tier 1.
2. Amplitude linear in fluence up to ≈3 mJ/cm² (summary; Fig. 2b). Tier 1.
3. The heat-driven CAP model quantitatively reproduces frequency and damping (p. 8). Tier 2.
4. ∂ñ/∂η ≈ 23.9(±1.2) − 8.4(±1.4)i (p. 10). Tier 2.
5. It is several times greater than in conventional materials (abstract). Tier 2.
6. This indicates remarkable sensitivity of the electronic states to lattice distortion (abstract). Tier 2.
7. The work establishes a quantitative framework (abstract, summary). Tier 2.

## 8. Open questions

- Q-1: Does f = v/2d with the stated d reproduce the calculated curve in Fig. 2d, or was another thickness used (interface at ≈28 nm, Fig. 3c)? (pp. 6, 15, 16)
- Q-2: Is β a linear or volumetric expansion coefficient, and does Eq. (3) use it correctly? (p. 7)
- Q-3: Does Eq. (4) include the change of optical path from the film's thickness change? (p. 9)
- Q-4: What does a ±1.2 spread over random initial guesses measure in a two-parameter linear fit? (p. 22)
- Q-5: Why do the two 25 nm films differ almost twofold in amplitude, and how does that affect one common coefficient? (p. 15)
- Q-6: Does a Mn3.1Sn0.9 film have a helical transition near 270 K? (p. 10)
- Q-7: Which optical constants entered Eq. (4)? (p. 9)
- Q-8: Is "exceeding 1% in the thinner sample" consistent with Fig. 2b, where only a 25 nm film exceeds 1%? (p. 5)
- Q-9: Where is the promised later discussion of the uncommon linearity? (p. 5)
- Q-10: Are C_e = 596 J m⁻³ K⁻¹ (units) and the ≈500 K of Fig. S2 consistent with the 468 K of the main text? (pp. 8, 19)
- Q-11: Does in-plane static strain switching apply to out-of-plane picosecond strain above T_N? (p. 8)
- Q-12: Fig. S3 legend spans 0.1–10 mPa s while the text says 10⁻⁴–10⁻³ Pa s. (pp. 19–20)
