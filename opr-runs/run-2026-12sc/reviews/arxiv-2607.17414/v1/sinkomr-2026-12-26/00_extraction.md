# Phase 0: Extraction

## 1. Bibliographic header

- Title: Spatial resolution and point spread function of high-resolution scanning SQUID microscopy probes
- Authors: Jan Ullmann, Katharina Kress, Timur Weber, Boris Gross, Daniel Jetter, Reinhold Kleiner, Martino Poggio, Dieter Koelle
- Server: arXiv, cond-mat.supr-con. Identifier: arXiv:2607.17414, version v1 (19 Jul 2026), 12 pages, 9 figures. Public.
- Notices: the landing page https://arxiv.org/abs/2607.17414v1 (opened 2026-12-26) shows no withdrawal, correction or journal reference.
- Scope check: the paper reports a flux map measured with a SQUID-on-lever on a skyrmion (Fig. 7i), so it is in scope. It says the measurement is "as also reported by Weber et al. [30]".

## 2. Abstract (verbatim from the PDF; the listing's abstract is the same)

"Superconducting quantum interference devices (SQUIDs) show exceptional sensitivity to magnetic flux. In scanning SQUID microscopy (SSM), SQUID size and its distance to the sample are minimized in order to map weak magnetic fields with best possible spatial resolution. SQUID-on-lever (SOL) architectures have proven especially effective as SSM probes due to their small sensor size, robustness, and ease of integration with conventional atomic force microscopy hardware. In order to optimize magnetic microscopy carried out with SOL probes and to accurately reconstruct the magnetic fields that they measure, it is essential to know their point spread function (PSF). The size and shape of this PSF are determined by magnetic flux focusing effects, which depend on the characteristic length-scales of the superconductor and the sensor geometry. By simulating the coupling to sources of magnetic flux, this work provides a mathematical description of the SOL PSF, which contains a full description of the probe's magnetic sensitivity and spatial resolution. We then use measurements of a single magnetic skyrmion to measure the magnetic flux response of a real SOL. We demonstrate excellent agreement with flux responses that are obtained from simulations, thereby confirming the calculated PSF and spatial resolution."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic. h is "measured from the center of the SQUID hole"; tilt α; film thickness t; hole d_SQ; junction width w.
- Fig. 2 (p. 3): model geometry and PSF. d_SQ = 50 nm, w = 50 nm, m = 100 nm, t = 50 nm. Drawn geometry in (a), read at 600 dpi: hole radius 25 ± 1 nm, hole edge to each cut end 39 ± 2 nm, m ≈ 100 nm. (b) flux for one µ_B, h = 30 nm, α = 10°, maximum 17.4 nΦ0. (c) B_z normalised to 68.5 nT. (d) PSF by Landweber deconvolution, maximum 0.59; nonzero inside the cuts.
- Fig. 3 (p. 5): two dipoles, α = 0, h = 30 nm. Δx = 79 (M = 0), 86 (1.0 %), 100 (5.5 %), 118 nm (15.2 %). Single-dipole peak ≈ 16.8 ± 0.3 nΦ0.
- Fig. 4 (p. 6): h = 5, 20, 50, 100 nm, α = 0. Flux FWHM_x 84, 92, 119, 164 nm; PSF FWHM_x 107, 107, 107, 110 nm; peak flux ≈ 36, 23, 9.5, 3.1 nΦ0.
- Fig. 5 (p. 7): x, y, z dipoles at h = 50 nm. Colour bar of (d)-(f) reads "B (fT)", range about -0.6 to 1.5.
- Fig. 6 (p. 7): PSF FWHM vs h. x: 104-110 nm for h ≲ 85 nm, ≈ 136 nm at 150 nm; y: 96-100 nm (±1 nm). 10° curves start near h = 35 nm. Insets: PSF_max 0.54-0.62 below 90 nm; d_eff ≈ 120 nm.
- Fig. 7 (p. 8): (b) SEM with film outline; (c) simulated B_z at 50 nm, peak ≈ 3.6 mT, FWHM_y 93 nm; (e) ΔΦ_sim FWHM_y 158 nm; (f) PSF FWHM_y 58 nm; (g) PSF cuts, peak 0.32 ± 0.005; (h) ΔΦ_conv FWHM_y 135 nm; (i) ΔΦ_meas FWHM_y 172 nm; (j) y cuts, peaks meas ≈ 2.66, sim ≈ 2.43, conv ≈ 1.89 mΦ0 (±0.03).
- Fig. 8 (p. 10): coupling-factor FWHM vs h for d_SQ = 5-400 nm, λ_L = 108 nm. At h = 10 nm: ≈ 30 (d = 5 and 10), 50 (25), 85 (50), 145 (100), 265 (200), 375 (300), 480 nm (400), ±5 nm.
- Fig. 9 (p. 10): FWHM vs h for λ_L = 60-150 nm; curves coincide.
- Eq. 1: φ_µ = B_J·µ̂/J. Eq. 2: Φ = B_z * PSF. Eq. 3: Fourier form. Eq. 4: F[PSF]_{j+1} = F[PSF]_j − ω F[Φ]*(F[PSF]_j·F[Φ] − F[B_z]), 0 < ω < 2 max(F[Φ])^-2.

