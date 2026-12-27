# Phase 5: Methods deep-dive

Citation ids used: C-001 Vale et al. 2015; C-003 Shpyrko et al. 2007; C-005 Ye et al. 2013; C-006 Sharma et al. 2021.

## Topic 1: Samples and their characterization

**What the paper does.** Flux-grown Sr2IrO4 crystals (IrO2 + SrCO3 in SrCl2, 1:7, p. 2); powder from grinding crystals of the same batch (p. 3). Characterization is by the scattering experiments themselves: Rietveld at 300 K (Fig. 1f) and the magnetic ordering temperatures.

**What standard practice requires.** The number and size of crystals measured, their orientation and mosaic, and some independent check of composition or magnetic transition (magnetization, resistivity), because the (1 2 0) profile and the 2D component are sample-sensitive [C-001: a defect-related component above TN].

**Assessment.** Gap. Crystal size, number, mosaic, surface treatment and oxygen or Sr/Ir content are not stated; no independent magnetic or transport characterization. The agreement of TN from the powder (243.3 K) and the crystal (244 K) is a mild consistency check.

**Claims affected.** B-04, B-06, B-11, D-04, F-01.

**What would close it.** Magnetization of the same crystal, composition, crystal size and mosaic, and a second crystal.

## Topic 2: Resonant X-ray diffraction and critical scaling of the order parameter

**What the paper does.** Rocking curves of (1 2 0) and (3 2 4̄) at the Ir L3 edge (pp. 2 to 4; SM Figs. 2 to 4); integrated intensity with the highest-temperature value subtracted; fit with Eq. (3) of seven parameters over about 100 to 250 K; widths from two-peak decompositions; ξ = 2π/FWHM after instrument-resolution correction from the direct beam.

**What standard practice requires.** An order-parameter exponent near the transition, with TN a free parameter and a χ² scan against TN, over a stated range of reduced temperature (C-001: Fig. 1), and uncertainties from the fit. Component-resolved intensities when two peaks are present.

**Assessment.** Mixed. Sound: the raw rocking curves are shown in the SM (Fig. 4), the two-peak structure is real and visible, the resonance is shown (SM Figs. 2, 3), widths are resolution-corrected. Gap: the two components are not fitted separately; the fit window is wide (about 0.4 TN); TN is fitted together with a background fixed from the highest-temperature point; exponent uncertainty (24 % for β1) cannot separate 2D XY from 3D XY; the T3D errors of ± 0.03 K are not credible; the Pk2 widths at 210 to 237 K in Fig. 2b conflict with the SM profiles; ν has 7 points and no uncertainty.

**Claims affected.** B-03 to B-08, B-10, D-04.

**What would close it.** Peak-resolved integrated intensities, a χ² profile in TN and β for several windows, and uncertainties from a bootstrap.

## Topic 3: Powder diffraction, Rietveld refinement and derived structural quantities

**What the paper does.** 75 keV total-scattering data on ground powder in 5 K steps from 15 to 375 K; Rietveld refinement gives a, c, bond lengths and angles, octahedral rotation (Figs. 2c, 2d, 3; SM Table I, Fig. 5). No pair-distribution analysis is shown although "total scattering" is in the abstract.

**What standard practice requires.** Refinement quality and parameter uncertainties, and for oxygen-dependent quantities a comparison with a neutron structure, because X-ray scattering from oxygen next to Ir is weak (C-005: neutron values).

**Assessment.** Gap for the oxygen-dependent quantities, sound for the lattice parameters. The lattice parameters a and c vary smoothly with small scatter and agree between the main text and SM Table I. For oxygen: Rwp 14 to 15.5 %, "GOF" 62 to 66, a negative thermal parameter for Sr at 15 K, O1 and O2 thermal parameters that are identical at 100, 200, 300 and 375 K (apparently constrained), differ at 15 K and are non-monotonic (O1: 0.0128 at 15 K, 0.0023 at 200 K), no uncertainties on bond length, angle or rotation. The refined rotation (8.3 to 9.25°) and Ir-O1 (1.9625 to 1.9648 Å) are about 2.5° and 0.017 Å below the neutron values of C-005 (11.8(1)°, 1.981 Å). The changes below TN (0.9°, 0.002 Å) are smaller than that offset.

**Claims affected.** C-03, C-04, C-05, C-07, D-02, D-03.

**What would close it.** Refinement uncertainties on the O positions, a rotation-angle constraint test, comparison with neutron data on the same material, and the pair distribution function if total scattering is claimed.

## Topic 4: Lattice anomalies, baselines and critical fits of distortions

**What the paper does.** The rotation is fitted with a power law over about 150 to 270 K (Fig. 3a); c-strain is the difference from a straight line fitted above 340 K (inset 3c); the bond-length derivative is a 5 K finite difference (Fig. 3b inset).

