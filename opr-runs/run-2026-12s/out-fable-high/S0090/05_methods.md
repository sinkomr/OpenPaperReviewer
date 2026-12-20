# Phase 5: Methods deep-dive

Nine topics. Each says what is sound as well as what is missing.

## Topic 1: Lamp-based photocurrent spectroscopy and its normalization

**What the paper does.** A monochromated laser-driven xenon source is focused through a reflective objective near the positively biased contact of the lateral device at 3 V. The current is read with a source-meter in 2 nm steps and divided by a power spectrum "obtained separately under the same condition after the objective" (Sec. II D). Appendix 3 and Fig. A4 give, for every step from 248 to 1080 nm, the measured centre wavelength, the linewidth and the power at the sample position.

**What standard practice requires.** A calibrated source at the sample plane, a statement of how the photocurrent is separated from dark current and offsets (chopping with lock-in detection, or alternating light and dark readings), a check that the response is linear in power where a ratio is plotted, and uncertainties.

**Assessment.** Sound in its calibration, with a gap. The per-wavelength calibration of wavelength, linewidth and power at the sample is more than most papers show, and a reflective objective removes chromatic focus shifts. Missing: how dark current was removed. The lateral device's I-V is in pA and jumps between about 0 and 100 pA around the working bias (Fig. 1b), while the DB1 to DB4 shoulders correspond to about 3 to 18 pA (0.05 to 0.2 µA/W × 55 to 90 µW). The linewidth is stated as FWHM in the methods and as σ in the appendix (A-08). The temperature of the measurement is not given.

**Claims affected.** C-01 (stands: the above-gap current exceeds 100 pA), B-03, B-04 (the weak shoulders), A-08.

**What would close it.** The raw current and the dark current against wavelength; the detection scheme; the linewidth stated once.

## Topic 2: The femtosecond-laser ("2PA") spectrum and its normalization

**What the paper does.** The Ti:sapphire laser is stepped from 680 to 1080 nm, the current of the lateral device at 3 V is recorded, and the spectrum is divided by the laser's power spectrum (Sec. II E; Fig. A5). The power is not held constant: it runs from 31.5 mW at 855 nm to 0.44 mW at 1073 nm, with deep minima at 938, 1010 and 1073 nm.

**What standard practice requires.** A two-photon photocurrent is identified by its quadratic dependence on excitation intensity [C-008]. A two-photon spectrum is then either taken at constant power or normalized by the square of the power, with pulse duration and spot size tracked against wavelength. Dividing by the power removes the source spectrum only if the response is linear.

**Assessment.** Gap, and the most consequential one in the paper. No power dependence was measured, so the order of the process is unknown. The normalization used is the one for a linear response. Multiplying Fig. 2a by Fig. A5 gives the implied current (table in `03_scrutiny/group_C.md`): it stays between 1.2 and 2.4 pA at the peaks and at the baseline points between them, from 938 to 1080 nm, while the power varies 17-fold, and the three narrow "peaks" sit at the three power minima. A current that does not track the power, divided by a power spectrum with minima, produces exactly such peaks. The one-photon measurement cannot exclude a linear sub-gap response at this level: its scatter below 2 eV is 30 to 80 nA/W, against a "2PA" signal of 0.3 to 3 nA/W. Publishing Fig. A5 is what makes this check possible, and is to the paper's credit.

**Claims affected.** C-02, C-03, C-05, C-07, and through them F-01, F-02.

**What would close it.** The unnormalized current beside the power spectrum; a dark trace; current against power on logarithmic axes at several wavelengths; one scan at constant power.

## Topic 3: Zero-bias photocurrent: separating the bulk from the contacts

**What the paper does.** One vertical graphite/CuScP2S6/graphite device (≈ 90 nm) is measured at zero bias against wavelength, polarization angle and power (Fig. 3). Its I-V shows two unequal Schottky junctions (Fig. 1c; A-06), and the conclusion notes that "the devices studied here all utilized sub-optimal back-to-back Schottky contacts". The contacts are argued against in one sentence (E-04).

**What standard practice requires.** In vertical heterostructures bulk and interface responses "are comparable" and must be separated by measurement [C-004]: a thickness series (a bulk current and a junction current scale differently), a photocurrent map, contacts that are exchanged or matched, a flake turned over, or a non-polar control crystal in the same stack. Ref. [42] of the paper, read in its main text, reports a thickness series and illumination at several positions [C-012].

**Assessment.** Gap. None of these separations is made. The lamp-excited currents are below 1 pA (0.6 pA at the positive maximum, 0.03 pA below the gap), with no noise figure. The response is non-zero below the gap (≈ +1 nA/W at 1.9 to 2.3 eV), which shows a contribution other than interband absorption in the crystal, or an uncorrected offset of about 0.03 pA. The observations themselves (sign change with energy and with polarization, sub-linear power dependence) are shown clearly for this device.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, F-01, F-03; D-01, D-02 and D-06 stand as observations.

