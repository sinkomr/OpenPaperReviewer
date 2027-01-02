# Phase 0: Extraction

## 1. Bibliographic header

- Title: Field-induced phase-matching in Josephson traveling wave parametric amplifiers
- Authors as printed: Daniil E. Bazulin, Simon Gandorfer, Niklas Bruckmoser, Kedar E. Honasoge, Leon Koch, Maria-Teresa Handschuh, Matthias Hirschbichler, Kirill Shulga, Achim Marx, Michael Haider, Stefan Filipp, Kirill G. Fedorov
- Server: arXiv, quant-ph. arXiv:2611.13084v1, submitted 9 Nov 2026 (PDF dated November 11, 2026). 15 pages, 8 figures. Publicly available.
- Landing page https://arxiv.org/abs/2611.13084v1 opened in this run: no correction, withdrawal or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim; the listing matches)

"Superconducting Josephson traveling wave parametric amplifiers (JTWPAs) enable broadband, quantum-limited amplification of weak microwave signals. JTWPAs are essential for the single-shot readout of superconducting qubits, broadband vacuum squeezing, or the generation of microwave cluster states. Phase-matching between signal and pump modes in such JTWPAs represents a major engineering challenge, which is typically solved by integrating resonators in a nonlinear medium in order to tailor electromagnetic dispersion relations and achieve a broadband, high-gain amplification. Here, we experimentally demonstrate a phase-matching approach using a homogeneous nonlinear medium based on Josephson elements by exploiting a magnetic field inhomogeneity. We show how the latter may lead to the sign reversal of the 3-wave mixing nonlinearity and stabilization of the parametric amplification. We envision this technique as a viable alternative to conventional phase-matching approaches."

## 3. Figures, tables, equations

- Fig. 1 (p.2): circuit, chip photo, SEM, c3 and c4 of one SNAIL (α = 0.12) against flux, setup.
- Eq. 1 (p.2): c3, c4.
- Fig. 2 (p.3): mean gain 4–8 GHz against flux (0–7 Φ0) and pump power (−76 to −64 dBm), (a) 4WM, 6 GHz pump, (b) 3WM, 12 GHz pump; (c,d) gain spectra at the starred points with multi-mode theory. Stars: (a) Φ ≈ 0.5 Φ0, −66.5 dBm; (b) Φ ≈ 6.2 Φ0, −69.5 dBm (±0.1 Φ0, ±0.3 dB). Dashed mean lines: (c) ≈ 12 dB, (d) ≈ 10.5 dB (±0.5). Narrow peaks reach ≈ 25–33 dB. (d) falls to ≈ 0 dB at 4 GHz and ≈ 2 dB at 8 GHz. In (a) a gain streak returns near Φ ≈ 6.2 Φ0 at −69 to −72 dBm.
- Fig. 3 (p.5): (a) Gaussian field map and meander; (b) field factor along the chain, 0.775 to 0.99; (c) phase at 4 GHz against flux, data and fit. Below Φ ≈ 4.5 the fit follows the data; above it they differ by up to roughly 5 rad (±1) at some fluxes.
- Eqs. 2–4 (pp.4–5): Gaussian profile; dispersion k = (ω/ω0)/√(1−ω²/ωJ²); total phase.
- Fig. 4 (p.6): transmission against signal frequency (4–13 GHz) and flux (0–10), pumps 10, 11, 12 GHz; (a) experiment at −71, −72, −74 dBm; (b) three-mode and (c) multi-mode model, both at −74 dBm. Threshold arrows in all nine panels end at Φ ≈ 2.0, 3.3, 5.9–6.0 Φ0 (±0.1).
- Fig. 5 (p.7): simulated c3(position, flux) and profiles at Φ = 1.74, 2.81, 6.29 Φ0. At 1.74 c3 is one sign from about index 55 to 855; at 2.81 from about 170 to 740; at 6.29 lobes are about 95–175 cells long (±20).
- Fig. 6 (p.11): noise setup. Caption: for high-frequency measurements the HEMT is replaced "with an LNF 6 GHz to 20 GHz amplifier and the room-temperature 4 GHz to 8 GHz amplifier with a BZT high-frequency amplifier having frequency range 6 GHz to 18 GHz".
- Fig. 7 (p.12): 2D PNCF fit, pump off, 4 GHz.
- Fig. 8 (p.13): added noise and gain at the two starred points. TWPA added noise 4WM ≈ 0.5–1.5 photons, about a dozen points at 0.50; 3WM ≈ 0.6–1.7; SQL line 0.5; system noise ≈ 3–20.
- Eqs. A1–A4 (pp.11–12), B1–B16 (pp.13–14), C1–C5 (pp.14–15).

