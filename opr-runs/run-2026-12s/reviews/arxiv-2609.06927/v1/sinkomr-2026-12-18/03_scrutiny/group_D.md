# Group D: Self-trapping and exciton–phonon coupling

Supplementary Note 4 (calculation details) and Fig. S12 (temperature-dependent spectra) are not supplied. Quantities below were read from the 400 dpi crops of Fig. 3d, 3e and recomputed (readings ±4 meV on FWHM, ±0.02 eV on energies): the plotted ground-state curve of Fig. 3d is a parabola E = ½ω²Q² with E = 0.40 eV at Q = 3.2 Å·amu^1/2, which gives ħω ≈ 18 meV (17 to 19.5 for the reading uncertainty); with E_d = 401 meV and S = 18.3 the implied ħω is 21.9 meV. The excited-state minimum is at ≈ 1.40 eV (Fig. 3d, E_st = 70.9 meV below the Q = 0 value ≈ 1.47 eV), so the vertical gap above the ground-state curve at the excited-state minimum is 1.40 − 0.40 ≈ 1.00 eV (±0.05 eV). For the linewidth data, FWHM ≈ 138 meV at 80 K and ≈ 195 meV at 180 K, so FWHM² rises by a factor 2.0 (1.9 to 2.1) between 80 and 180 K; the classical limit of the model is 180/80 = 2.25.

### D-01: Self-trapping can raise PLQY

**Claim (verbatim).** "The self-trapped states can strongly suppress nonradiative recombination pathways, thereby significantly enhancing the PLQY" (p. 5)

**Check.** Cited to [30]; ref. [29] (C-007) reports 86 ± 5% quantum efficiency from self-trapped excitons in Cs2(Ag,Na)InCl6 and [28] (C-003) reports almost 100% efficiency of a self-trapped interface band in twisted hBN. The general statement that self-trapped excitons can be efficient emitters is therefore supported. [30] was not opened; the statement is textbook-level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Efficient self-trapped-exciton emission is documented in the sources opened; general statement.

### D-02: Self-trapped excitons emit efficiently even where transitions are forbidden

**Claim (verbatim).** "self-trapped excitons can exhibit broadband and highly efficient radiative emission even in systems where conventional excitonic transitions are optically forbidden" (p. 5)

**Check.** Cited to [28] (C-003): in that work (twisted hBN, an indirect-gap material) the self-trapped interface emission reaches almost 100% efficiency, but the paper does not discuss momentum conservation or forbidden transitions. [29] (C-007) does report brightening of a parity-forbidden transition in a self-trapped state, through a change in the wavefunction parity, not through momentum relaxation. The statement holds for parity-forbidden transitions with [29]; for momentum-indirect ones it has no support in the sources opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-007
- **Would settle it:** A source showing self-trapping brightening of a momentum-indirect transition in a layered system.
- **Summary:** Sources show efficient STE emission and parity brightening, not momentum relaxation.

### D-03: Localization delocalizes the wavefunction in momentum space and makes the transition quasi-direct

**Claim (verbatim).** "Such real-space localization of the self-trapped IX inevitably introduces a strong delocalization of the wavefunction in momentum- … enabling quasi-direct radiative recombination of our momentum-indirect IX" (p. 5 to 6, Fig. 3a, b)

