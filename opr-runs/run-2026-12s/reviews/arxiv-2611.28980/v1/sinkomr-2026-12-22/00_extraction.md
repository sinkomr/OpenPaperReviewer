# Extraction

## 1. Bibliographic header

- Title: Observation of nonadiabatic quantum tunneling in a driven correlated insulator
- Authors as printed: Mingyao Guo, Radu Andrei, Jaena Park, Je-Geun Park, Eugene Demler, David Hsieh
- Venue: arXiv preprint, cond-mat.str-el. Identifier arXiv:2611.28980, version v1 (submitted 21 Nov 2026). Public.
- Landing page https://arxiv.org/abs/2611.28980v1: no withdrawal, correction or retraction notice seen.

## 2. Abstract (from the PDF; the listing gives the same text)

"Many emerging solid-state platforms for Floquet engineering, nonlinear transport, and highharmonic generation operate near the Keldysh crossover, where optical fields are sufficiently strong and fast to reshape electronic states on sub-cycle timescales. Despite its importance, the microscopic pathways for photocarrier generation in this regime remain poorly understood, as neither perturbative multiphoton absorption nor adiabatic tunneling provides an adequate description. Here, we perform time-resolved optical spectroscopy on the correlated van der Waals insulator NiPS3 while systematically tuning the drive electric field and frequency over a wide range. In the crossover regime, we observe multiphoton-like resonances that are blue-shifted by ponderomotive effects within an otherwise tunneling-dominated absorption channel — a clear spectroscopic signature of adiabaticity breakdown. Hubbard-model simulations based on a time-dependent Gaussian variational approach qualitatively reproduce these features. Together, our results elucidate the microscopic mechanisms of charge excitation in the Keldysh crossover regime and identify a key ingredient for controlling strong-field nonlinear dynamics in correlated materials."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) sigma1 of NiPS3 at 100 K, Delta = 1.8 eV; (b) 2 eV pump dR/R, 27 GHz oscillation; (c) |dR/R|max and A_phonon vs E at 2 eV, slope E^2.
- Fig. 2 (p. 3): (a,b) oscillatory transients; (c) E^4 at 0.97 eV; (d) E^6 at 0.71 eV; (e) |dR/R|max vs photon energy at 7.5 MV/cm, step with half height near 0.933 +- 0.005 eV (read from 300 dpi crop); top axis gamma_K = 2.78 x (energy in eV); insets: polar anisotropy, exponent alpha.
- Fig. 3 (p. 4): (a) N=3 scan at 14 MV/cm, half height about 0.675 +- 0.005 eV, marker at about 0.625 eV; (b) polar plot 0.56 eV, radius at b about 0.73 of that at a; (c) field dependence 0.56 eV, 12 points, 9.7-14 MV/cm; (d) N=5 scan 17.8 MV/cm, half height about 0.41 eV; (e) 0.42 eV polar; (f) 0.42 eV field dependence, 9 points, 7.3-17.9 MV/cm; (g) N=6 scan 19 MV/cm, half height about 0.358 eV; (h) 0.38 eV polar; (i) 0.38 eV field dependence, 12 points, 7.5-19 MV/cm.
- Fig. 4 (p. 5): Hubbard simulations: (a) n(omega,E) with gamma_K = 0.5, 1, 2 curves; (b) cuts at eEa/Delta = 0.15, 0.3; (c) power laws; (d) tunneling fits; (e) schematic.
- SI figures S1-S18 and Table I (polarization harmonics, p. 24), Table II (quiver energies, p. 39). Table I: S2/S0, S4/S0 = 17.0+-1.4 %, 16.1+-1.4 % (0.56 eV); 3.2+-5.6, 1.3+-5.6 (0.42 eV); 1.0+-7.2, 6.8+-7.2 (0.38 eV).
- Equations: main Eq. (1)-(2) Hubbard model and ansatz; SI Eq. (15)-(16) tunneling and N-photon fit forms (p. 21); Eq. (17) Zener exponent (p. 22); Eq. (23)-(24) two definitions of gamma_K (p. 29); SI Sec. 10 density-matrix equations; Sec. 11 Keldysh rate.
- SI Sec. 5 (p. 21): E_th,eff = 6.57, 7.53, 9.02 MV/cm for 0.56, 0.42, 0.38 eV.
- Main p. 4: E_p = 54, 210, 312 meV; predicted resonances 0.62, 0.40, 0.35 eV; m* about 0.45 me. SI p. 29: internal field = E/2, xi = 1.96 a, U/tau about 7.3; simulations use U/tau = 10.