## 4. Methods

- Sample: one JTWPA, 912 SNAILs, N = 3, α = 0.12, Nb ground plane and fishbone capacitors, double-mask Manhattan Al junctions, Al bandages. Every list of samples in the paper refers to this one device; all data are from it.
- Setups: Bluefors LD400 (VNA, pump source R&S SGS100A, initial characterization, insertion loss 0.5 dB via bypass switch); Oxford Triton (4–8 GHz, heatable attenuator, FPGA); Triton modified for 6–20 GHz.
- Coil: external NbTi coil above the holder; Al shield; 15 mK.
- Gain: S21 with and without pump; "normalized"; mean over 4–8 GHz.
- Noise: 2D PNCF, two-mode model, Callen–Welton, 65 µs pump-off and pump-on windows.
- Three-mode model: α = 0.12, Ic = 2.1 µA, CJ = 100 fF, CS = 45.3 fF, Cg = 100 fF, Z0 = 50 Ω, Qi = 200, κleak = 0.02, κnl = 0.9, pump −74 dBm, coil calibration "independently adjustable".
- Multi-mode model: Cg = 80 fF, tan δ = 0.0025, Ic and CJ "chosen such that the minimum SNAIL plasma frequency is approximately 18 GHz", pump −74 dBm.
- Not stated: how flux axis Φ is defined (peak, mean) and calibrated; how pump power at the JTWPA input was calibrated; normalization reference of "normalized transmission"; parameters used in the Fig. 3c fit and coherence lengths; the criterion for Φt; harmonic truncation (Np, Ns, ωmax) and Ic, CJ of the multi-mode model; coil field simulation; broadband (6–20 GHz) data; bounds or constraints in the noise fit; number of cool-downs.

## 5. Supplementary material

None supplied and none referred to (appendices are in the PDF).

## 6. Data and code availability

"Experimental datasets are available upon a reasonable request." No statement on code.

## 7. Headline claims

1. A phase-matching approach by field inhomogeneity in a homogeneous medium is demonstrated (abstract). Tier 2.
2. Inhomogeneity leads to sign reversal of c3 and stabilization of amplification (abstract). Tier 2.
3. No 3WM gain at low flux offsets; it emerges at large flux (Sect. III, VI). Tier 2.
4. The 3WM onset depends strongly on pump frequency (Sect. VI). Tier 2.
5. The field profile is inhomogeneous, Δ0 = 0.15, fitted from phase (Sect. IV). Tier 2.
6. A quasiclassical model quantitatively reproduces the observations (Sect. VI). Tier 2.
7. The technique is a viable alternative to conventional phase matching (abstract, Sect. VI). Tier 2.

## 8. Open questions

- Q-1: Is there any comparison, measured or simulated, with a homogeneous field? (p.6–9)
- Q-2: Do domain lengths in Fig. 5 match the coherence length that quasi-phase matching needs? (p.7–8)
- Q-3: Why do the Φt arrows in Fig. 4 (2.0, 3.3, 5.9) differ from 1.74, 2.81, 6.29 in Fig. 5? (p.6–7)
- Q-4: Where is the broadband data behind the 18 GHz cut-off, when the room-temperature amplifier ends at 18 GHz? (p.4, 11)
- Q-5: Why do the two models use different Cg and plasma frequencies? (p.13–15)
- Q-6: Is a third-order expansion valid at the stated pump power? (p.13)
- Q-7: How does the 0.5 dB insertion loss compare with the loss in the models? (p.11, 13–14)
- Q-8: Why do many 4WM noise points sit exactly at 0.5 photons? (p.13)
- Q-9: Are the coherence lengths 98, 70, 50 reproducible from the stated parameters? (p.8)
- Q-10: Is Φ on every axis the peak flux or the mean flux? (p.3–7)
- Q-11: Where is the coil field simulation behind "around 0.001"? (p.5)
- Q-12: Gain at 4WM returns near Φ ≈ 6.2, the flux of the 3WM star: is this a common working point effect? (p.3)

No text addressed to a reviewer or AI system was found.
