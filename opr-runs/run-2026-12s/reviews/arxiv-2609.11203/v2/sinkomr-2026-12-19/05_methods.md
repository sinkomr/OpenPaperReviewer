# Phase 5: Methods deep-dive

## Topic 1: Raman measurement and sample temperature

**What the paper does.** HR-800 single spectrometer, back-scattering, 632.8 nm, 1800 g/mm, resolution ≈ 1 cm⁻¹, power "~3-4 mW to avoid local heating", ST-500 He flow cryostat, "temperature stability of 0.1 K" (p. 3). Peak positions come from Lorentzian fits, with error bars drawn in Figs 2, 3 (p. 5). The stack was measured at 532 nm on a WITec system (p. 3).

**What standard practice requires.** Temperature-dependent Raman studies near a transition normally state the spot size, report a power series to exclude heating, and distinguish the controller's set point from the sample temperature. These are standard practice, not tied to a single source (unverified judgement).

**Assessment.** Gap. The Raman peak positions are precise (scatter ≈ 0.02-0.05 cm⁻¹ above T*) and the TN anomaly appears at the magnetometry TN, which is evidence that the temperature axis is good near 40 K. Nothing tests the temperature scale near 100-130 K, which is where T* is placed; 3-4 mW at 632.8 nm on an absorbing crystal is high. The stack measurement has no stated power, cryostat or resolution.

**Claims affected.** A-06, B-02, B-06, E-04, E-06, E-07.

**What would close it.** A Raman series at 100-130 K for two powers differing by ten, and the spot size.

## Topic 2: The anharmonic reference and the definition of T*

**What the paper does.** Eq. 1 and 2, the Balkanski three-phonon forms, are fitted to frequency and width; the departure of the data from the curve defines T* (pp. 5-6). The fit window, the parameters (ω(0), A, Γ0) and their uncertainties are not given. T* is 120 K in the abstract, 130 K on p. 5, and marked at ≈ 110-148 K in other figures.

**What standard practice requires.** A deviation temperature is defined by a stated criterion, with a fit window that does not include the region of the deviation, and with a fit-window sensitivity test (Phase 1 P-9, P-11, P-25; benchmark Balkanski et al., C-010, metadata only). The intrinsic term should be supplemented by a volume term when thermal expansion is not negligible (P-24; unverified judgement).

**Assessment.** Gap. The residuals in Fig. S6 are informative, since they show a scatter of ≈ 0.05 cm⁻¹ and resolve the departure below ≈ 90-100 K; the paper's T* of 120-130 K is not what these residuals show. A volume term is absent although the paper itself invokes a lattice anomaly near 130 K (p. 14).

**Claims affected.** B-02, B-06, B-07, F-01.

**What would close it.** The fit window and parameters, a stated criterion, and the same analysis with a volume term computed from measured lattice parameters.

## Topic 3: The spin-phonon model (Eq. 3 and Table 1)

**What the paper does.** Δω = -λ S² φ(T), φ = (1 - T/TN)^γ, S = 3/2; λ for 12 modes in Table 1 (pp. 6, 9); fits in Fig. S6.

**What standard practice requires.** The Lockwood-Cottam and Granado treatments use the spin-spin correlation function and are applied to the ordered phase, with the order-parameter exponent and the ordering temperature stated [C-011, metadata only; C-012, abstract only: it gives a theory of spin-dependent phonon-frequency shifts in the rutile antiferromagnets MnF2 and FeF2, not the details stated here, which are unverified].

**Assessment.** Gap. The curves in Fig. S6 reach zero at ≈ 100 K (B1, B3, A3, A6, A11) or ≈ 50 K (A8, A9), not at TN, and γ is not given. The formula is zero above TN, so it cannot describe a spin-phonon term at T*; the relation λ = (1/2μω) ∂²J/∂u² printed with Eq. 3 does not match the units. The ordering of the low-temperature shifts is sound.

**Claims affected.** B-04, B-06, B-08.

**What would close it.** The onset temperature and γ per mode, with the fit uncertainty, and the correct form for a short-range correlation function above TN.

## Topic 4: Magnetometry and the Curie-Weiss analysis

**What the paper does.** SQUID-VSM, 100 Oe (ZFC) and 2 T, H ⊥ c (pp. 3, 5, S3). A straight line in 1/χ is fitted at high temperature; the departure at ≈ 120-130 K is called T* (Fig. 1f inset).

