# Extraction

## 1. Bibliographic header

- Title: In-plane diffusion, spurious drift and a physics-structured gap predictor for a free colloidal pair
- Authors as printed: Juan Pablo Staforelli Vivanco, Cristobal Augusto Valdés Cruces
- Venue: arXiv preprint, cond-mat.soft
- Identifier: arXiv:2611.17508v2 (16 Nov 2026); 16 PDF pages (main text 1-11, supplement 12-16)
- Publicly available: yes
- Landing page https://arxiv.org/abs/2611.17508v2, read in this run: no correction, withdrawal or other notice; no ancillary files.

## 2. Abstract (verbatim, from the arXiv listing; LaTeX as listed)

> When the diffusivity of a Brownian particle depends on position, its mean displacement acquires a noise-induced (spurious) drift whose magnitude is set by the stochastic convention $\alpha$. Inspired by the particle-wall experiments published by G. Volpe and co-workers, we ask how much of this physics can be extracted from a pair of 1.95 $\mu$m polystyrene spheres released from blinking holographic optical tweezers at five temperatures between 2 and 40 $^\circ$C. The single-sphere diffusivity inside the pair stays between 0.093 and 0.098 $\mu$m$^2$ s$^{-1}$, whereas the Stokes-Einstein value for water rises from 0.126 to 0.361 $\mu$m$^2$ s$^{-1}$; an isolated sphere shows the same deficit, so the missing diffusivity scale originates in the measurement and not in the pair interaction. The pair is what makes the diffusivity depend on position: from the measured gap-dependent diffusivities $D_\parallel(h)$ and $D_\perp(h)$ we build a Fokker-Planck predictor of the future gap and score it on held-out releases. It recovers the 90% width of the gap distribution up to 800 ms but cannot discriminate between $\alpha = 0$, $1/2$ and $1$, because the $\alpha$-dependent mean shift is an order of magnitude smaller than that width. The ensemble spurious drift is consistent with zero at both ends of the temperature range, and the regression for $\alpha$ never exceeds $R^2 = 0.22$. We present a planar methods baseline and identify the measurements required to resolve $\alpha$.

The PDF abstract has the same wording.

## 3. Figures, tables, equations

