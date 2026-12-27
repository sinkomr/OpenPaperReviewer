# Phase 0: Extraction

## 1. Bibliographic header

- Title: Anomalous temperature dependence of the band gap in TiNCl
- Authors as printed: Masaru Oda, Taisei Ukon, Yuma Mori, Kazuma Nakamura, Masashi Tanaka, Hisao Kondo, Aishi Yamamoto
- Venue: arXiv preprint, cond-mat.mtrl-sci
- Identifier: arXiv:2611.20499, version v1 (submitted 16 Nov 2026; PDF dated 17 Nov 2026), 9 pages, 7 figures
- Publicly available: yes (https://arxiv.org/abs/2611.20499v1)
- Notices on the landing page (opened 2026-12-19): none found. The listing shows no correction, withdrawal or comment other than "9 pages, 7 figures. Supplemental Material is available as an ancillary file". Ancillary file: `TiNCl_SM.pdf` (6 pages), obtained from https://arxiv.org/src/2611.20499v1/anc/TiNCl_SM.pdf and read in full.
- Page numbers below are those of the arXiv PDF (main text pp. 1-9) or the supplement (S1-S6).

## 2. Abstract (verbatim, from the paper)

"We report an unusual nonmonotonic temperature dependence of the optical band gap in the layered nitride halide TiNCl, revealed by temperature-dependent photoluminescence (PL) and diffuse reflectance spectroscopy. The band gap, determined from the PL spectra, decreases with increasing temperature at low temperatures, reaches a minimum near 50 K, and then increases at higher temperatures. This behavior contrasts with the monotonic decrease typically observed in conventional semiconductors. The observed temperature dependence is well reproduced by a Bose-Einstein oscillator model with two characteristic phonon energies of approximately 8.9 meV and 1.2 meV. From temperature-dependent x-ray diffraction measurements and first-principles calculations using the experimental lattice parameters, we find that the contribution of thermal expansion is negligibly small compared with the observed band-gap variation. Furthermore, first-principles phonon calculations for the optimized crystal structure reveal peaks in the phonon density of states near these two characteristic energies. These results suggest that electron-phonon interactions play an important role in the anomalous temperature dependence of the optical band gap in TiNCl, with low- and higher-energy phonons contributing to the low-temperature decrease and the higher-temperature increase, respectively."

The arXiv listing abstract is the same text apart from typography ("Based on ... we found", "revealed" for "reveal" in the listing, plain hyphens); no substantive difference.

## 3. Figures, tables and equations

Values read off plots were measured on 300 dpi crops of the PDF page; reading uncertainty is stated with each.

**Fig. 1 (p. 2)** PL spectra of a TiNCl pellet.
- (a) Raw PL, 6-300 K. Single emission band; peak at ~1.273 eV at 6 K, intensity falls steeply with T (the 300 K spectrum is a small fraction of the 6 K peak, a few percent by eye). Inset: crystal structure (N, Ti, Cl; axes a, b, c).
- (b) Normalized spectra at 6, 30, 50, 100, 200, 300 K. Peak moves from ~1.273 eV (6 K) to ~1.32 eV (300 K), read ± 0.005 eV; width increases strongly with T; low-energy side (1.20-1.25 eV) is the same noisy tail at all T.
- (c) 6-100 K expanded (1.255-1.290 eV). Two vertical guide lines: dashed (6 K) at ~1.2735 eV and dash-dotted (30-35 K) at ~1.2722 eV, read ± 0.0005 eV, i.e. a peak shift of ~1.3 meV. The peak is broad and flat-topped (width ~15 meV) and visibly noisy. The caption calls the lines "guides to the eye". Curves shown: 6, 14, 18, 30, 35, 40, 50, 100 K.

**Fig. 2 (p. 3)** PL fit and Kubelka-Munk F(R) at 6 K (a) and 300 K (b).
- Model curve (black) from P(E) = a[I(E)*G(E)] fitted to PL. At 6 K the fit reproduces the narrow main peak but not the large low-energy shoulder (PL at 1.24-1.26 eV is ~0.1-0.4 of peak while the fit is ~0). At 300 K the fit follows the high-energy side but lies below the data on the low-energy side (data ~0.3 at 1.26 eV, fit ~0.1).
- Band-gap markers (vertical dashed lines): ~1.272 eV at 6 K and ~1.298 eV at 300 K, ± 0.003 eV (the 300 K value agrees with Fig. 3).
- F(R) panels: DR was measured only at 6 and 300 K. At 6 K the F(R) curve is very noisy below 1.28 eV; a step-like rise at ~1.28-1.31 eV; a grey tangent line crosses a green "Baseline" at ~1.272 eV (± 0.005). At 300 K the rise is spread over ~1.29-1.34 eV and the grey tangent crosses the baseline at ~1.298 eV (± 0.005). The tangent lines and baselines are drawn by hand (no fitting procedure stated). The text says (p. 3) that the correspondence between PL-derived gaps and the absorption-edge features "indicates that the PL emission can be understood in terms of an interband-transition picture".

**Fig. 3 (p. 4)** Eg(T) from PL fits (red dots), two-oscillator BE fit (red line), Eg^calc from DFT with experimental lattice parameters (open circles, dashed line), and the two BE terms (dotted).
- Eg(6 K) ≈ 1.2722 eV (read ± 0.0005 eV; text says "1.27 eV", p. 5).
- Dip: Eg falls to ≈ 1.268 eV near 40-50 K (read ± 0.0005 eV), a depth of ≈ 4 meV (read ± 0.7 meV); about 12-13 data points lie between 6 and 50 K, scattered by ~1 meV; the fit line passes through that cluster.
- High-T points (read ± 0.0005 eV): 100 K ≈ 1.2726; 150 K ≈ 1.2794; 200 K ≈ 1.2840; 250 K ≈ 1.2910; 300 K ≈ 1.2983 eV. Rise of ≈ 26 meV from 6 to 300 K; slope ≈ 0.12-0.14 meV/K above 150 K. There are no data points between ~50 and 100 K.
- No error bars on any Eg point or on the DFT points.
- Dashed DFT curve: 1.2722 eV (5.7 K), scatter of ±1-2 meV between points (one point near 40 K at ≈ 1.2739), falling to ≈ 1.2708 eV at 300 K, a net change of about −1.4 meV, read ± 0.7 meV.
- Equation (1), p. 4-5: Eg^calc(T) = Eg^DFT(T) − Eg^DFT(5.7 K) + Eg^exp(6 K).
- Caption: Dotted curves are E0 plus the first and second terms of Eq. (2).

**Fig. 4 (p. 4)** Lattice parameters from powder XRD. (a) ΔV/V0 (%), one-oscillator BE-type fit; ΔV/V0 ≈ 0.86 % at 300 K, with error bars ≈ ±0.05 % (±0.12 % at 50 K); flat within error up to ~50 K. (b) Δa/a0, Δb/b0, Δc/c0; c largest. The relative changes recomputed from Table S1 (SM, p. S6): Δc/c = +0.64 %, Δa/a = +0.08 %, Δb/b = +0.12 %, ΔV/V = +0.84 % (5.7 → 300 K).

**Table S1 (SM, p. S6)** Rietveld lattice parameters at 11 temperatures (5.7, 10, 19.9, 30, 39.9, 50, 100, 150, 200, 250, 300 K) with uncertainties. a = 3.9364(9) → 3.9396(13) Å; b = 3.2550(10) → 3.2588(10) Å; c = 7.7543(14) → 7.8038(14) Å; V = 99.36(4) → 100.19(5) Å^3. At 50 K, σc = 0.0080 Å and σV = 0.12 Å^3, five to eight times the neighbouring points.

**Eq. (2) and Table I (pp. 5)** Two-oscillator BE: Eg(T) = E0 + Σ_i A_i [1/(exp(E_i/kBT) − 1) + 1/2]. Fitted: E0 = 1.256 eV, A1 = 35.6 meV, A2 = −2.98 meV, E1 = 8.93 meV, E2 = 1.24 meV. "Ab initio" row: E0 = 0.623 eV (calculated gap), E1 = 10.6 meV, E2 = 1.24 meV (characteristic DOS energies). No uncertainties on any parameter. Recomputed (this review, Phase 3): the model has its minimum at ≈ 41 K, with a depth of 3.7 meV below Eg(6 K) = 1.2720 eV, and Eg(300 K) = 1.2979 eV; at 300 K the i = 1 term contributes +104 meV and the i = 2 term −62 meV (each including the zero-point term).

**Fig. 5 (p. 5)** PBE band structure along Γ-X-S-Y-Γ-Z-U-R-T-Z; the text gives a calculated gap of 0.623 eV; weak dispersion along Γ-Z.

**Fig. 6 (p. 6)** PBE phonon dispersions (a, b) and DOS (c), 0-100 meV. In (c) the largest DOS peak is a sharp double peak at ≈ 10-11 meV (Cl-dominated), with the arrow at ≈ 10.6 meV marking the minimum between the two peaks (caption). Other strong DOS peaks: ≈ 23-24 meV (Ti/Cl), ≈ 30 meV, ≈ 40-47 meV, ≈ 57 meV (N), ≈ 93 meV (N).

**Fig. 7 (p. 7)** Low-energy (0-8 meV) dispersion and DOS. DOS peak at ≈ 1.2 meV (arrow), with Ti and Cl contributions; nearly flat branch near the Z point.

**Appendix (p. 8)** One-oscillator BE fit of ΔV/V0, Eq. (A.1): E_eff = 20.1 meV, C1 = 1.024 %, C0 = −0.512 % (C0 = −C1/2 imposed). Recomputed: at 300 K, ΔV/V0 = 1.024 % × (1/(e^(20.1/25.85) − 1) + 1/2) − 0.512 % = 0.87 %, agreeing with Fig. 4(a).

**Fig. S1-S4 (SM)** S1: optical setup (excitation spot ≈ 400 µm, detection spot ≈ 200 µm, 450 nm long-pass for PL, spectrometer SPEX 270M with an LN2-cooled CCD). S2: excitation-density dependence at 15 K (0.004-40 W/cm²); peak intensity ∝ density over a broad range, with a line fitted through the five lowest points as "a guide to the eye"; the peak position is "nearly independent" of density. S3: PL fits at 6, 30, 50, 100, 200, 300 K. S4: XRD patterns at 11 temperatures; no extra peaks.

## 4. Methods (as stated)

- Samples: TiNCl powder "following the procedure for sample A reported in Ref. [16]"; pressed into pellets with a hydraulic press for optical measurements (p. 1-2). Number of samples or pellets: not stated; the paper gives no sample list beyond "TiNCl". Optical measurements under vacuum (SM p. S1).
- PL: CW laser at 405 nm; 6-300 K; 2.4 W/cm^2 at the sample (p. 2); excitation spot ≈ 400 µm, detection spot ≈ 200 µm; 450 nm long-pass filter; spectrometer + CCD (SM S1). The laser power in mW and the temperature calibration or sensor position are not given.
- DR: white-light (tungsten) source, MgO pellet reference; Kubelka-Munk F(R) = (1−R)²/(2R) at 6 and 300 K only (p. 2, SM S1).
- XRD: Rigaku SmartLab with cryostat/furnace, powder, under vacuum; Cu Kα (SM Fig. S4); Rietveld refinement (SM S4); 11 temperatures (Table S1).
- PL analysis: P(E) = a[I(E)*G(E)], I(E) ∝ D2D exp[−(E − Eg)/kBT] for E ≥ Eg, 0 below; G(E) ∝ exp(−E²/b²); fitted parameters Eg, a, b by least squares; carrier temperature set equal to the nominal lattice temperature T; fit emphasized the high-energy side; fit range not stated (p. 2-3).
- DFT: Quantum ESPRESSO, PBE, ONCV (PseudoDojo) pseudopotentials, cutoffs 100/400 Ry, 10×10×10 k-mesh for optimization, 16×16×16 k and 8×8×3 q for phonons (DFPT); α-TiNCl; "optimized crystal structure" used for phonons; "internal coordinates optimized with lattice parameters fixed" at experimental values for the thermal-expansion test (p. 2).
- Band-gap vs. lattice: DFT gap at each experimental lattice, offset to match Eg^exp(6 K) (Eq. 1).
- BE fits: Eq. (2) fitted to Eg(T); fitting procedure (weights, uncertainties, starting values, parameter bounds) not stated.

Left unstated:
- number of samples/pellets and whether the dip was reproduced on a second pellet, cool-down or warming run;
- temperature sensor location, sample-temperature calibration and laser heating at 2.4 W/cm²;
- laser power; PL peak intensity and integrated intensity versus T;
- fit range, starting values and constraints, residuals or goodness of fit; fitted b(T) and a(T); uncertainties of Eg(T) and of all BE parameters;
- how the F(R) edge and baseline were chosen;
- whether a van der Waals correction was used in the DFT relaxation and phonon calculation; the PBE-relaxed lattice parameters compared with experiment; number of atoms and the orthorhombic cell;
- phase purity, composition (N/Cl/Ti ratio), defect and impurity content of the pellet; Rietveld goodness of fit;
- the energy range of the DOS peaks quoted (peak positions at ≈ 10 meV are not tabulated).

## 5. Supplementary material

Supplied: `TiNCl_SM.pdf` (S1 optical setup, S2 excitation-density dependence at 15 K, S3 PL fits at six temperatures, S4 XRD patterns and lattice parameters). Referred to in the main text and not supplied: none found; the main text cites Secs. S1-S4 only, and all four are in the file. Raw data, fit parameters and spectra files are not supplied.

## 6. Data and code availability

No data or code availability statement appears in the paper (the Acknowledgments contain none).

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | The PL-derived optical band gap of TiNCl decreases with T at low T, reaches a minimum near 50 K and increases at higher T (abstract; Sec. III B, Fig. 3, p. 4) | 3 |
| H2 | The behaviour contrasts with the monotonic decrease typically observed in conventional semiconductors (abstract; p. 4) | 2 |
| H3 | A two-oscillator Bose-Einstein model with phonon energies of ≈ 8.9 and 1.2 meV reproduces Eg(T) (abstract; Table I) | 2 |
| H4 | Thermal expansion contributes negligibly to the band-gap variation (abstract; Sec. III B, III D) | 2 |
| H5 | The phonon DOS has peaks near the two characteristic energies (abstract; Sec. III C) | 2 |
| H6 | Electron-phonon interactions play an important role in the anomaly (abstract; Sec. IV) | 2 |
| H7 | Low- and higher-energy phonons contribute to the low-T decrease and higher-T increase respectively (abstract; Sec. III D) | 3 |
| H8 | The PL emission can be understood in terms of an interband transition, so Eg from PL is the optical band gap (Sec. III A, p. 3) | 2 |

## 8. Open questions

- Q-1 (p. 3, Fig. 3): The dip is ≈ 4 meV with ≈ 1 meV scatter and no error bars on Eg(T). What is the fit uncertainty of Eg at each T, and is the dip outside it?
- Q-2 (p. 2): Is the dip reproduced on a second pellet, a second cool-down, on warming, and at a different laser power? The paper describes one sample and one run.
- Q-3 (p. 2-3): Eg and the Gaussian width b are fitted together; at 6 K kBT = 0.5 meV is far below the ≈ 12 meV width, so how is Eg separated from b? The fitted b(T) is not shown.
- Q-4 (p. 3, Fig. 2): The fit omits the low-energy side at 6 K and 300 K (a shoulder of 10-40 % of the peak). What does the omitted component do with temperature, and does Eg change if it is included?
- Q-5 (p. 3, Fig. 1c, Fig. 3): The PL peak shifts by ≈ 1.3 meV from 6 to 30-35 K but the fitted Eg drops by ≈ 3-4 meV. What accounts for the difference?
- Q-6 (p. 3, Fig. 2): The PL-to-F(R) correspondence is shown at two temperatures with hand-drawn tangents of ≈ ±5 meV uncertainty. Can it check a 4 meV dip? Why was F(R) not measured at 30-100 K?
- Q-7 (p. 1-2): Laser heating at 2.4 W/cm^2 on a pressed pellet: what is the actual sample temperature relative to the sensor, and does fixing the carrier temperature at the nominal T affect Eg?
- Q-8 (p. 3, Fig. 1): Could carrier localization or band-tail states give the observed red-then-blue shift (the "S-shaped" behaviour known in disordered emitters)? The paper does not discuss it.
- Q-9 (p. 5, Table I, Fig. 3): Five parameters are fitted to about 18 points, with none between 50 and 100 K. How well are E1 and E2 determined, and are A1 and A2 strongly correlated (+104 meV and −62 meV at 300 K)?
- Q-10 (p. 5): The text says E2 "should be regarded as an effective low-energy scale rather than a precisely determined phonon energy", but the abstract states "1.2 meV" as a characteristic phonon energy and Table I gives 1.24 meV identical to the DOS value. How is the match to be read?
- Q-11 (p. 6, Fig. 6c, Table I): E1(ab initio) = 10.6 meV is the minimum between two DOS peaks, not a peak; the fitted E1 is 8.93 meV. Other large DOS peaks (e.g. ≈ 23 meV) lie in the range where kBT is reached above 100 K. Why are they excluded as contributors?
- Q-12 (p. 2): Was a van der Waals correction used in the structural optimization and phonon calculation? The ≈ 1 meV interlayer modes are sensitive to it.
- Q-13 (p. 6): The calculated gap is 0.623 eV against 1.27 eV for the PL-derived Eg. Is a hybrid or GW calculation, or an exciton-binding estimate, available to show that 1.27 eV is the band gap and not a bound or defect-related emission?
- Q-14 (p. 4-5): The thermal-expansion test uses PBE deformation potentials with a ±1-2 meV scatter between neighbouring points; what is the uncertainty on Eg^calc?
- Q-15 (p. 4): The text says the minimum is "near 50 K"; the fit in Table I places it at ≈ 41 K. Which is intended?
- Q-16 (p. 8): "Consistent with electron-phonon interactions" is claimed for E_eff = 20.1 meV differing from E1 and E2. What observation would count against the interpretation?
- Q-17: There is no data or code availability statement.