**What standard practice requires.** The baseline range and its effect; the quantity plotted defined with units; uncertainties on every derived point; fit windows reported.

**Assessment.** Gap. Fig. 3c plots a quantity with units Å/K and values near 1 that the text describes as a c-axis difference; scatter above TN is as large as the signal; the c data leave the baseline at about 325 K, well above TN; derivative minima are single points. A re-fit of values read from Fig. 3a gave β from 0.15 to 0.22 for different windows (C-07), in line with the stated 0.186 ± 0.022 but with a window effect of the same size.

**Claims affected.** C-02, C-05 to C-09, D-02 to D-04.

**What would close it.** The plotted c − baseline with errors; several baselines; fits with refinement errors as weights.

## Topic 5: XPCS acquisition and controls

**What the paper does.** Resonant XPCS at CHX, 50 µm beam, Eiger 1M, 1 h equilibration, 30 min at 1 Hz at each temperature (pp. 2 to 3); ISFs for (1 2 0) at 100 K and (3 2 4̄) at 170 to 220 K.

**What standard practice requires.** A demonstration that the instrument and sample are stable over the series (C-003: a lattice Bragg speckle static for 5 h, with the observation that beam or cryostat drift would affect it), a flux or attenuation test for beam effects, the incident energy and flux, the coherence properties, and a series long compared with the longest fitted delay.

**Assessment.** Gap, the most consequential in the paper. No stability control, flux test, energy or flux value, or coherence estimate is given. The speckle contrast is 0.3 to 2 % (raw g2(1) - 1 in SM Figs. 7 and 8; fitted contrast 0.26 to 1.2 % in SM Fig. 9). The SM Figs. 2 and 3 give resonance energies 10 eV apart, attributed to monochromator calibration, and the main text gives 11.215 keV. The (3 2 4̄) profile shifts by about 0.2 deg between 100 and 210 K (SM Fig. 4b). Sound: the 1 h equilibration and the repetition of the (3 2 4̄) ISFs with consistent fits in the main text and SM Fig. 11.

**Claims affected.** E-02, E-05, E-06, E-08, E-11, F-01, F-02, F-07.

**What would close it.** A charge-reflection (or off-resonance) series at the same temperatures; two fluxes; stated energy and flux.

## Topic 6: XPCS data processing and fitting

**What the paper does.** Preprocessing: subtract a Savitzky-Golay-derived average background from every frame and shift by the minimum (SM Sec. I); ROI by intensity percentile (85th to 98th); multi-tau correlation with scikit-beam; ISF = (g2 − g∞)/β; g∞ = 1 when no plateau; double stretched exponentials; ROIs Q1 to Q3 at 100 K.

**What standard practice requires.** The effect of preprocessing and of the baseline on τF and γ; uncertainties that include these choices; fit windows inside the series; ROI definitions that match the claimed assignment.

**Assessment.** Gap. Baselines g2(∞) are 1.0847 and 1.0728 at 200 and 210 K but 1.0039 and 1.0021 at 215 and 220 K; contrast β changes by a factor of 4 between neighbouring temperatures; the 100 K slow channels are fitted with an assumed baseline and decay incompletely (slow τ up to 2900 s in a 1800 s series); the ROIs overlap in the two components; no sensitivity analysis. The SM Fig. 9 caption has an unresolved reference ("Fig. ??"). Sound: raw g2 curves are shown in the SM (Figs. 7 to 9), and the fitted values of the (3 2 4̄) ISFs agree between Fig. 4j and SM Fig. 11.

**Claims affected.** E-01, E-04 to E-06, E-08, E-11.

**What would close it.** Refits with free g∞, different backgrounds and delay cuts, with the resulting range of γ and τF.

## Topic 7: Consistency between techniques and samples

**What the paper does.** TN, T3D and T2D-3D come from RXD on a crystal (closed-cycle cryostat) and from XPD on powder (He cryostat), and XPCS at other temperatures; Table I and II and the text give TN = 240, 243, 244 K and T3D = 210, 225, 226, 227 K.

**What standard practice requires.** One value per quantity, a statement of temperature calibration and offsets between cryostats, and comparison of the exponents of the lattice and magnetic order on the same sample.

**Assessment.** Gap. Values differ by 4 K without comment; two crystals or one is not stated; the lattice exponent (0.186) is compared with a literature value for the magnetic order rather than with the paper's own (0.25, 0.33 to 0.36); the exponent assigned to the order parameter in two cited earlier studies (0.18(1), 0.195(4)) is not discussed against the paper's 3D value. Sound: the powder and crystal TN agree (243.3 and 244 K).

**Claims affected.** B-03, B-07, B-08, C-06, D-03, D-04.

**What would close it.** The two measurements on one crystal in one cryostat and a table of TN and T3D with a single source for each.

## Topic 8: Statistics and uncertainty