**Internal evidence.** Fig. 3a, b are schematics. No momentum-space wavefunction, matrix element or oscillator strength is calculated and no measurement addresses it. Order-of-magnitude check (Phase 7 version): the mismatch between the MoSe2 K point and the perovskite Γ point is Δk = 4π/3a = 1.26 Å⁻¹ (a = 3.317 Å, Methods). A localized envelope of rms width σ_x has σ_k = 1/(2σ_x), and the weight at Δk depends on the envelope shape: for a Gaussian with σ_x = 5 Å it is ≈ 2 × 10⁻³⁵, for σ_x = 2 Å ≈ 3 × 10⁻⁶ and for σ_x = 1 Å ≈ 0.04; for a 2D exponential envelope exp(−r/a) with a = 5 Å it is (1 + Δk²a²)⁻³ ≈ 1.5 × 10⁻⁵ and with a = 2 Å ≈ 2.5 × 10⁻³. If the hole's momentum is taken modulo the perovskite lattice (a = 8.6 Å, G ≈ 0.73 Å⁻¹, umklapp), the residual mismatch is 0.2 to 0.45 Å⁻¹ for any twist and the Gaussian weights for σ_x = 5 Å are 10⁻⁵ to 10⁻². The estimate therefore cannot decide for or against the mechanism: it shows that the claim is quantitative (the weight depends steeply on size, shape and lattice) and that the paper does not test it. Random twist (A-11) with unchanged IX emission also suggests that momentum selection at this incommensurate interface is weak whether or not the exciton is self-trapped.

**Literature.** Cited to [31] (C-014). Phase 7 read its abstract (Crossref record): an electron-beam apparatus, and "laser operation of indirect crystal (x > xc) made quasidirect by the N trap" in GaAsP:N, an isoelectronic trap. This is a precedent that localization at a trap makes an indirect-gap crystal quasi-direct, in a defect-bound system with atomic-scale localization; the abstract does not discuss momentum space and the full text was not read. [29] (C-007) reports parity brightening, not momentum.

**Alternatives.** The high PLQY can come from suppressed non-radiative loss without any rise in radiative rate: with PLQY 0.352 and τ = 43 ns the radiative rate is k_r ≈ 8 × 10⁶ s⁻¹ (radiative lifetime ≈ 120 ns), a slow rate (an order-of-magnitude figure: 43 ns is the longer of two components and η is a mean over devices); the paper reports no lifetime of the reference IX with which it could be compared (C-04).

**Standard practice.** A calculated radiative matrix element of the relaxed state against the unrelaxed one and a measured radiative rate (P-8, P-12, P-27); neither is given.

**Strongest reading.** The general principle is sound and has a precedent [31]: localizing an exciton in real space broadens its momentum distribution, and a localized trap can make an indirect crystal quasi-direct. That this broadening reaches the Γ–K mismatch of this interface, or raises the radiative rate, is not shown here. The authors can also reply that the claim is hedged ("plausible explanation", p. 6); but the Discussion (p. 7) goes on to "demonstrate a new material platform and radiative mechanism for IXs", so the hedge is not carried through.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, b (schematics); Methods p. 8; Fig. 1e; Fig. 2c; C-014
- **Would settle it:** A calculated oscillator strength for the relaxed and unrelaxed states, and measured radiative and non-radiative rates (lifetime with PLQY) against temperature.
- **Summary:** The principle of momentum broadening by localization has a precedent [31]; that it bridges the Γ–K mismatch and raises the rate here is asserted from a schematic.

### D-04: The calculation shows localized, self-trapped IX in MoSe2/PEA

**Claim (verbatim).** "the IXs in the MoSe2/PEA heterostructure are much more localized in real space, indicating the formation of self-trapped IXs, while the IXs in the WSe2/MoSe2 heterostructure behave more like delocalized free excitons" (p. 6, Fig. 3c)

**Internal evidence.** Fig. 3c shows electron and hole densities for the two structures; the hole density in MoSe2/PEA is concentrated at a few Pb–I sites in the perovskite layer. The calculation uses a periodic supercell of 19.85 × 8.74 Å (Methods), Γ-only ionic relaxation (a 1×1×1 k grid), and PBE with D3; the ROKS step (code, functional, convergence) has no entry in Methods and Note 4 is not supplied. In a periodic cell of that size a state localized inside the cell and a state delocalized over the crystal cannot be told apart: the density within one cell is what is plotted, and the polaron interacts with its images 0.87 and 2.0 nm away. The size of the supercell used for WSe2/MoSe2 is not stated.

**Literature.** [32] (C-012) benchmarks ROKS for molecules (organic dyes); no periodic benchmark.