**What would close it.** A thickness series and a scanning photocurrent map, at 405 nm for both polarizations and at photon energies either side of 3.41 eV.

## Topic 4: Polarization-resolved measurement

**What the paper does.** A 405 nm diode laser passes a calcite polarizer and a λ/2 plate; a second polarizer is added for the power-dependence runs at θ = 0° and 90°. The extinction ratio of the polarization optics is measured as 9000:1 (Appendix 3; Fig. A6), and the power steps are linearized with a Malus-law routine.

**What standard practice requires.** Besides polarization purity: constant, or measured, power at the sample for every angle; a check that the spot does not move when optics rotate; the crystal axes relative to θ; the polarized absorption of the flake, so that anisotropic absorption can be removed [C-004]; and the allowed response tensor.

**Assessment.** Sound for polarization purity and power control; gap for everything specific to the sample. The spot position and size are not given (the 165 W/cm² of Fig. 3d and the 0.583 mW maximum of Fig. A6 would imply a spot about 21 µm across, if both describe the same beam). The crystal axes are not identified. No polarized absorption is measured. The polarization state of the lamp light used for Fig. 3a is not stated, which matters because the sign at 405 nm depends on polarization: at 3.06 eV the lamp spectrum reads ≈ 3.8 nA/W, about four times the polarization average of the laser data ((2.5 − 0.7)/2 = 0.9 nA/W) and above the fitted maximum.