## 4. Methods as stated

- Simulation: 3D-MLSI (London), λ_L = 100 nm, t = 50 nm, 11 current sheets (p. 3); two sheets for Figs. 8 and 9 (p. 9-10); Fig. 8 caption gives λ_L = 108 nm. Biot-Savart for B_J. Landweber deconvolution (p. 4).
- Fig. 7 device model: d_SQ = 15 nm, t = 50 nm, 11 sheets, outline digitised from SEM; d_eff,sim = 64 nm against d_eff,meas ≈ 62 nm [30] (p. 7).
- Micromagnetics: MuMax3; M_s = 103 kA/m, A = 0.42 pJ/m, D = "0.89 µJ/m²", K_c = 1.2 kJ/m³; volume 3 µm × 3 µm × 200 nm (p. 7).
- Experiment (p. 6): bulk Cu2OSeO3, (001) surface, saturate at +200 mT at 5 K, ramp to -160 mT "as described in Weber et al."; SQUID map of one skyrmion at h = 50 ± 10 nm, α = 10°.
- Samples: the model SOL (d_SQ = 50 nm; Figs. 2-6, 9; diameter varied in Fig. 8) and one real SOL (d_SQ = 15 nm; Fig. 7). One skyrmion. The abstract says "a real SOL" and "a single magnetic skyrmion".
- Not stated: Landweber initial estimate, iteration count, ω, grid and padding; mesh; how the measured map's zero level was set; which background or line-subtraction was applied; pixel size and noise of the measurement; junction widths of the measured device; whether the measured map is the same data as in [30].

## 5. Supplementary material

None supplied, none referred to. The arXiv listing shows no ancillary files.

## 6. Data and code availability

Data "not publicly available", available from the authors on reasonable request (p. 9). No code statement.

## 7. Headline claims

1. The work provides a mathematical description of the SOL PSF containing a full description of sensitivity and resolution (abstract). Tier 2.
2. Simulated and measured skyrmion responses agree excellently (abstract, p. 8, conclusion). Tier 2.
3. This agreement confirms the calculated PSF and spatial resolution (abstract). Tier 2.
4. The PSF FWHM is an intrinsic, height-independent resolution measure (p. 5, conclusion). Tier 2.
5. PSF FWHM of the measured-device model is 63 nm (x) and 58 nm (y) (p. 7), "below 70 nm ... below 60 nm" (p. 9). Tier 2.
6. The SOL probes achieve spatial resolution well below 100 nm (p. 9). Tier 1.

## 8. Open questions

- Q-1 (p. 3, 8): Why do the PSF maxima (0.59, 0.32) differ from 1, the value a circulating-current sensor's response function takes in its hole?
- Q-2 (p. 8): Why do ΔΦ_conv and ΔΦ_sim differ by about 22 % in peak, when both are linear responses of the same model to the same source?
- Q-3 (p. 4): Is Eq. 4 printed with Φ and B_z exchanged?
- Q-4 (p. 3): Is the 17.4 nΦ0 maximum consistent with Eq. 1 for this geometry?
- Q-5 (p. 7): Do the B colour-bar units of Fig. 5 (fT) match a µ_B field at 50 nm?
- Q-6 (p. 7): Are the DMI units (µJ/m²) right?
- Q-7 (p. 3): Is h = 30 nm (or 5 nm) with a 50 nm film and 10° tilt geometrically possible?
- Q-8 (p. 2-3): Does the drawn geometry have w = 50 nm?
- Q-9 (p. 4): How does the extracted PSF depend on iteration number?
- Q-10 (p. 6): Is the measurement new, and is it the one in [30]?
- Q-11 (p. 9-10): Which λ_L was used, 100 or 108 nm?