**Alternatives.** Hole localization in a Pb–I layer is expected even without lattice relaxation because of the narrow Pb–I valence band and the disorder of the organic cations; "self-trapping" needs a gain in energy from lattice distortion, which is the E_st of D-05, itself unverified.

**Standard practice.** A convergence of E_st and localization with cell size, with and without relaxation (P-27); not shown.

**Strongest reading.** In a small periodic cell the relaxed excited state of MoSe2/PEA has a more compact hole density than that of WSe2/MoSe2; whether this is self-trapping in the extended 2D crystal is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 3c; Methods p. 8; C-012
- **Would settle it:** E_st and localization length against supercell size (at least 3 × 3 the present cell) for both heterostructures, with the ROKS details.
- **Summary:** Compact hole density in a 2 nm cell does not distinguish self-trapping from cell-limited localization.

### D-05: E_st = 70.9 meV and E_d = 401 meV

**Check.** The values match Fig. 3d (E_st ≈ 1.47 − 1.40 = 0.07 eV; E_d ≈ 0.40 eV, read). They depend on Note 4 (not supplied) and on the unlisted ROKS settings. A reading of Fig. 3d shows that, with E_d = 401 meV at the excited-state geometry, the calculated vertical emission energy is ≈ 1.00 eV (the excited-state minimum at ≈ 1.39 to 1.40 eV minus the ground-state curve at 0.40 eV) and the Stokes shift of the plotted curves ≈ E_d + E_st ≈ 0.47 eV (absorption at Q = 0, 1.47 eV); the paper does not compare these with the observed 1.45 eV band (D-11), which coincides with the calculated absorption energy.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Supp. Note 4 not supplied
- **Would settle it:** Supplementary Note 4 with the ROKS set-up and convergence tests.
- **Summary:** Energies match the figure; their reliability depends on missing calculation details.

### D-06: S = 18.3 confirms strong coupling

**Claim (verbatim).** "a Huang–Rhys factor of S = 18.3 confirms the strong exciton–phonon coupling in the MoSe2/PEA heterostructure" (p. 6, Fig. 3d)

**Internal evidence.** The text does not say how S was obtained from the calculation. The plotted curves give E_d = 401 meV for the ground state at the excited-state geometry and a ground-state curvature ħω ≈ 18 meV (the figure), whence S = E_d / ħω ≈ 22 (reading ±15%) or, using 18.3, ħω = 21.9 meV. Either way the calculated effective mode energy is ≈ 18 to 22 meV, about 1.6 to 1.9 times the fitted 11.3 meV (D-07). A calculated S of this size follows from E_d being large; "confirms" overstates a model output that has not been compared with experiment on any independent quantity (the emission energy differs by 0.45 eV, D-11).

**Literature.** [17] and [33] are the definitions; not opened.

**Alternatives.** The size of E_d depends on the strong localization imposed by a small cell and the PBE description of the Pb–I lattice (D-04).

**Standard practice.** Report the mode energy used and compare the computed Stokes shift or emission energy with experiment (P-27).

**Strongest reading.** The calculation gives a large relaxation energy (E_d ≈ 0.4 eV) for a localized state, equivalent to S ≈ 18 to 22 for an effective mode of 18 to 22 meV; no independent confirmation is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** The mode energy used for S, and the computed emission energy and linewidth against the data.
- **Summary:** A large calculated E_d is shown; "confirms" overstates it and its implied mode energy is 1.6 to 1.9 times the fitted one.

### D-07: S exceeding 18 from both experiment and calculation

**Claim (verbatim).** "Both experiment and calculation reveal a Huang–Rhys factor exceeding 18 for the IX, evidencing strong exciton–phonon coupling" (p. 3, p. 6, Fig. 3d, e)

