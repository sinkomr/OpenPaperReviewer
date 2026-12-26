# Phase 5: Methods deep-dive

## Topic 1: FTIR photocurrent spectroscopy as an absorption probe

**What the paper does.** Infrared photocurrent spectra of gated devices, measured at NSLS-II beamlines 22-IR-1 and 22-IR-2 (acknowledgments), are interpreted as absorption by hybridized electron-phonon states (p. 1). The method is cited to [41], and the details are deferred to the SM.

**What standard practice requires.** A photocurrent spectrum equals an absorption spectrum only if the responsivity is flat across the feature. The photocurrent mechanism (photothermoelectric or photovoltaic) and its dependence on D and n should be stated. The same Fano analysis in BLG used direct absorption [C-005]. The resolution, light source and polarization should be given for each data set.

**Assessment.** Gap (documentation). Over a window of a few meV the proxy is reasonable, and the large signal in Fig. 1(c) is not in doubt. But the main text gives no mechanism, resolution or polarization detail. The hBN out-of-plane LO frequency, 825 cm⁻¹ = 102.3 meV [C-013], lies inside the window. Near it the hBN dielectric response varies rapidly, which can modulate the local field and hence the responsivity.

**Claims affected.** A-02, B-05, B-07.

**What would close it.** A statement of the photocurrent mechanism, the resolution, the polarization, and a comparison of the line shape with a direct transmission or reflection measurement on the same stack.

## Topic 2: Spectral resolution against fitted widths

**What the paper does.** It reports fitted γ of about 0.5-1.0 meV (4-8 cm⁻¹) and shifts of about 0.2-1 meV (Fig. 3b). It uses γ0 = 0.12 meV (about 1 cm⁻¹) as the intrinsic width. The resolution is not given in the main text.

**What standard practice requires.** Widths not much larger than the resolution should be fitted with the instrument response, or the resolution should be shown to be negligible. Kuzmenko et al. note that a 10 cm⁻¹ resolution limit inflated their fitted linewidths [C-006]. Li et al. used 0.25 meV resolution [C-007].

**Assessment.** Gap. Without the resolution, it cannot be said whether γ0 = 0.12 meV is an intrinsic width or partly absorbs the instrument contribution. The D-dependent part of γ (about 0.2-0.5 meV) is larger than any constant offset, so the trends (B-06) survive. The absolute γ values and γ0 are uncertain.

**Claims affected.** B-06, C-05, D-05.

**What would close it.** The FTIR resolution used for each data set, and fits convolved with the instrument function.

## Topic 3: Background removal and Fano fitting

**What the paper does.** A "smooth background" is removed before fitting Eq. (1) (Fig. 1 caption, p. 2), with the procedure in the SM. Fits are shown for Fig. 1(d) and Fig. 4(d). Error bars appear in Fig. 3(b), with no statement of how they were obtained. q, Ae and the tBLG γ have no uncertainties.

**What standard practice requires.** State the background function and fit window, show residuals, give the parameter uncertainties and correlations, and test the sensitivity to the background choice. Tang et al. state their background as a third-order polynomial fitted outside a stated exclusion window [C-005].

**Assessment.** Gap. The fits in Fig. 1(d) visibly follow the data, but q in particular is sensitive to the background slope, and the sensitivity is not reported. Residual ripples of about 0.03-0.05 a.u., periodic over about 2-3 meV, remain in the fitted window. They may be interference fringes, which would also be absorbed by the background choice.

**Claims affected.** B-04, B-05, B-06, C-05.

**What would close it.** The background function and window, residual plots, and γ, EΩ and q recomputed for two or three alternative backgrounds.

## Topic 4: Controls and the activation route of the ZO mode

**What the paper does.** One moiréless TLG device (Fig. 1c), the earlier BLG device of [41] (not shown), and the D dependence of the aligned device.

**What standard practice requires.** A null control matched in hBN thickness, gate and contact geometry, D, n and temperature. A band assignment that considers the modes near the energy and the routes by which they could become active. Here, the IR-active out-of-plane polar mode with LO at 825 cm⁻¹ [C-013] is near the energy, and graphene-plasmon or contact near fields are known to make the ~820 cm⁻¹ out-of-plane mode visible in graphene/hBN without a moiré [C-009, C-014].

**Assessment.** Gap. The control shows the expected null, but the conditions are not documented. The alternative activation routes are not discussed or tested. This is the main reason B-07, B-05 and C-06 are Partially Supported. The D dependence and the model agreement are real evidence that graphene electrons are involved.

**Claims affected.** B-02, B-05, B-07, C-06, E-01, E-03.

**What would close it.** A matched aligned/non-aligned pair measured identically, a polarization or spatial dependence excluding contact and edge near fields, and an explicit discussion of the bulk-hBN mode symmetry.

## Topic 5: The EPC model and its parameters

**What the paper does.** A tight-binding TLG/hBN model with a static moiré potential [18, 55-58], EPC matrix elements, and the renormalized phonon width and energy. The magnitude is set by one free parameter η; γ0 = 0.12 meV and E0 = 101.93 meV; the D-to-Δ mapping is in the SM (pp. 3-4).

**What standard practice requires.** State which parameters were fitted, give their uncertainties and a goodness of fit, and give enough model detail (or code) to reproduce the curves. Ideally, compare the fitted η with an independent estimate.