**What standard practice requires.** Report C, θ and the fit window and test the departure temperature against the window [C-013, abstract only: a tutorial on Curie-Weiss analysis; the specific practice is unverified judgement].

**Assessment.** Gap. The figure supports the departure. The constants and window are not given, and the same departure temperature is used as an independent anchor for T* in the other probes without a test of its window dependence. The measurement is sound for TN.

**Claims affected.** A-03, A-04, F-01.

**What would close it.** C, θ, window and a sweep of the window.

## Topic 5: Transport and photoconductivity

**What the paper does.** Four-probe R(T) on cooling at 0.1 µA (Keithley 2450 and 2182A); two-probe I-V (±10 V) in the dark and under 2 mW at 632.8 nm; the photocurrent at -10 V is plotted for 12 temperatures (pp. 3, 9, 10, S7).

**What standard practice requires.** Sample geometry and contact material, I-V linearity at the measuring current, a check that a resistance plateau is not an instrument limit, and, for photoconductivity, a bias-independent measure or a four-probe geometry when contacts are non-linear (unverified judgement).

**Assessment.** Gap. The R(T) curve is smooth and shows the kink near 110-140 K; the dark current is low and measured with a nanovoltmeter. The non-linear, asymmetric two-probe I-V curves of Fig. S7 mean the photocurrent at one bias mixes contact and bulk; there are no points between 100 and 150 K; and one sample and one run were measured.

**Claims affected.** C-02 to C-07, F-01.

**What would close it.** Dimensions and contacts, I-V at several temperatures, a second sample, and a denser photocurrent series.

## Topic 6: PL and the Huang-Rhys analysis

**What the paper does.** Gaussian decomposition of PL spectra at 40, 120, 300 K shown and S(T) from I(0-1)/I(0-0) for 14 temperatures (pp. 10-11, Fig. S11). The PL experiment is not described in Sec. 2.

**What standard practice requires.** A vibronic analysis uses resolved components, spacing consistent across the series, uncertainty on the intensity ratios, and a Franck-Condon relation written consistently [C-014, abstract only: Huang-Rhys theory for localized centres with lattice relaxation; the specific practice is unverified judgement]. A change in a PL ratio across a temperature at which the emission mechanism changes (phosphorescence to fluorescence [C-001]) must be separated from a change of coupling.

**Assessment.** Gap. The spectra are shown with their fits, which is good, and the observation that the structure resolves on cooling is consistent with [C-001]. The 300 K decomposition (components 87 meV apart) and the overlap of 50 meV-wide Gaussians at 29 meV spacing mean that S is not a measured Huang-Rhys factor across the series; the printed formula has an extra e^(-S); there are no methods.

**Claims affected.** D-03 to D-07.

**What would close it.** The experimental conditions, temperature-resolved separation of the phosphorescence and fluorescence bands, and S with uncertainties from fits of equal constraint.

## Topic 7: Structure and local-structure probes

**What the paper does.** θ-2θ XRD, HAADF-STEM, EDS at room temperature; Cr L-edge XAS at two temperatures; no temperature-dependent structural data of its own (pp. 3-4, S2, S8).

**What standard practice requires.** A claim of a local lattice distortion at a temperature normally rests on a temperature-dependent structural probe, or on a series of local-structure spectra with simulation.

**Assessment.** Gap relative to the claim. The room-temperature characterization is sound and shows an ordered crystal. The structure at T* is not measured; the only structural premise is a reference whose full text I could not read (G-05).

**Claims affected.** A-01, A-02, B-07, C-08, C-09.

**What would close it.** Temperature-dependent XRD or EXAFS on the same crystals.

## Topic 8: The heterostructure experiment

**What the paper does.** One stack of ≈ 96 nm In2Se3 on ≈ 42 nm CrPS4 on SiO2; Raman at 10-300 K at the overlap and at an isolated In2Se3 region; the In2Se3 modes are fitted with the same anharmonic form (pp. 11-14, S9, S10).

**What standard practice requires.** An interface effect is shown against a control with the same layers and a non-magnetic partner, on more than one device, with the magnetic layer's own response tracked (P-36 to P-39; unverified judgement).

**Assessment.** Gap. The measurement itself is clear (the isolated flake is a useful reference for the same laser and the same cryostat run), and the isolated region follows its curves. The stack has no control, one device, no tracking of the CrPS4 modes in the stack, and a thickness at which the interface contributes ≲ 1% of the probed volume (E-07).