**Internal evidence.** Fig. 3e: the IX_T/P linewidth rises from ≈ 138 to ≈ 195 meV between 80 and 180 K, the IX_T/T from ≈ 45 to ≈ 48 meV over the same range (read), so IX_T/P broadens far more with temperature; this is a robust observation. The fit to FWHM = 2.36 √S ħω √coth(ħω/2k_BT) gives S = 18.1 ± 2.6 and ħω = 11.3 meV (no uncertainty). The model has no inhomogeneous term and the window is 80 to 180 K, never below ħω/2k_B in temperature. In the classical limit the slope d(FWHM²)/dT = 11.1 S ħω k_B fixes S·ħω ≈ 190 to 200 meV from the data (189.8 meV² K⁻¹ from the end points, 181 meV² K⁻¹ by regression through all eleven points; the fit itself gives 204 meV); S then follows from ħω, which only the curvature (ratio 2.0 against 2.25 classical, 1.93 for 11.3 meV, 1.51 for 22 meV) sets. A least-squares refit of the eleven IX_T/P points digitized from Fig. 3e (Phase 7) reproduces the paper's S = 18.1 and ħω = 11.3 meV (scatter 2.4 meV) and constrains ħω to 10 to 12.5 meV (1σ) or 8.5 to 14 meV (2σ), i.e. S ≈ 16 to 21 (1σ) or 14 to 25 (2σ); with a free inhomogeneous term ħω is bounded above (≲ 11 meV at 1σ) and S below (≳ 18). "Exceeding 18" is the central value of 18.1 ± 2.6, not a lower bound, and the statistical range is narrower than the model dependence (single mode, no inhomogeneous term, 80 to 180 K only). The calculated value 18.3 uses a mode of ≈ 18 to 22 meV, which the measured curvature excludes (it would give FWHM 230 meV at 80 K, against 138 meV measured); the agreement of 18.3 with 18.1 comes from two different mode energies. The relaxation energy from the experiment (S·ħω ≈ 0.2 eV) is half the calculated E_d (0.40 eV).

**Literature.** The equation is attributed to [29] (C-007; the equation itself could not be checked). The comparison benchmark [35], [36] is D-08.

**Alternatives.** An inhomogeneous or disorder-driven width plus ordinary thermal broadening (acoustic phonons, thermal population of a distribution of localized states) gives a rise with temperature; a three-parameter fit would give a smaller S. A strongly broadened interface state of a disordered stack (large reorganization energy of the organic cations) is also described by large S without self-trapping.

**Standard practice.** An independent S (sidebands, Stokes shift) and a fit with the uncertainty on both parameters (P-26); neither is given.

**Strongest reading.** The IX_T/P linewidth broadens by about 57 meV between 80 and 180 K, far more than IX_T/T; read with the single-mode homogeneous model this gives S·ħω ≈ 0.2 eV and S of about 14 to 25 (2σ); the calculation's S uses a different mode energy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 3e; C-007
- **Would settle it:** The linewidth down to 5 to 10 K with an inhomogeneous term, and an independent S (phonon sideband or Stokes shift), with the calculated ħω.
- **Summary:** Strong temperature broadening is real; S ≈ 18 depends on an assumed single mode and the calculated S uses a different mode energy.

### D-08: S = 0.4 for WSe2/MoSe2 is consistent with earlier values

**Claim (verbatim).** "the same fitting of IXs in the WSe2/MoSe2 heterostructure gives a much smaller Huang–Rhys factor of 0.4, consistent with previously reported values and validating its weak exciton–phonon coupling nature" (p. 6, Fig. 3e)

**Internal evidence.** Fig. 3e: S = 0.4 ± 0.05, ħω = 29.4 meV, FWHM ≈ 45 to 54 meV between 80 and 220 K (read). The fit window is wider (to 220 K) than for IX_T/P.