- Eq. (1), p. 1: Itô SDE for the projected gap h; drift = α[D∥'+(D∥−D⊥)/ρ] + D⊥/ρ, ρ = h+σ.
- Fig. 1, p. 3: apparatus and three frames of one release (83, 416, 916 ms).
- Fig. 2, p. 4: analysis pipeline.
- Table 1, p. 4: D, D0, D∥, D⊥ (µm²/s). 2 °C (291 releases): 0.093±0.002, 0.126, 0.086±0.003, 0.127±0.004. 6 °C (160): 0.096, 0.144, 0.088, 0.134. 12 °C (484): 0.097, 0.174, 0.089, 0.137. 23 °C file (149): 0.093±0.004, 0.239, 0.089±0.003, 0.133±0.006. 23 °C video (607): 0.098±0.002, 0.239, 0.082±0.002, 0.134±0.003. 40 °C (342): 0.098±0.001, 0.361, 0.088±0.003, 0.140±0.005.
- Fig. 3, p. 5: p(h|t) heat maps and mean. Mean rises at 40 °C from ≈115 to ≈245 nm by 800 ms (±15 nm, read at 400 dpi). Substantial density at h<0, down to about −400 nm, at every temperature. Isolated sphere: SD 390 nm at 0.89 s, mean 22 nm (p. 3).
- Fig. 4, p. 6: (a) D∥(h) at five temperatures, 0.06-0.09 below 300 nm, 0.11-0.15 near 1 µm; (b) D vs temperature.
- Fig. 5, p. 7: isolated sphere. Lab Dx 0.102±0.002, Dy 0.242±0.007 (2028 releases); video Dx 0.111±0.012, Dy 0.138±0.010 (180); Stokes-Einstein 0.239.
- Table 2, p. 5/6: Csp (nm/s), α, R²: 2 °C 2±31, 0.10±0.17, 0.02; 6 °C 47±40, 0.46±0.23, 0.22; 12 °C 41±26, 0.38±0.14, 0.12; 23 file 86±42, 0.73±0.25, 0.21; 23 video 22±16, 0.24±0.10, 0.18; 40 °C −6±39, 0.00±0.15, 0.00.
- Fig. 6, p. 8: 12 °C held-out. (a) 90% width vs horizon; (b) mean displacement, data 82±30 nm at 800 ms; models 46, 92, 138 nm.
- Fig. 7, p. 9: (a) Csp vs h; (b) α vs temperature.
- Eq. (2), p. 9: network loss. Eq. (3), p. 10: Fokker-Planck.
- Fig. S1, p. 12: mean D∥ vs Δt; rises to ≈0.090 near 8 ms, 0.076-0.086 at 50-100 ms.
- Tables S1-S4, pp. 12-13: widths (data/model α=1): 10 ms 141/128; 100 ms 366/398; 800 ms 1132/1160. First passage. CRPS and Δh at 12 and 23 °C.
- Eqs. S1-S2, p. 13: α regression.
- Fig. S2, p. 14: plateau test; ring ratio 4.4 (1.7 ms), 2.8 (3.3 ms), 0.245 (200 ms).
- Fig. S3, p. 15: ring overlap; inner-outer radius difference −46±4 nm below 100 nm.
- Table S5, Fig. S4, p. 16: calibration (338/146 at 12 °C, 104/45 at 23 °C; scales 0.66, 0.61, 0.51, 0.45; R² 0.31, 0.22, 0.18, 0.42); network vs scaled hydrodynamic form.

## 4. Methods as stated

- Samples: polystyrene spheres, σ = 1.95 µm (p. 8). Abstract: "a pair ... at five temperatures between 2 and 40 °C". Release counts per temperature as in Table 1; isolated sphere 2028 files / 180 videos at 23 °C (p. 3, p. 8); 117 releases with both file and video (p. 8); 608 releases in Fig. S2 (607 elsewhere).
- Acquisition: blinking holographic tweezers, beam block release, CMOS at median 1.672/1.675 ms per frame; 600 frames per release; first 60 frames discarded.
- Tracking: LabVIEW grey-level centroids, nominal 49 nm/pixel; raw-video retracking at 23 °C only.
- Analysis: covariance estimator for D; Δt = 16.7 ms; bootstrap over releases; 70/30 split, seed 7; Rotne-Prager (12 °C) or Brenner-Faxén (23 °C) with a free scale per component, fitted 80-950 nm; Crank-Nicolson, reflecting boundaries at −550 and 2500 nm; releases with fused images removed.
- Not stated: suspension medium, salt or surfactant; sample cell geometry and height of the spheres above the walls; objective, immersion oil specification, camera exposure; pixel-scale calibration; localisation noise; trap power and initial separation; number of releases removed; how "single-sphere diffusivity inside the pair" is computed; which hydrodynamic form and scale enter α at 2, 6 and 40 °C; which forms the formulas are (no equations given).

## 5. Supplementary material

Supplied in the same PDF (S1-S8, Figs. S1-S4, Tables S1-S5). Nothing referred to is missing.

## 6. Data and code availability

"archived at FLAME3 -LAB and are available from the corresponding author upon reasonable request" (p. 10).

## 7. Headline claims

B-01 (tier 2), C-01 (2), C-02 (1), C-03 (2), D-01 (1), D-02 (2), E-01 (1), E-03 (2), E-04 (1), G-01 (2), G-02 (1). Texts in the registry.

## 8. Open questions

- Q-1: How is the "single-sphere diffusivity inside the pair" computed? (p. 2)
- Q-2: How far from the coverslip or other wall were the spheres? (p. 8)
- Q-3: Was the 49 nm/pixel scale measured, and against what? (p. 8)
- Q-4: Why is the unfiltered gap from file and video uncorrelated (−0.06)? (p. 8, p. 14)
- Q-5: Which centroid record was used for the 23 °C predictor scores? Training plus test is 149, the file count (p. 16).
- Q-6: How can the projected gap reach −400 nm, and how are D(h) and Eq. (1) defined there? (Fig. 3, S5)
- Q-7: Is electrostatic or other force excluded before C−D⊥/ρ is called spurious drift? (p. 5)
- Q-8: How does localisation noise in the binning variable bias C(h)? (p. 8)
- Q-9: How many releases were removed for fusion, and does that condition the drift? (p. 8)
- Q-10: Do the α values of Table 2, with their error bars, exclude α = 1, and why? (p. 5)
- Q-11: Does Fig. S4 show network and scaled form agreeing across the fit window? (p. 16)
- Q-12: 607 or 608 raw videos? (p. 2, p. 14)
- Q-13: Do refs. [10, 11] use blinking traps? (p. 2)