**Claims affected.** E-03 to E-09, F-05.

**What would close it.** A control stack, a second stack, a thin In2Se3 flake, and CrPS4 modes in the stack.

## Topic 9: Statistics, replication and uncertainty

**What the paper does.** Error bars are drawn on Raman positions and widths; none on T*, λ, S (the small bars of Fig. 5f are undefined) or the photocurrent; one crystal per technique is implied; one stack. No statistical test appears.

**What standard practice requires.** Sample count, uncertainty on every headline quantity and a statistic for a claimed departure (Phase 1 P-3, P-20, P-21; unverified judgement).

**Assessment.** Gap. The Raman positions are quoted with the scatter one expects from a good fit; the headline quantities (T*, λ, S) and the stack departures have no uncertainty.

**Claims affected.** B-02, B-04, D-03, E-04, E-06, E-08.

**What would close it.** Uncertainties on T*, λ and S and a residual-versus-scatter test for the stack.

## Topic 10: Availability

**What the paper does.** No data or code statement. The supplement is bound in (Figs S1-S11 and Table S1), so every item the text cites is available.

**What standard practice requires.** A statement of where the data are, or why not (standard practice; unverified judgement).

**Assessment.** Gap for data; sound for supplementary completeness.

**Claims affected.** none.

**What would close it.** A data statement and a repository entry for the spectra and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 10 |
| P-2 | Analysis repeatable | departs | Topics 2, 3, 6 |
| P-3 | Uncertainty on quantities | departs | Topic 9; B-04, D-03 |
| P-4 | Uncertainty carried through | departs | Topic 9 |
| P-5 | Sample temperature calibrated | departs | Topic 1; A-06, C-08 |
| P-6 | Comparison where effect absent | departs | B-06, E-03, E-07 |
| P-7 | T* fixed in advance | not enough detail to tell | Topic 2; B-02 |
| P-8 | Alternatives excluded by measurement | departs | B-06, D-05, E-07 |
| P-9 | Processing steps described | departs | Topic 2 |
| P-10 | Raw beside processed data | complies | Figs S4, S7, S10, S11; D-02 |
| P-11 | Robustness to fit choices | departs | Topic 2; A-04 |
| P-12 | Tier-3 evidence strength | departs | E-07, F-03 |
| P-13 | Independent lines of evidence | departs | F-01, C-09 |
| P-14 | Conclusions match results | departs | F-03, F-05, E-09 |
| P-15 | Values beyond limits | not enough detail to tell | D-07 |
| P-16 | Same values everywhere | departs | A-03, B-02, F-01 |
| P-17 | Numbers recomputable | departs | D-03, D-06 |
| P-18 | Figures show what text says | departs | B-01, C-02, C-03 |
| P-19 | Separate panels, separate data | complies | E-06 (fit curves differ); no duplicate panels found |
| P-20 | Number of independent samples | departs | Topics 5, 8, 9 |
| P-21 | Effect sizes with uncertainty | departs | E-04, E-06 |
| P-22 | Analysis choices disclosed | departs | B-01, B-05 |
| P-23 | Scatter fits the measurement | not enough detail to tell | D-03, E-04 |
| P-24 | Thermal-expansion term | departs | B-06, B-11, G-05 |
| P-25 | Criterion for deviation | departs | B-02, B-06 |
| P-26 | Model used within range | departs | B-04 |
| P-27 | All modes treated alike | departs | B-01, B-05 |
| P-28 | Laser-power check | departs | A-06 |
| P-29 | S from resolved, assigned progression | departs | D-03 |
| P-30 | Mode symmetry and plausible S | departs | D-06, D-07 |
| P-31 | Other origins of PL structure | departs | D-05, D-01 |
| P-32 | Transport details and limits | departs | C-02, C-07 |
| P-33 | Temperature sampling and contacts | departs | C-03, C-05 |
| P-34 | Curie-Weiss constants and window | departs | A-04 |
| P-35 | Departure tied to short-range order | not enough detail to tell | A-04 |
| P-36 | Control stack | departs | E-03, E-07 |
| P-37 | Interface fraction | departs | E-07 |
| P-38 | Strain mechanism excluded | departs | E-07 |
| P-39 | CrPS4 modes in the stack | departs | E-07 |

## Effect on verdicts

No verdict changed.