**Assessment.** Sound in design, with a gap in reporting. Using one η for both the width and the shift is a meaningful constraint, and the shape agreement over |Δ| ≈ 40-100 meV is good. The lack of data at |Δ| < 40 meV leaves the model's most distinctive prediction, the γ minimum, untested. Whether γ0 and E0 were fitted is not stated. The model's absolute scale is not predicted, so "quantitatively" overstates the result (C-07).

**Claims affected.** C-02, C-04, C-05, C-07.

**What would close it.** The fitted parameter list with uncertainties, an independent estimate of η, the D-to-Δ mapping, and data at small |Δ|.

## Topic 6: Device characterization and replication

**What the paper does.** One aligned TLG/hBN device (λM ≈ 14.5 nm, cited to [11]), one moiréless TLG device, one tBLG device (1.8°, hBN alignment unknown), and MLG/hBN devices in the SM. Fabrication sites are named. No transport characterization of the TLG device is shown in the main text, and no device count is given.

**What standard practice requires.** λM and θ measured on the finished device from full-filling densities, with their uncertainties and homogeneity. The number of devices made, measured and showing the effect.

**Assessment.** Gap. The tBLG superlattice gaps are shown (Fig. 4b) and are consistent with small-angle tBLG [C-017], but the angle's derivation is not given. Each configuration rests on one device in the main text.

**Claims affected.** A-01, A-03, D-03, D-06, E-04.

**What would close it.** The transport data of the TLG device, the gate capacitances, and a device table.

## Topic 7: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The SM is referenced with a placeholder URL. The arXiv page has no ancillary files, and the journal page (doi:10.1103/jvzb-xh9d) was not reachable.

**What standard practice requires.** Data for the main figures in a repository, and the model code or a full specification.

**Assessment.** Gap. Five claims are Cannot Evaluate in this review, mainly because of the missing SM.

**Claims affected.** A-01, C-03, C-04, D-02, D-03.

**What would close it.** Posting the SM and the data to arXiv or a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | departs | Topic 5; C-02, C-03 |
| P-3 | Same value everywhere | departs | A-01 (14.5 vs 15 nm in [11]); D-05 |
| P-4 | Derived numbers recomputable | not enough detail to tell | A-03, D-05 |
| P-5 | Figures show what text says | complies | B-01, C-02, D-04 |
| P-6 | Separate measurements distinct | complies | B-01 (Fig. 1d traces differ) |
| P-7 | Null control present | complies | B-02 (documentation gap in Topic 4) |
| P-8 | Protection against expectation | not applicable | none |
| P-9 | Alternatives tested by measurement | departs | B-05, B-07, C-06; Topic 4 |
| P-10 | Tier-3 evidence strength | not applicable | no tier-3 claims; E-01 |
| P-11 | Independent lines of evidence | departs | C-06 (line shape, D dependence and model all from one device) |
| P-12 | Conclusions match results | departs | C-06 ("confirm"), C-07 ("quantitatively", "established"), E-06 |
| P-13 | Values beyond limits | complies | E-02 |
| P-14 | Processing steps described | departs | Topic 3 |
| P-15 | Unprocessed data shown | complies | Fig. 1(c); B-01 |
| P-16 | Robust to processing | not enough detail to tell | B-04, B-05; Topic 3 |
| P-17 | Number of samples stated | departs | B-02, D-03; Topic 6 |
| P-18 | Effects with uncertainties | departs | B-06, D-05 |
| P-19 | Analysis choices disclosed | departs | C-05 (no data at small Δ), D-07 |
| P-20 | Scatter fits measurement | complies | B-06 |
| P-21 | Uncertainty stated | departs | A-01, D-05 |
| P-22 | Uncertainty carried through | departs | C-04, C-07 |
| P-23 | Instrument calibration | not enough detail to tell | A-02; Topic 1 |
| P-24 | Twist/alignment determined | not enough detail to tell | A-01, A-03 |
| P-25 | Twist homogeneity | not enough detail to tell | A-01, D-06 |
| P-26 | Dielectric environment stated | departs | B-02; Topic 4 |
| P-27 | Resolution vs widths | not enough detail to tell | Topic 2; B-06 |
| P-28 | Background and band fitting | not enough detail to tell | B-04; Topic 3 |
| P-29 | Band assignment vs allowed modes | departs | B-07 |
| P-30 | Polarization stated | not enough detail to tell | B-03, B-07 ("in-plane" only) |
| P-31 | Photocurrent proportional to absorption | not enough detail to tell | A-02; Topic 1 |
| P-32 | Out-of-plane fields, Reststrahlen edge | departs | B-07, B-05; Topic 4 |
| P-33 | IR geometry and optical effects | not enough detail to tell | Topic 3 (possible fringes) |
| P-34 | Carrier density and D from gates | not enough detail to tell | A-03, C-04 |
| P-35 | Fit model stated and justified | complies | B-04 (Eq. 1; background in SM) |
| P-36 | Parameter correlations | not enough detail to tell | B-04 |
| P-37 | Residuals and goodness of fit | departs | B-04, C-05 |
| P-38 | Fixed parameters stated | departs | C-05 (γ0, E0) |
| P-39 | Fit uncertainty method | departs | B-06; Topic 3 |
| P-40 | Resolution accounted for | not enough detail to tell | Topic 2 |
| P-41 | Region the beam sees | not enough detail to tell | Topic 1 (spot vs 3-µm device) |
| P-42 | Instrument configuration reported | departs | Topic 1 |
| P-43 | Device yield | departs | B-02, D-04; Topic 6 |
| P-44 | Variation related to properties | not enough detail to tell | D-03 |

## Effect on verdicts

No verdict changed.
