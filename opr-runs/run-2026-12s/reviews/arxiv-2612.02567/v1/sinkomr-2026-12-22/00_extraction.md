# Phase 0: Extraction

## 1. Bibliographic header
- Title: Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride
- Authors (as printed): Wonjae Lee, Zhelun Zhang, Jonathan N. Hallén, Sangha Kim, Vincent S. Liu, Ruotian Gong, Thomas Poirier, Bingtian Ye, Chong Zu, James H. Edgar, Chris R. Laumann, Norman Y. Yao
- Server: arXiv:2612.02567v1 [cond-mat.mes-hall], submitted 1 Dec 2026 (paper dated December 3, 2026). Publicly available: yes. Version reviewed: v1.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.02567v1); no comments field; no ancillary files.
- Length: 35 pages (letter, references, supplement).

## 2. Abstract (verbatim; the arXiv listing carries the same text)
"Strongly interacting color-center ensembles are typically three-dimensional. While such systems have been used as both quantum sensors and simulators of many-body dynamics, accessing lower dimensional interacting spin physics remains an outstanding challenge. Realizing this goal requires more than just a two-dimensional host material: interactions must dominate the spin dynamics. Here, we demonstrate dipolar-interaction dominated two-dimensional spin dynamics in ensembles of negatively charged boron vacancy (VB−) defects in few-layer hexagonal boron nitride (hBN), where the flake thickness is smaller than the average inter-defect spacing. We use many-body noise spectroscopy to characterize the effective dimensionality of the interacting ensemble. We further investigate infinite temperature spin transport in both two- and three-dimensional VB− ensembles. Our measurements of the local autocorrelations distinguish transport of the conserved component of the spin magnetization from the decay of the transverse components. The transport is substantially slower in two-dimensional flakes than in three-dimensional ensembles."

## 3. Figures, tables, equations
Main text:
- Table I (p.2): samples, fluence, density, T2 (ns), β. L3 840±30, 0.90±0.05; M3 390±30, 1.01±0.13; H3 210±10, 1.01±0.06; L2 870±50, 0.97±0.08; M2 830±40, 1.04±0.08; H2 470±30, 0.69±0.06. Densities <1, 27, 68 ppm. Rows labelled ">30 nm" and "3 nm".
- Fig. 1 (p.1): schematic; ODMR at 37 mT (lines near 2.41 and 2.47 GHz); PL image; AFM of a 3 nm flake.
- Eq. (1) (p.3): C(t) ≈ exp[−cρ_D(J0 t)^(D/3)].
- Fig. 2 (p.3): (b) predicted T2 vs density with 850 ns nuclear term; (c–e) −log C vs t for L, M, H pairs; guide slopes 1 and 2/3 in (e).
- Eq. (2) (p.4): secular XXZ Hamiltonian.
- Fig. 3 (p.4): (a) sequences; (b) H2 echo revival at τ_unwind = 35 ns; (c) H3 C^XX and C^ZZ with DTWA curves; (d) C^ZZ H2 vs H3. Read at 400 dpi near t = 1 µs: H2 data 0.11–0.27 (about 0.18), H3 data about 0.045 (reading uncertainty about ±20%); H2 curve about 0.2, H3 curve about 0.045.
Supplement:
- Table I (p.10): thicknesses L3 50, M3 30, H3 70 nm; L2, M2, H2 3 nm. Irradiation 1, 10, 60 h at ~1e12 n cm^-2 s^-1.
- Fig. 1 (p.11): T2 vs τ0 for L3, L2, M3, M2 only.
- Fig. 2 (p.12): DROID-12 vs XY-8 for M3, M2, L3, L2. M3: 683(44) vs 388(28) ns.
- Fig. 3 (p.13): ODMR for all samples and a 10 nm flake (H23).
- Figs. 4, 5 (p.14–15): pulse-error simulation; residual S_x = 0.34.
- Table II (p.18): hyperfine couplings; "Distance (nm)" 1.51 to 6.29.
- Fig. 6 (p.19): exact diagonalization; T1/e 0.6 µs (τ = 15 ns), 0.9 µs (τ = 20 ns).
- Table III (p.20): published densities. Fig. 7 (p.21): E-splitting model.
- Fig. 8 (p.24): (a) XY-8 at 3, 10, 70 nm; (b) DTWA for H2: interaction only T2 = 1.31 µs, β = 0.53; with nuclear term T2 = 0.41 µs, β = 0.83; (c) M2: 3.71 µs, 0.67; 0.61 µs, 0.94.
- Fig. 9 (p.27): Ramsey T2* ~10 ns, echo T2 ~70 ns (H3). Fig. 11 (p.29): spin-lock L3; normalized signal falls to ~0.5 by 4 µs.
- Fig. 12–13 (p.31): L3 (<1 ppm) C^XZ, C^XY and extracted C^XX (to ~0) and C^ZZ (plateau ~0.15, ~0.2 at 1 µs).
- Fig. 14–15 (p.32): H3, H2 extraction. Fig. 16 (p.33): spin-lock L3 vs H3; H3 ~0.25 at 1 µs, plateau ~0.2.
- Fig. 17 (p.33): long-time DTWA. Read at 300 dpi: C^ZZ(1 µs) ≈ 0.34 (H3), 0.58 (H2), ±0.03; t^-3/2 reached from ~30 µs (H3), t^-1 from ~300 µs (H2).
- Eqs. (65)–(68) (p.31): extraction coefficients for L3 and H3 only.