## 4. Methods

- Samples: CVT-grown NiPS3 single crystals (p. 6), cleaved, high vacuum, measured at 90 K. Number of crystals or spots measured: not stated anywhere (abstract, methods, results and conclusion all say "NiPS3"/"bulk single crystals" only).
- Laser: 1 kHz Ti:sapphire, OPA 0.56-1.03 eV, DFG 0.29-0.42 eV, about 100 fs for both (p. 7); SI p. 13 gives 75 fs (NIR) and 125 fs (MIR). Pump spot 130 um, probe 800 nm, 80 um, fluence below 10 uJ/cm2. Fluence computed with 1/e2 diameter.
- n proxies: |dR/R|max or A_phonon; SI Sec. 3 states dR/R is evaluated at 500 fs.
- Fits: bi-exponential plus constant background, damped cosine (SI Sec. 4); power laws; E^2 exp(-Eth/E) with A and Eth free against N-photon law with N fixed (SI Sec. 5); polar harmonics (SI Sec. 5).
- Theory: time-dependent Gaussian variational Hubbard model (Methods, SI Sec. 10); Keldysh two-band (SI Sec. 11); 1D semiconductor Bloch equations (SI Sec. 3); Gaussian-profile toy model (SI Sec. 9).

Left unstated: number of samples/spots and repetitions; meaning of the error bars in Figs. 2e and 3c; how field amplitude, spot size and pulse duration were measured at each MIR photon energy; calibration uncertainty of E; which four-photon range was not measured and why; rule for choosing the data points and marker positions in Fig. 3; damage or reversibility checks.

## 5. Supplementary material

Supplied: the SI is part of the arXiv PDF (pp. 10-42). No ancillary files listed. No referenced item found missing.

## 6. Data and code availability

"All data and code needed to evaluate and reproduce the results in the paper are present in the paper and/or the Supplementary Materials." (p. 8); no repository.

## 7. Headline claims

1. Experiments span the Keldysh crossover with gamma_K < 1 (p. 4), tier 2.
2. Field dependence shows a tunneling-dominated mechanism (p. 2), tier 3.
3. Step-like multiphoton-like features near Delta/5, Delta/6 (p. 4), tier 2.
4. Resonances are blue-shifted from Delta/N (p. 4), tier 2.
5. The shift is ponderomotive (p. 4; abstract), tier 2.
6. Hubbard simulations capture these trends (p. 2; abstract), tier 2.
7. Direct experimental evidence of nonadiabatic quantum tunneling (p. 4; title), tier 3.

## 8. Open questions

- Q-1: Does gamma_K < 1 survive other definitions of the length scale, e.g. with the same m* used for E_p? (p. 29)
- Q-2: Do the plotted tunneling curves correspond to the quoted E_th values? (p. 4, p. 21)
- Q-3: Would a free-exponent power law fit Fig. 3c,f,i as well? (p. 4)
- Q-4: Why is no four-photon scan shown? (p. 4)
- Q-5: Which criterion sets the "experimentally observed thresholds"? (p. 4)
- Q-6: Is the 0.56 eV anisotropy suppressed or strong? (p. 4, p. 24)
- Q-7: Do the simulations shift blue or red with field? (p. 5, p. 6)
- Q-8: Is the pump duration 100, 75 or 125 fs? (p. 7, p. 13)
- Q-9: Do the simulated exponents match the stated E^4 and E^6? (Fig. 4c)
- No text addressed to a reviewer or an AI system was found.