**Literature.** [36] (C-001), the full text of which was opened, reports S = 3.1 ± 0.4 and 1.6 ± 0.2 for IX in MoSe2/WSe2 heterobilayers and writes that S greater than one "is indicative of strong e-p coupling, supporting our identification of IX-polarons". [35] (C-002; abstract and figure legends) reports S below 1 for a high-lying interlayer exciton in bilayer WSe2, a different system and state. The source cited for IX in MoSe2/WSe2 therefore describes strong, not weak, coupling. Re-read in Phase 7: the samples of [36] are hBN-encapsulated MoSe2/WSe2 stacks with twist angles of about 4.5°, 57° and 58.9°, measured at 4.2 to 7 K, and S comes from a multipeak fit of discrete phonon replicas. The two methods and sample types differ (replica intensities against a single-mode linewidth model at 80 to 220 K), so the numbers are not directly comparable; the characterization of the system is.

**Alternatives.** The small S from the linewidth model may reflect the large inhomogeneous width of an ensemble IX band (45 meV) hiding the thermal part, which applies to the model, not to the coupling itself.

**Standard practice.** A like-for-like benchmark (P-26).

**Strongest reading.** The linewidth of WSe2/MoSe2 IX is nearly temperature-independent (+3 meV from 80 to 180 K); the earlier literature opened describes the coupling of this exciton as strong, so the paper's "weak coupling" reference state is not supported.

**Severity (Phase 7 defence pass).** The authors can reply that [35] reports S < 1 for an interlayer exciton, that the S of [36] comes from another method, temperature and sample type, and that their contrast uses one model for both stacks. That reply does not rescue the sentence as written (it cites [36], which reports S > 1 and "strong e-p coupling" for this heterostructure), so the verdict stays Contradicted, with confidence lowered to Medium because the two S-values are not strictly comparable. It does limit the damage: the conclusion on p. 6 that "the strong exciton–phonon coupling of the IXT/P originates from the rich phonon modes of the 2D perovskite" rests on the same-model contrast of Fig. 3e and the mode energies (11.3 against 29.4 meV), which survive. Severity lowered from Major to Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 3e
- **Would settle it:** A linewidth analysis and a replica analysis of the same WSe2/MoSe2 device.
- **Summary:** The cited MoSe2/WSe2 work reports S of 1.6 to 3.1 and strong coupling, not weak coupling consistent with 0.4.

### D-09: Fitted phonon energies match specific modes

**Claim (verbatim).** "the average phonon energy obtained from the fitting for IXs in the MoSe2/PEA heterostructure is 11.3 meV (91 cm-1), matching the inorganic octahedral distortion modes of PEA, particularly the out-of-plane Pb–I bond stretching mode" (p. 6)

**Check.** ħω is the least constrained parameter of the fit: no uncertainty is given and the curvature allows about 8.5 to 14 meV (D-07, 2σ refit), i.e. 69 to 111 cm⁻¹. A single effective energy of a broad band is an average over modes and cannot single out one; no Raman spectrum of these samples is shown. The paper's own Raman reference [37] (C-015) was not readable. For the WSe2/MoSe2 value (29.4 meV, 237 cm⁻¹) the match to MoSe2 out-of-plane optical modes is reasonable but is made with the same precision. The assignment fits, and is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3e; C-015 (unverified)
- **Would settle it:** Raman or resonance Raman of the same heterostructure, with the fit uncertainty on ħω.
- **Summary:** A fitted 11.3 meV (about 8.5 to 14 meV allowed) is matched to a named mode without a test.

### D-10: The bright emission originates from self-trapping

**Claim (verbatim).** "the remarkably bright IX emission in our heterostructure originates from IX self-trapping, induced by strong exciton–phonon coupling arising from the soft lattice nature of the 2D perovskite" (Abstract; pp. 5 to 6, Fig. 3)

