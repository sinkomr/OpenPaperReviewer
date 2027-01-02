# 05 Methods deep-dive

## Topic 1: Reflectivity, surfaces and Kramers-Kronig analysis

**What the paper does.** FTIR reflectivity with in-situ gold evaporation, 10 meV–1.2 eV, 5–300 K; synchrotron data 1.5–30 eV at 300 K; Hagen-Rubens and ω⁻⁴ extrapolations; as-grown surface (SM S1, S2).

**What standard practice requires.** Stated absolute accuracy and repeatability of R, and a sensitivity test of the extrapolations (unverified judgement).

**Assessment.** Sound: in-situ gold referencing; a three-surface comparison that shows polishing damage. Gaps: no uncertainty on R; cleaved and as-grown surfaces differ about two-fold in 1−R at 11 meV; the stated ranges leave 1.2–1.5 eV unmentioned; 300 K high-energy data are attached to every temperature; no extrapolation test is shown.

**Claims affected.** A-01, A-02, C-02, D-08, D-10, D-11.

**What would close it.** Repeat scans, a microscope measurement of a cleaved facet, and KKA with varied extrapolations.

## Topic 2: Extended Drude analysis

**What the paper does.** m*(ω) and 1/τ(ω) with n = 1×10²⁰ cm⁻³ from another study [C-003]; no ε∞, interband subtraction or 1/τ definition stated (p.4).

**What standard practice requires.** Removal of interband and high-frequency dielectric contributions, and n for the same crystals (unverified judgement; follows from σ = σ_Drude − iωε0(ε∞−1)).

**Assessment.** The low-energy order of magnitude of m* is robust. Calculation by the review: constant m* = 0.07 m0, 1/τ = 1.5 meV, ħωp(m0) = 0.3714 eV. Apparent values at 10 / 75 meV: ε∞ = 30: m* 0.070/0.076, 1/τ 1.50/1.79 meV; ε∞ = 60: 0.070/0.084, 1.50/2.17; ε∞ = 100: 0.070/0.098, 1.51/2.91 (1/τ defined with a fixed plasma frequency). The size of ε∞ (tens to about 100, estimated from the interband σ1 of Figs. 1–2) is an order-of-magnitude figure. So values near 10 meV are insensitive, while shape above about 40 meV, the 75 meV hump and the upturn are not.

**Claims affected.** D-02, D-06, D-07, D-08, D-09.

**What would close it.** Drude-Lorentz fit, subtraction of the Lorentz and ε∞ parts for data and theory alike, and Hall data on these crystals.

## Topic 3: Weyl interband analysis

**What the paper does.** Linear guide at 0.13–0.23 eV, converted to v_F (p.3); formula and N not stated.

**What standard practice requires.** Stated formula, N, tilt and Pauli-blocking threshold [C-001].

**Assessment.** Gap. N = 40 reproduces both quoted values (experiment slope 20×10³ Ω⁻¹cm⁻¹/eV gives 0.98×10⁵ m/s; theory slope 25×10³ gives 0.79×10⁵). The nodes of SM Table I are 131–174 meV above E_F.

**Claims affected.** C-06, C-07, C-08, C-11, C-12.

**What would close it.** Band- and k-resolved calculated σ1 and node energies for these crystals.

## Topic 4: Band calculations and comparison

**What the paper does.** DFT, DFT+DMFT (CTQMC and Hubbard-I), molecular-field FM.

**What standard practice requires.** Same quantities, temperatures and broadening for theory and experiment (unverified judgement).

**Assessment.** Sound: two impurity solvers, a non-magnetic analogue, and parameters fixed from elemental Ce rather than fitted to the spectra. Gaps: temperature and broadening of Figs. 2–3 unstated; Fig. 4 theory at 58–348 K against data at 5–300 K with different energy ranges; claims of similarity have no residuals.

**Claims affected.** B-01, B-05, C-03, D-06, D-08.

**What would close it.** Difference spectra and stated calculation settings.

## Topic 5: Samples, consistency and availability

**What the paper does.** Flux-grown crystals; no characterization (TC, n, ρ) of these crystals reported.

**What standard practice requires.** Sample characterization and a data statement [core cards].

**Assessment.** Gap: no data or code statement; supplement link is a placeholder; Fig. 1 legend colours do not match the curves (green is plotted, orange is listed). SM S3 and p.3 give opposite emphasis on near-E_F splitting.

**Claims affected.** C-10, D-02.

**What would close it.** Characterization data, corrected legend, deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on derived values | departs | C-07; Topic 2 |
| P-3 | Reflectivity calibration and repeatability | not enough detail to tell | Topic 1 |
| P-4 | Control without the effect | departs | D-11; C-02 |
| P-5 | Alternatives tested by measurement | departs | C-11; D-11 |
| P-6 | Processing described | departs | Topics 1–3 |
| P-7 | Robustness to processing | departs | A-01; Topic 2 |
| P-8 | Conclusions match results | departs | E-03, E-04 |
| P-9 | Independent support for headlines | complies | B-06, E-01 |
| P-10 | Internal consistency | departs | Topic 5; B-04 |
| P-11 | Numbers recomputable | not enough detail to tell | C-07 |
| P-12 | Samples and surfaces counted | departs | A-02 |
| P-13 | Pauli blocking and N | departs | C-06; Topic 3 |
| P-14 | Interband removal in extended Drude | departs | Topic 2 |
| P-15 | Carrier density on same crystals | departs | D-02 |
| P-16 | Like-for-like theory comparison | departs | Topic 4 |

P-9 "complies" applies to the 4f-localization claim; the fluctuation claim has one line of evidence.

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