**Claims affected.** D-06 (stands as an observation), E-05, E-01, D-02 (the position of the zero crossing may depend on the lamp's polarization).

**What would close it.** Power and spot position logged against angle; a map at both polarizations; polarized reflectance or transmission of the flake; the lamp's polarization state.

## Topic 5: Sample growth and structural characterization

**What the paper does.** Flux growth is described in detail (Sec. II A); the results section calls the flakes "chemical vapor transport (CVT) grown". EDS is reported as "stoichiometric, within error" and XRD as "probed", with no pattern, refinement or composition numbers. A Raman spectrum is shown (Fig. A1). The space group Cc is taken from [3] and [4].

**What standard practice requires.** For a paper whose main interpretation needs a non-centrosymmetric bulk [C-007], the structure of the crystals used should be shown or citable to a readable source.

**Assessment.** Gap. The growth method is stated two ways. The structure is not shown, and the readable sources say otherwise: the abstract of [3] speaks of "centrosymmetric CuScP2S6" [C-001] and Ref. [2] gives C2/c [C-002]. Ref. [4] could not be read [C-010]. The Raman spectrum is a sound identification of the P2S6 framework.

**Claims affected.** A-02, A-03, A-04, E-01, E-02, E-05, E-06.

**What would close it.** The diffraction refinement (Cc against C2/c) and SHG data for these crystals, and one statement of how they were grown.

## Topic 6: Peak fitting and band assignments

**What the paper does.** PL (150 K) is fitted with ten Gaussians, ∆R/R with Lorentzians plus one assumed peak outside the measured range, and the PR with Gaussians "parametrized based on" the other two (Sec. III A-B). Fitted centres are matched by eye to band pairs in a published band structure (Figs. A2, A3), and the presence or absence of PL is used to label transitions direct or indirect.

**What standard practice requires.** Free fits with reported uncertainties; the number of components justified; spectra compared at one temperature; a background spectrum for weak emission; calculated transition strengths for assignments.

**Assessment.** Mixed. The strong features (PL bands at 1.32 and 2.01 eV; reflectance dips near 2.38, 3.35 and 3.7 eV; the photocurrent onset) are visible without any fit and are sound. The weak components (DB2 to DB4, SG2, SG3, the reflectance SG features) depend on the fit, carry no uncertainties, and in the PR case were seeded. PL at 150 K is compared with spectra at an unstated temperature. No substrate PL is shown for the weak emission above the gap. The paper itself calls the band assignments preliminary. The reflectance reference and the meaning of ∆R are not defined.

**Claims affected.** B-02, B-04, B-05, B-06, B-07, B-08, D-04; B-01 and B-03 stand.

**What would close it.** Fit parameters with uncertainties; a substrate PL spectrum; all spectra at one temperature; calculated matrix elements.

## Topic 7: Replication, statistics and uncertainty

**What the paper does.** Data are shown for one lateral device and one vertical device. Each spectrum appears to be a single scan. The only uncertainty quoted anywhere is the slope "85.4 ± 2.2 meV".

**What standard practice requires.** The number of devices made and measured, repeat scans, error bars or a stated noise level, and uncertainties on quoted energies and responsivities.

**Assessment.** Gap. No device count is given and no result is shown twice. This matters most where the signal depends on device-specific details: the contact asymmetry that sets the zero-bias current, and the pA-level currents of the laser scan. Fig. 3d has many closely spaced points with little scatter, which shows the power dependence was measured carefully.

**Claims affected.** All of Groups C, D and E as to generality; D-01 in particular ("devices").

**What would close it.** A second and third device of each kind, repeat scans, and error bars.

## Topic 8: Internal consistency

**What the paper does.** Several statements differ between places: flux against CVT growth; FWHM against σ for the 1.75 nm linewidth; reflectance energies in the text (1.03, 1.3 eV) against Table I (1.30, 2.03 eV); "DB5" (p. 5) and "DE1 - DE4" (Appendix 2), which are not in Table I; "Figure 1d", which does not exist; the caption of Fig. A4, which swaps panels b and c; photocurrent "out to at least 5.0 eV" against figures ending at 4.0 and 4.6 eV; electrode spacing of 10 µm against about 35 µm between fingers in Fig. 1b; and the responsivity at 405 nm in Fig. 3a against Fig. 3b (Topic 4).

**What standard practice requires.** One value for each quantity throughout.

**Assessment.** Gap, mostly cosmetic. The numbers that could be recomputed do check: the extinction ratio (8997 from the two powers), the doubled energies of Table II, the slope of Fig. 2c, and the peak responsivities quoted from Fig. 3a.

**Claims affected.** A-02, A-08, B-07, B-09; none changes a verdict beyond what the blocks record.

**What would close it.** A consistency pass over text, table, captions and appendix.

## Topic 9: Availability of data and analysis

**What the paper does.** "The data that support the findings of this article are not publicly available. The data are available from the authors upon reasonable request." No code or fit parameters.

**What standard practice requires.** Deposited data for the main results, or a reason they cannot be shared.

**Assessment.** Gap. The two main findings of this review turn on quantities that the raw files would settle at once: the unnormalized laser-scan current and the dark current. The appendix's calibration figures partly make up for this.

**Claims affected.** C-02, C-05 (could be settled from the raw data).

**What would close it.** Deposit of the raw current, power and dark traces behind Figs. 1a, 2a and 3.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis reproducible from description | departs | Topics 6, 9; D-07, D-08 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; B-01, B-04, D-04, D-07 |
| P-4 | Uncertainty carried into derived values | departs | C-06; Topic 7 |
| P-5 | Instrument calibration described | complies | Topics 1, 4; A-07; A-08 for one inconsistency |
| P-6 | Control where effect should vanish | departs | Topics 2, 3; C-02, C-05, B-02, E-02 |
| P-7 | Alternatives tested by measurement | departs | Topics 2, 3; C-05, E-01, E-04 |
| P-8 | Processing steps described | departs | Topics 1, 2 (dark subtraction not described) |
| P-9 | Unprocessed data shown | departs | Topic 2; C-02, C-05 (Fig. A5 allows a partial reconstruction) |
| P-10 | Robustness to processing choices | departs | Topics 2, 6; C-05, B-03, B-04 |
| P-11 | Evidence in proportion to the claim | departs | E-01, E-02 |
| P-12 | Independent lines of evidence | departs | C-05 and E-01 rest on one measurement each; B-01 and B-03 do have two or three |
| P-13 | Conclusions matched to results | departs | F-01, F-02, F-03; C-05 (stated caveat dropped) |
| P-14 | Values beyond established limits | departs | C-07 (spacing above the highest Raman mode) |
| P-15 | Same samples and values everywhere | departs | Topic 8; A-02, A-08, B-07 |
| P-16 | Derived numbers recompute | complies | A-07, C-04, C-06, D-03; Topic 8 |
| P-17 | Figures show what the text says | departs | B-09, D-04; Topic 8 (most figures do match the text) |
| P-18 | Separate measurements show separate data | complies | The 1PA curve in Fig. 2a is stated to be that of Fig. 1a; the two curves of Fig. 3d differ in detail; no unexplained duplication seen |
| P-19 | Number of independent devices stated | departs | Topic 7; D-01 |
| P-20 | Analysis choices disclosed | not enough detail to tell | Topics 4, 7 (spot, device and scan selection not described) |
| P-21 | Scatter fits the measurement | complies | D-02, D-05, D-07 (scatter is present and plausible; no noise figure given) |
| P-22 | Quadratic power dependence shown | departs | Topic 2; C-02 |
| P-23 | Normalization suited to the process | departs | Topic 2; C-02, C-03, C-05 |
| P-24 | Linear sub-gap response excluded | departs | Topic 2; C-02 |
| P-25 | Bulk and interface separated | departs | Topic 3; E-01, E-02, E-04 |
| P-26 | Broken inversion symmetry established | not enough detail to tell | Topic 5; A-03, A-04 |
| P-27 | Polarization dependence analysed with tensor and axes | departs | Topic 4; E-05 |
| P-28 | Power law discriminates mechanisms | departs | E-01, E-07 |
| P-29 | Fitted peaks robust; background checked | departs | Topic 6; B-02 to B-08 (the strong features of B-01 and B-03 need no fit) |

## Effect on verdicts

No verdict changed. The methods topics confirm the verdicts given in Phase 3: Topic 2 is the basis of C-02, C-03, C-05 and C-07, and Topics 3 to 5 of the Group E verdicts.