**Internal evidence.** For: a broad band (140 to 150 meV) that broadens strongly with temperature (D-07); a calculation with a large relaxation energy (D-04 to D-06); high PLQY (B-04). Against or unaddressed, each from the paper's own figures: (i) the calculated relaxed configuration emits at ≈ 1.00 eV (Fig. 3d) while the band is at 1.44 to 1.47 eV (Figs. 2a, 2d), 0.45 eV apart, and the calculated unrelaxed energy (1.47 eV) equals the observed peak; (ii) the calculated mode energy (18 to 22 meV) predicts a width of ≈ 230 meV at 80 K against ≈ 138 meV measured; (iii) the band blue-shifts by ≈ 60 meV with power (Fig. 2b) which a strongly localized state would not be expected to show; (iv) no standard self-trapping diagnostic is shown: a Stokes shift from IX absorption, a thermally activated detrapping with temperature-dependent PL intensity and lifetime, or a correlation of S with PLQY across the perovskites of Fig. 4; (v) k_r ≈ 8 × 10⁶ s⁻¹ is slow, so the PLQY could reflect suppressed non-radiative loss, which self-trapping would also cause but which other interface effects (spatial separation, passivation) would too.

**Literature.** [28] (C-003), [29] (C-007) support the general idea. [15] (C-005) reports an IX diffusion coefficient of about 10 cm² s⁻¹ in TMD/2D perovskite heterostructures, in tension with strong self-trapping (the system and temperature may differ).

**Alternatives.** A disordered charge-transfer exciton with a large reorganization energy (organic cations) and inhomogeneous broadening; defect-assisted recombination; each gives a broad, blue-shifting, temperature-broadening band. None is excluded by a measurement.

**Standard practice.** At least one independent diagnostic of self-trapping and agreement of the calculation with the data on emission energy and width (P-8, P-12, P-26, P-27); the paper words the claim as a suggestion ("We suggest", "plausible explanation").

**Strongest reading.** The MoSe2/PEA IX band shows strong, temperature-dependent exciton–phonon broadening (S·ħω ≈ 0.2 eV in a single-mode model) and a calculation points to a lattice-relaxed hole state; that this self-trapping produces the high PLQY is a hypothesis, with two quantitative disagreements between the calculation and the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 3d, 3e; C-003; C-005; C-007
- **Would settle it:** IX absorption (Stokes shift), temperature-dependent PL intensity and lifetime, and a comparison of calculated and measured emission energy and linewidth.
- **Summary:** Strong exciton–phonon broadening is shown; self-trapping as the origin of the brightness is a hypothesis with unresolved disagreements.

### D-11: Calculation and experiment consistently support self-trapping

**Claim (verbatim).** "both the theoretical calculations and experimental observations consistently support the self-trapped IX picture in the MoSe2/PEA heterostructure" (p. 6)

**Check.** Two numbers agree (S = 18.3 and 18.1). Others do not: the emission energy (≈ 1.00 eV calculated at the relaxed geometry against 1.44 to 1.47 eV observed), the mode energy (18 to 22 against 11.3 meV), the linewidth the calculated parameters give (≈ 230 against ≈ 138 meV at 80 K) and the relaxation energy (0.40 against ≈ 0.2 eV). The first agreement is not independent, since S depends on the mode energy that differs. The paper does not state or discuss these differences. Caution: absolute PBE/ROKS energies of this interface may be off by a few tenths of an eV; the paper does not make that argument.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3d, 3e
- **Would settle it:** A table of calculated against measured emission energy, linewidth, ħω and relaxation energy.
- **Summary:** One number agrees; emission energy, mode energy, width and relaxation energy do not.

### D-12: S = 18 is favourable, not excessive

**Check.** The sentence asserts that this S is "favorable" while "excessively large S values" lower PLQY ([34], not opened), but gives no S threshold or argument for placing 18.3 below it. Fig. 3d shows the excited- and ground-state curves do not cross within the plotted range (Q to 6.3), which would be an argument for slow non-radiative crossing but is not made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 (no argument offered)
- **Would settle it:** The crossing point and barrier from the calculated curves, with a stated threshold.
- **Summary:** The favourable range of S is asserted, not argued.

## Group D summary

- Verdicts: 1 Supported, 8 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-07, D-10
- Registry changes made in this phase: none