## 4. Methods
- Samples (every list): Table I of main text and supplement: L3, M3, H3, L2, M2, H2. Supplement Fig. 3 and Fig. 8 also use a 10 nm flake ("H23"/"intermediate"). Abstract: "few-layer" and "two- and three-dimensional ensembles". Figures show XY-8 for all six, DROID for L3, L2, M3, M2, transport for L3, H3, H2.
- h10B15N crystals, neutron irradiation, exfoliation on SiO2/Si, AFM. Confocal, 532 nm, ~1 µm spot, B_z ≈ 37 mT, Rabi 60–80 MHz, π pulse 6–8 ns.
- XY-8 with fixed τ0 (8–16 ns chosen), differential readout; first two XY-8 cycles excluded from fits; stretched-exponential fits.
- Densities from T2 via cluster DTWA (3D calibration A = 6.5e3 ns·ppm), 34% driven fraction, 850 ns nuclear rate subtraction.
- Disorder winding (τ = 35 ns), single XY-8 cycle quoted for Fig. 3b; spin-lock control for dynamic disorder; coefficient inversion for pulse errors.
- Left unstated: number of flakes/spots per sample; how error bars on data points and fit parameters were obtained; fit ranges beyond the first-N exclusion; τ0 used for each H sample; H2 spin-lock measurement; coefficients computed for H2 (H3's are applied, Sec. VI.C.3); temperature (room temperature not stated explicitly).

## 5. Supplementary material
Supplied (same PDF, pp.9–35). The main text's "[URL]" for it is a placeholder.

## 6. Data and code availability
No statement in the paper.

## 7. Headline claims
1. Dipolar-interaction dominated 2D spin dynamics demonstrated (abstract; tier 3).
2. Thickness below the mean defect spacing (abstract; tier 2).
3. XY-8 profile identifies H2 as strongly interacting and 2D (p.3–4; tier 3).
4. Autocorrelations distinguish conserved-spin transport from transverse decay (abstract; tier 2).
5. Transport substantially slower in 2D than in 3D (abstract; tier 2).

## 8. Open questions
- Q-1 (p.24) Why does the paper's own H2 simulation give β = 0.83, and interaction-only T2 (1.31 µs) longer than the nuclear 850 ns?
- Q-2 (p.11) Where is the τ0 dependence for H2 and H3?
- Q-3 (p.31) Why does the non-interacting L3 sample show the same C^ZZ > C^XX hierarchy?
- Q-4 (p.33) Was the dynamic-disorder factor measured for H2?
- Q-5 (p.10) Do flux and times give the stated fluences?
- Q-6 (p.18) Is Table II's distance column in nm?
- Q-7 (p.18) Is γe/(2π) ≈ 176 GHz/T correct?
- Q-8 (p.4, p.7) Do the signs of Eq. (2) and supplement Eq. (7) agree?
- Q-9 (p.21) Is the donor-to-vacancy ratio in Fig. 7 inverted relative to the text?
- Q-10 (p.4, footnote 57) 28, 27, 26 ppm and 34% vs 3/8: which values are used?
- Q-11 No text addressed to a reviewer or AI system was found.
