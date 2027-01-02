# Phase 0: Extraction

## 1. Bibliographic header

- Title: Giant geometric nonlinear transport in inhomogeneously strained Bi2Se3 single crystalline slabs
- Authors as printed: Igor Veremchuk, Pavlo Makushko, Anita Guarino, Muhammad Waqee Ur Rehman, Rosalba Tatiana Fittipaldi, Tobias Kosub, Alexej Pashkin, Fabian Ganss, Oleg A. Petrenko, Proloy T. Das, Rui Xu, Rhonald Burgos Atencia, Debottam Mandal, Antonio Vecchione, Carmine Ortix, Denys Makarov
- Server: arXiv, cond-mat.mes-hall, arXiv:2610.13542v1 (9 Oct 2026). Publicly available. 11 pages, 4 figures, 1 table.
- Notices: the abstract page (https://arxiv.org/abs/2610.13542v1), read in this run, shows no correction, withdrawal or journal reference and lists no ancillary files.

## 2. Abstract (verbatim, from the paper; the listing text is the same in content)

"Electrical transport in non-centrosymmetric materials exhibits a nonlinear conductivity tensor component that generates second-harmonic voltages in response to applied electric fields. Harnessing this effect is essential for developing zero-threshold electromagnetic energy harvesters and broadband frequency upconverters, both of which require maximizing the nonlinear responsivity. Here, we demonstrate that inhomogeneously strained macroscopic slabs of the topological insulator Bi2Se3 achieve a record-high nonlinear responsivity of 10^4 µm/V: a six orders of magnitude boost compared to its thin-film counterparts. We attribute this giant enhancement to a classical geometric nonlinear transport effect, which is driven by complex strain gradients within the bulk material. Notably, a similar geometric mechanism known as geometric nonlinear Hall was previously observed only in microscale-patterned structures. Our findings establish macroscopic strain engineering as a powerful route to enhance nonlinear transport, with immediate relevance to a broad class of layered systems, including transition metal dichalcogenides and moiré heterostructures."

## 3. Figures, tables, equations

- Table I (p. 2): responsivities by material. This work: "9.5 × 10^3 @ 10 K" (column Eyxx/Exx^2), "14.6 × 10^3 @ 10 K" (column Exxx/Exx^2), T_max 200 K. Bi2Se3 film [7]: 0.75e-3 µm/V at 20 K.
- Fig. 1 (p. 3): (e) θ-2θ; (f) RSM of (0 1 -1 20): one streak from about (2.76, 7.00) to (2.86, 6.95) nm^-1, along the dashed line; (g) Laue pattern of a bent crystal; (h) two Raman spectra; (i) strain map from the A2g shift, about 60 points over 2.2 × 1.6 mm, scale ±0.9 %, fit uncertainty 0.079 %.
- Fig. 2 (p. 4), 30 K, read from the panel at 350 dpi (reading uncertainty about 3 % of full scale):
  - (c) y drive, 59 mA: U_yy = 0.93 mV, U_xy = 0.36 mV. (d) x drive, 59 mA: U_xx ≈ 0.31 mV (last point 0.298 mV at 56 mA), U_yx ≈ 0.37 mV.
  - (e) y drive, 59 mA: U_yyy = 2.4 µV, U_xyy = 5.1 µV. (f) x drive: U_xxx = 0.17 ± 0.05 µV at 56 mA, U_yxx = 1.41 µV at 60 mA.
  - (g) σ (10^5 S/m): 2.9 (5 K), 3.0 (30 K, high point), 2.7 (50 K), 2.2 (100 K), 1.9 (150 K), 1.65 (200 K), 1.4 (250 K).
  - (h) E2ω/E1ω^2 in 10^3 µm/V, ±0.3, at T = 10, 30, 50, 100, 150, 200, 250 K: yyy 14.6, 7.5, 5.2, 3.4, 2.5, 1.9, 1.4; xyy 9.5, 6.5, 4.4, 2.2, 1.5, 1.2, 0.4; xxx 2.7, 3.3, 3.5, 2.5, 1.9, 1.4, 1.4; yxx 2.3, 1.1, 0.65, 0.32, 0.23, 0.2, 0.19.
- Fig. 3 (p. 5), 30 K, rectified DC at about 59 mA: U_yyy 13.9 µV, U_xyy 12.7 µV, U_yxx 6.3 µV (60 mA), U_xxx consistent with 0 (scatter about ±1 µV, fit ≈ 0.3 µV).
- Fig. 4 (p. 6): transverse responsivity against σ with fits aσ² + bσ. (a) yxx: five points, σ = 1.41 to 2.71; (b) xyy: six points, σ = 1.2 to 2.71. Axis label "σ (S/m)". From the curves: a ≈ 0.107, b ≈ -0.065 (yxx); a ≈ 0.96, b ≈ -1.0 (xyy), in 10^3 µm/V with σ in 10^5 S/m.
- Equations (pp. 6, 9): R_ijj ∝ (nV)^α (m/ne³) κ; E_ijj/E_jj^2 ∝ n^(α-1) V^α (m/e³) κ σ²; Methods: E_ijj/E_jj^2 = U_ijj/(δU_jj)^2 × L_i^2/L_j, with δ = 0.268 (x drive), 0.528 (y drive).

## 4. Methods

- Samples: crystals grown by optical floating zone (p. 7), cleaved to 200 µm, cut rectangular, long side parallel to a mirror plane, silver paint to Cu pads on FR4, GE varnish (p. 8).
- XRD, Raman (532 nm, < 1 mW, 2 µm spot), Laue (pp. 7-8).
- Transport: Tensormeter, 16.67 Hz, 1 min per point, 10-300 K; Hall up to 5 T in van der Pauw geometry; MLA-3 lock-in check; COMSOL linear and thermal simulation; SMD resistor and diode reference (pp. 8-9).
- Sample lists: "Several samples subjected to different cleavage procedures were studied" (p. 4); "another Bi2Se3 sample with a different strain state" (p. 9). Data shown in the main text: one slab.
- Unstated: contact spacings L_i, slab lateral dimensions, carrier density and mobility, Raman strain conversion factor, number of samples, uncertainties on responsivities, phase of the 2ω signal, contact resistances, Seebeck estimate.

## 5. Supplementary material

Not supplied. The text cites Supplementary Note I and Supplementary Figs. 1-5 and 9-15. None is on the arXiv abstract page as an ancillary file; no published version is listed. The run is automated, so it could not be requested.

## 6. Data and code availability

"available from the corresponding authors upon reasonable request. Source data are provided with this paper." No source data accompany v1.

## 7. Headline claims

A-06 (inhomogeneous strain, tier 2), C-06 (rectification, tier 2), D-01 (record 10^4 µm/V, tier 3), D-02 (six orders over films, tier 3), E-01 (geometric, strain-driven origin, tier 3), F-02 (strain engineering as a route, tier 3).

## 8. Open questions

- Q-1: Why does the rectified DC voltage (Fig. 3) exceed the 2ω amplitude (Fig. 2e,f) by factors of 2.5 to 6? (pp. 4-5)
- Q-2: Can a classical curved-path term reach 10^4 µm/V for any plausible mobility and curvature? (pp. 5-6)
- Q-3: Why are the 10 K and 30 K points absent from Fig. 4? (p. 6)
- Q-4: Do the Methods equations reproduce the plotted transverse values? (p. 9)
- Q-5: What are L_x and L_y? (pp. 4, 9)
- Q-6: Is Uxxx rectification "slightly weaker" or null? (p. 5)
- Q-7: Is the RSM streak rotation only? (p. 3)
- Q-8: Does the signal vanish at 250 K? (p. 5, Fig. 2h)
- Q-9: Are the Table I column labels right for this work? (p. 2)
- Q-10: The p. 5 text names "Uyxx and Uyxx"; Fig. 4 labels σ in S/m. Typos?
- No text addressed to a reviewer or AI system was found.
