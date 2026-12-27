# Phase 0: Extraction

Scope check: the paper reports new measurements (J-V, 4D-STEM, STEM-EBIC, EELS thickness), so it is in scope.

## 1. Bibliographic header

- Title: Nanometer-scale operando electric field mapping in oxide junctions by correlative STEM-EBIC and 4D-STEM
- Authors as printed: Yining Xie, Eoin Moynihan, Xingyao Li, Richard Beanland, Aditya Singh, Marin Alexe, Mingmin Yang, Ana Sanchez
- Server: arXiv:2609.34087, version v1 (submitted 28 Sep 2026), public
- Notices: arXiv abstract page (https://arxiv.org/abs/2609.34087v1) shows one version, no comment, withdrawal or journal reference.

## 2. Abstract (verbatim)

"Understanding local electric fields at oxide interfaces is essential for linking interfacial electrostatics to device functionality, yet conventional electrical measurements infer these fields only indirectly. Here, we combine operando scanning transmission electron microscope electron-beam-induced current (STEM-EBIC) with four-dimensional-STEM (4D-STEM) to quantitatively reconstruct the bias-dependent electric field spatial distribution across an oxide Schottky junction at nanometer scale. Using La0.67Sr0.33MnO3/Nb:SrTiO3 (LSMO/NSTO) as a model system, we fabricate an electron-transparent junction on a MEMS biasing platform and verify that it retains the rectifying transport behavior. STEM-EBIC provides complementary information addressing several key limitations in quantitative 4D-STEM field mapping for heterojunctions. The reconstructed electric field profiles show a pronounced nonlinear decay within the depletion region and an extended penetration into the LSMO. These results directly reveal the deviations of oxides Schottky junction from the ideal conventional Schottky depletion model, providing experimental signatures of non-classical interfacial electrostatics. Our correlative approach enables quantitative nanoscale electric field mapping in operating oxide heterojunctions, providing a basis for linking interfacial electrostatics to macroscopic transport and guiding oxide devices design."

The listing abstract is the same.

## 3. Figures, tables and equations

Figures appear twice (in the text and again on pp. 22-27). Table 1 is on p. 6 and p. 28. Plot values were read from panels rendered at 450-600 dpi.

- Fig. 1 (p.3): setup schematic, SEM of the stepped lamella.
- Fig. 2 (p.5): HAADF overview and atomic-resolution interface; (c) J-V of bulk (left axis, max ≈1.6 A/cm²) and TEM device (right axis, max ≈12.2 A/cm² at +1.5 V). TEM-device J ≈ 6.2 ± 0.3 A/cm² at +1.23 V, read from Fig. 2c.
- Table 1 (p.6): bulk n~1.1, φB~0.91 eV, W0~63 nm, Rp~30000 MΩ; MEMS n~2.7, φB~0.67 eV, W0~52 nm, Rs~3.4 MΩ, Rp~290 MΩ.
- Fig. 3 (p.7): CoMx, CoMy maps and profiles, -2 to +2 V. CoMy ≲ 3 µrad; CoMx peak ≈ +31 µrad at -2 V.
- Eq. 1 (p.7): probe size; α ≈ 250 µrad gives ~10 nm (p.8).
- Fig. 4 (p.9): EBIC maps and profiles; (f) W from ≈74 nm (-2 V) to ≈48 nm (+0.4 V), ≈55 ± 8 nm at 0 V; Leff ≈ 15-16 ± 2 nm.
- Fig. 5 (p.10): (a) reference subtraction; (b) stepped lamella; (c) EBIC profiles at 200-371 nm, peaks ≈2.33, 2.60, 3.07, 3.72, 4.27, 4.83 ± 0.05 nA; (d) max EBIC against thickness, points ≈2.50, 2.80, 3.25, 3.90, 4.42, 4.95 nA, horizontal bars ±10%, intercept ~30 nm.
- Fig. 6 (p.11): (a) E profiles, peak ≈ -750 kV/cm at -2 V, -250 kV/cm at 0 V; LSMO-side values of -30 to -60 kV/cm persist to -60 nm at -1.6 and -2 V (panels a, d). (b) potential drop: 2.56, 2.22, 1.92, 1.50, 1.11, 0.68, 0.34, 0.10 ± 0.03 V at -2 … +0.8 V. (c) measured and convolved ideal model at 0 V. (d) forward-model fits. (e) reconstructed field: linear rise from x ≈ -11 nm to a peak at x ≈ +6 nm (≈ -290 kV/cm at 0 V, ≈ -885 kV/cm at -2 V), zero near 60-80 nm.
- Eqs. 2-4 (p.12-13): depletion approximation and fit model. Eqs. 5-8: transport. Eq. 9: CoM to E. Eq. 10: W. Eq. 11: diffusion tail. Eq. 12: polynomial f.
- p.11 text: Vbi = 0.65 ± 0.04 V; "voltage across the junction is smaller (0.03V at +0.8V)".

## 4. Methods (as stated)

- Film: LSMO by PLD on 0.05 wt.% Nb:STO (001); ND ≈ 1.6×10^25 m^-3 (p.14).
- Bulk device 285×285 µm² contact; InGa back contact. MEMS lamella by Ga FIB, final polish 2 kV, DENSsolutions chip; effective area ≈3.2 µm² (p.14-15).
- I-V: Keithley 2636B (bulk), point electronic system (MEMS); C-V: E4980A.
- STEM: JEOL ARM200F, 200 kV. 4D-STEM: Merlin, α ≈ 250 µrad, four-point precession ±1°, -2 to +2 V in 0.4 V steps, specimen tilted 6-8° from zone axis "in the horizonal direction relative to the junction" and <1° vertically, vacuum reference datasets (p.16).
- Thickness: EELS log-ratio with the mean free path of intrinsic STO: 200±20, 227±23, 249±25, 288±29, 326±33, 371±37 nm.
- EBIC: transimpedance amplifier on the top contact, bias on the bottom; W from inflection points of dln(IEBIC)/dx after Savitzky-Golay smoothing (41 of 373 points).
- Fit: simultaneous least squares of the probe-convolved Eq. 4 to 0 to -2 V, -30 nm < x < 100 nm, -20 nm < dLSMO < 0 < dNSTO < 10 nm, polynomial order 5 (p.17-18).
- Samples: one material system; one bulk device and one MEMS lamella with six thickness steps (step used for 4D-STEM not stated); a Pt/STO device mentioned for Fig. SI8. Abstract, methods and conclusion name LSMO/NSTO; the conclusion adds Pt/STO.
- Left unstated: thickness step for 4D-STEM; number of devices; which tilt axis (interface edge-on or inclined); how x = 0 was located; probe function K (in SI7); dose or beam current; field uncertainty; fitted polynomial coefficients, dLSMO, dNSTO, W(V).

## 5. Supplementary material

Figs. SI1-SI12 are referred to (structure, composition, C-V, Cheung fits, EELS thickness, probe function, Pt/STO I-V, effective area, dln(I)/dx, diffusion fits, polynomial order). None is in the 28-page PDF. The arXiv abstract page lists no ancillary files, and /src/2609.34087v1/anc returned HTTP 404. No published version is listed. The run is automated, so they could not be requested.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Electron-transparent junction on MEMS retains rectification (abstract; tier 1).
2. STEM-EBIC addresses key limitations of 4D-STEM field mapping (abstract, conclusion; tier 2).
3. Bias-dependent field quantitatively reconstructed (abstract, p.13; tier 2).
4. Nanometer-scale resolution (title, p.4; tier 2).
5. Pronounced nonlinear decay in the depletion region (abstract; tier 2).
6. Extended field penetration into LSMO (abstract; tier 3).
7. Direct evidence of non-classical interfacial electrostatics (abstract; tier 3).
8. First such reconstruction in an oxide Schottky junction (p.4, p.14; tier 2).
9. The approach enables quantitative nanoscale mapping in operating oxide heterojunctions (abstract; tier 2).

## 8. Open questions

- Q-1: Is Rs = 3.4 MΩ compatible with the slope of the TEM-device curve in Fig. 2c? (p.5-6)
- Q-2: Does the 6-8° specimen tilt incline the interface to the beam, and is that in the forward model? (p.16)
- Q-3: Which thickness step was used for 4D-STEM, and what is the uncertainty of E? (p.11, p.16)
- Q-4: Why does a bias-dependent field remain in LSMO at 30 nm in Fig. 6a, d? (p.11)
- Q-5: Text gives 0.03 V at +0.8 V; Fig. 6b shows about 0.1 V. Which? (p.12)
- Q-6: W at 0 V is 52 nm (Table 1), 57 nm (p.12) and ≈55 nm (Fig. 4f). Which enters the fit?
- Q-7: Fig. 5c peak currents are 0.1-0.2 nA below the Fig. 5d points. Why? (p.10)
- Q-8: Is EBIC suppression at forward bias a loss of field or a loss of collected current in the external circuit? (p.9-10)
- Q-9: Where is a field-dependent permittivity in the fitted model of Eqs. 4 and 12? (p.13, p.17)
- Q-10: ADF semi-angle is 23.5 mrad in the methods and ~30 mrad on p.9 for EBIC: same condition?
- Q-11: Is the reduced diffusion length "consistent with previous EBIC-STEM studies of similar oxide system" supported by refs 42 and 43? (p.9)