**What the paper does.** Fit uncertainties for exponents (Tables I, II); error bars on some points of Fig. 2a and 2d; none on Fig. 3a to 3c, ISF points, or derived bond lengths.

**What standard practice requires.** Uncertainties on each headline quantity, combined for derived quantities, with a statement of how they were obtained (C-003 reports a 20 % uncertainty on slow times).

**Assessment.** Gap. Some uncertainties look too small (T3D ± 0.03 K, β2 = 0.334 ± 0.007 for 12 points over 127 K), others too large to discriminate (β = 0.258 ± 0.11; β1 = 0.25 ± 0.06), and for most derived quantities none are given.

**Claims affected.** B-03, B-05, B-07, C-03 to C-05, C-09, E-05, E-06.

**What would close it.** A statement and table of the origin of each uncertainty.

## Topic 9: Theoretical argument

**What the paper does.** A mean-field Landau free energy taken from a ferromagnet (C-006) to relate strain and M; a linear-response expression for a spin-lattice cross-correlation (Eq. 4); a stated link to compressed exponents.

**What standard practice requires.** That the model predict the measured quantity in the regime measured.

**Assessment.** Gap. The Landau model predicts β = 1/2 (SM Sec. II) while the fitted exponents are 0.19 to 0.36; Eq. (4) predicts no decay time or exponent; the statement that g = 0 gives γ = 1 has no derivation. The mean-field step ε ∝ M² is standard and sound as algebra.

**Claims affected.** D-01, D-02, F-03, F-04, F-05.

**What would close it.** Plot Δθ against the Bragg intensity; derive the ISF from the model or drop the claim.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The supplement is an ancillary file on the arXiv listing (13 pages); it is not mentioned on the PDF itself.

**What standard practice requires.** A repository or a stated reason, and the analysis script or full description.

**Assessment.** Gap. The SM contains raw g2 curves, rocking curves and the refinement table, which is helpful; there is no repository and no code (the correlation uses an open library, scikit-beam, but the preprocessing is described in prose only).

**Claims affected.** all claims that rest on fits (B, C, E).

**What would close it.** Deposit raw detector images, the rocking-scan data and refinement files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 10 |
| P-2 | Analysis repeatable or code | departs | Topics 2, 3, 6, 10 |
| P-3 | Uncertainty on each headline quantity | departs | Topic 8; B-03, C-09 |
| P-4 | Uncertainty carried into derived values | departs | Topics 3, 4, 8; C-03, C-04 |
| P-5 | Calibration of instruments | departs | Topics 5, 7 |
| P-6 | Control where the effect should be absent | departs | Topic 5; E-08, F-07 |
| P-7 | (dropped) | not applicable | none |
| P-8 | Alternatives tested by measurement | departs | B-04, E-04, E-08, F-01 |
| P-9 | Every processing step described | departs | Topics 2, 6; E-01 |
| P-10 | Unprocessed data shown | complies | Topic 10; SM Figs. 4, 7 to 9 (for RXD and XPCS; not for XPD) |
| P-11 | Robustness to processing choices | departs | Topics 2, 4, 6; B-04, E-01 |
| P-12 | Tier-3 evidence strength | departs | F-06 to F-08 |
| P-13 | Independent lines of evidence | departs | D-03, E-11, F-06 |
| P-14 | Conclusions matched to results | departs | F-08, G-01, G-02 |
| P-15 | Values beyond limits or others' values | departs | Topic 3; C-03; B-07 |
| P-16 | Same value everywhere | departs | Topic 7; B-03, B-08 |
| P-17 | Numbers recomputable | complies | E-07, E-10; exponent σ comparisons |
| P-18 | Figures show what text says | departs | B-10, C-03, C-09 |
| P-19 | Separate panels show different data | complies | no repeated panel found in Figs. 2 to 4 and SM Figs. 7, 8 |
| P-20 | Independent sample count | departs | Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | B-06, C-08 |
| P-22 | Disclosed analysis choices | departs | Topics 2, 4, 6; B-04, E-04 |
| P-23 | Scatter matches measurement | departs | B-07, C-07, C-09, E-05 |
| P-24 | TN free, exponent window | departs | Topic 2; B-05, B-07, C-07 |
| P-25 | Exponent discriminates classes | departs | B-06, C-08, D-04 |
| P-26 | Lattice against order parameter on same sample | departs | Topic 9; D-01 to D-03 |
| P-27 | XPCS stability control | departs | Topic 5; E-08 |
| P-28 | Fit window inside series; contrast, baseline | departs | Topic 6; E-01, E-05 |
| P-29 | Beam heating or damage test | departs | Topic 5; E-08 |
| P-30 | Q dependence of rate | departs | Topic 5; E-08, F-02 |
| P-31 | Refinement quality and neutron comparison | departs | Topic 3; C-03, C-04 |

## Effect on verdicts

No verdict changed.
