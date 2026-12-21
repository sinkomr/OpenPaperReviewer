# Phase 5: Methods deep-dive

## Topic 1: Absolute quantum yield from micro-photoluminescence

**What the paper does.** PL is excited at 633 nm through a ×50, NA 0.6 objective with a spot of about 1.2 μm, at 77 K, and detected with a spectrometer and a liquid-nitrogen-cooled CCD (p. 8). Yields are reported for the IX band and for monolayer lines against power (Fig. 2c), across devices (Fig. 2f) and across material combinations (Fig. 4b). The conversion from counts to yield is in Supplementary Note 2 (p. 4), which was not available. The author-contribution statement mentions a measured collection efficiency of the set-up (p. 11).

**What standard practice requires.** An absolute yield is photons emitted per photon absorbed. The reference method encloses the sample in an integrating sphere [C-013]; for micrometre flakes that is impractical, and the yield is instead built from a calibrated collection efficiency, the spectral response of the detection, the emission pattern, and the fraction of the pump absorbed in the emitting layer. For a monolayer on a layered substrate the last two depend strongly on interference in the stack: changing the substrate alone can change the PL of a monolayer about 30-fold [C-015]. Each factor needs a value and an uncertainty (C-UNCERTAINTY), and the yield needs the temperature and pump level at which it holds.

**Assessment.** Gap. The raw spectra are shown, which is good practice and allows a partial check: at equal incident power the IX band has 12–15 times the integrated counts of the MoSe2 lines (Fig. 2a), and about 15 times (11 to 20, depending on the integration window) those of monolayer WSe2 for WSe2/PEA (Fig. 4a), while the reported yield ratios are 36 and 87. A factor of about 2.3 to 8 of the reported advantage therefore comes from corrections that the main text does not give. The corrections are not small in principle. The emitting MoSe2 lies on a ~65 nm perovskite flake in one case and directly on 300 nm SiO2/Si in the other. A normal-incidence thin-film estimate with the measured ordinary index of (PEA)2PbI4 (about 2.05 at 633 nm, read from a figure of [C-016]) gives a pump intensity at the MoSe2 of about 0.17 of its value on the bare oxide for a 65 nm flake, and between 1.08 and 0.06 for 20–80 nm; the normal-direction out-coupling at the emission wavelength changes by 0.6 to 2.2. The estimate is mine, ignores the numerical aperture and the temperature dependence of the indices, and gives the scale only. It shows that the denominator of the yield can differ several-fold between the two stacks and between devices of different flake thickness, in either direction. The thickness is stated for one device. No uncertainty is attached to any yield. The monolayer values (0.06–1.6 %) fall in the range reported at room temperature [C-008], which is some check on the calibration for a monolayer on the bare oxide and none on the heterostructure stack.

**Claims affected.** C-02, C-03, C-05, C-06, C-07, C-08, F-02, F-04, D-05, G-04.

**What would close it.** Supplementary Note 2, with, per device: flake thickness; the absorbed fraction at the pump wavelength, measured (for example by differential reflectance) or modelled with stated indices; the collection efficiency and how it was measured; the spectral response between 1.2 and 2.1 eV; the assumed emission pattern; and a combined uncertainty. A cross-check on one device with a different pump wavelength or on a transparent substrate would test the stack correction directly.

## Topic 2: Reference samples and the comparison with WSe2/MoSe2

**What the paper does.** The benchmark for "momentum-direct IXs in TMD/TMD heterostructures" is the authors' own WSe2/MoSe2: 27 devices, of which nine emit detectably (p. 5), and one trilayer device in which WSe2/MoSe2, MoSe2/PEA and the trilayer region are measured side by side (Fig. 2d). Devices are dry-transferred with PDMS; no encapsulation or annealing is described for the PL devices (p. 8). The "effective radiative efficiency ratio" comes from a model of absorption and competing charge transfer in the trilayer (Supplementary Note 3).

**What standard practice requires.** A comparison against a class needs references shown to be representative of the class at its best: measured twist angle, encapsulation, and quenched intralayer emission as evidence of coupling (C-CONTROLS 1). A derived ratio needs its definition, inputs and uncertainty (C-PROCESSING 1), and a comparison of radiative processes needs radiative rates, that is yields and lifetimes for both emitters.

**Assessment.** Gap, partly disclosed. The side-by-side device is a sound design, since it holds excitation and detection fixed, and the paper is open that two thirds of the reference devices do not emit. But no twist angle is given; in the device shown the intralayer lines are as strong as the interlayer band (D-03); and the paper's introduction says such bilayers need encapsulation, annealing and alignment to emit well. The measured count ratio in that device is about 30; the model raises it to 250–290 (D-04). No lifetime is given for the reference exciton, and the one outside number at hand, an intrinsic radiative lifetime of 0.40 ns for the direct interlayer exciton of WSe2/MoSe2 [C-020], is far shorter than the 12–120 ns radiative lifetime implied for the MoSe2/PEA band by its yield and decay.

**Claims affected.** D-01, D-03, D-04, D-05, D-06, C-08.

**What would close it.** Supplementary Note 3; a reference heterobilayer with measured twist angle and hBN encapsulation; TRPL of both bands at matched power.

## Topic 3: Sample size, selection and uncertainty

**What the paper does.** Fig. 2f reports 34 MoSe2/PEA devices, nine WSe2/MoSe2 devices and 15 monolayer flakes (the last number is not in the text), described as "all fabricated devices" (p. 5). Fig. 4 has one spectrum per combination. Power series, TRPL, TA and the temperature series are each from one device.

**What standard practice requires.** The unit of replication and its number for each result, how the examples shown were chosen, and uncertainties on reported quantities (C-STATISTICS 1 and 3, C-UNCERTAINTY 1).

**Assessment.** Sound for the main sample, with gaps elsewhere. Thirty-four devices with every marker plotted is a strong basis for the statement that the brightness is reproducible, and the plotted markers reproduce the quoted mean (35.2 %), the count above 40 % (13) and the maximum (65.4 %). The exclusion of 18 non-emitting reference devices from their mean is disclosed. Gaps: no uncertainty on any yield; the generality claim rests on one device per combination; and the within-device results (Fig. 2c, 2e, 3e) carry no error bars or repeat measurements. The spread of the 34 yields (a factor of 6.5) is narrower than the thin-film estimate of Topic 1 would allow if flake thicknesses varied widely and were not corrected for, which suggests either similar thicknesses or a per-device correction; the paper does not say.

**Claims affected.** C-05, C-07, C-09, C-10, F-02, F-04.

**What would close it.** Thickness and yield per device in a table; two or more devices per combination in Fig. 4; error bars from repeated spots.

## Topic 4: Linewidth analysis and the Huang–Rhys factor

**What the paper does.** FWHM against temperature (80–180 K for MoSe2/PEA, 80–220 K for WSe2/MoSe2), from spectra in Fig. S12 of the trilayer device, is fitted with FWHM = 2.36 √S ħω √coth(ħω/2kBT), with S and ħω free (p. 6, Fig. 3e).

**What standard practice requires.** The one-mode form separates S from ħω only through the low-temperature plateau, below about ħω/2kB; at higher temperature the width depends on the product S·ħω alone. An inhomogeneous contribution is normally included or shown to be negligible, and the correlation between the parameters reported (C-PROCESSING 3). The source of the method restricted its fits to "a relatively low-temperature region" [C-009]. A comparison with a calculated S should use the same definition, S = ΔE/ħΩ [C-004].

**Assessment.** Gap. The fits reproduce the plotted points (I recomputed 138 and 192 meV at 80 and 180 K for the stated parameters, against about 139 and 195 meV), and the product S·ħω ≈ 200 meV is robust: an alternative with a fixed 66 meV inhomogeneous width gives 195 meV. The separate values are not robust: the data start at 80 K, where ħω/2kBT is already 0.82, no inhomogeneous term is tested, ħω has no uncertainty, and S carries ± 2.6. The excitation power of the temperature series is not given, and the widths at 80 K in Fig. 3e (139 and 45 meV) differ from those of the same device at 77 K in Fig. 2d (120 and about 75 meV). For WSe2/MoSe2 the same method gives 0.4 where phonon-replica analysis of the same exciton gives 1.6–3.1 [C-002], so the linewidth-derived number is not interchangeable with other determinations.

**Claims affected.** E-05, E-06, E-07, E-08, E-10.

**What would close it.** A temperature series to about 10 K at fixed low power, fits with and without an inhomogeneous term, and the parameter covariance.

## Topic 5: Calculations

**What the paper does.** Ground state: VASP, PBE with DFT-D3, a 19.853 × 8.738 Å supercell, 3×3×1 k-grid (p. 8), giving the band structure of Fig. 1c. Excited state: ROKS, giving the densities of Fig. 3c and the configuration-coordinate diagram of Fig. 3d; details in Supplementary Note 4.

**What standard practice requires.** For band alignment across a heterointerface, a statement on spin–orbit coupling and on the sensitivity to functional and strain; for a supercell, unfolding or a folding argument before k-point labels are assigned. For a self-trapped state, the supercell used, a size-convergence test, and the definition of every derived number. Predicted observables (emission energy, Stokes shift, linewidth) compared with experiment (C-AVAILABILITY 2, C-CONSISTENCY 2).

**Assessment.** Gap. The ground-state settings are stated clearly, which is sound. Not stated: spin–orbit coupling (large for Pb and relevant to a 0.1 eV valence offset), unfolding, and the excited-state cell. The calculation's observables are not carried through to the experiment: Fig. 3d implies a 0.47 eV Stokes shift and emission near 1.0 eV, against an observed 1.45 eV that the text elsewhere matches to the unrelaxed gap of Fig. 1c; its S = 18.3 goes with a 401 meV relaxation energy, twice the fitted S·ħω; and Fig. 3c shows the electron localized in MoSe2, not the hole in the perovskite.

**Claims affected.** A-01, E-02, E-03, E-04, E-05, E-10.

**What would close it.** Supplementary Note 4, plus the predicted emission energy and linewidth from the calculated diagram set beside the measured ones.

## Topic 6: Time-resolved measurements

**What the paper does.** TRPL of the IX band with a 640 nm picosecond laser and TCSPC (Fig. 1e). TA with 35 fs pulses at 1 kHz, pump at 633 nm with a ~200 μm spot, probe ~6 μm, on hBN/MoSe2/PEA on quartz at 77 K (Fig. 1f, 1g; p. 8).

**What standard practice requires.** Fluence stated; for a pump below a strong exciton resonance, coherent effects excluded by showing kinetics beyond the pulse overlap and a control on the layer concerned [C-014]; charge transfer shown by a rise in the acceptor that matches the loss in the donor.

**Assessment.** Mixed. The TRPL is straightforward and its fit uncertainties are given; the fluence and component amplitudes are not. In TA the instrument description is complete, and the faster MoSe2 decay in the heterostructure is clear. The inference of hole transfer from the 2.4 eV feature is not secured: the feature appears only near zero delay, no kinetic trace or fluence is given, and the control named is MoSe2 without PEA. The TA sample differs from the PL devices in substrate and capping.

**Claims affected.** B-01, B-02, B-03, B-04, B-05.

**What would close it.** Kinetics at 2.4 eV to long delay, the same on PEA alone, and the pump fluence.

## Topic 7: Controls that separate self-trapping from extrinsic emission

**What the paper does.** Defect emission is addressed by one PL map (Fig. 1b). The power dependence is measured (Fig. 2b, 2c) and read as dipolar repulsion and annihilation. The comparison system, WSe2/MoSe2, serves as a weak-coupling reference for the linewidth.

**What standard practice requires.** For broad sub-gap emission in lead-iodide 2D perovskites, tests that distinguish intrinsic from extrinsic origin: excitation below the free-exciton energy, dependence on crystal quality, and the power law of intensity with lifetime [C-001, C-017] (C-CONTROLS 3).

**Assessment.** Gap. The data needed for some of these tests exist in part (the PLE of Fig. S2, the power series), but none is used to discriminate. The observations in hand, sublinear growth and a near-logarithmic blueshift (A-07), are compatible with either reading. The uniformity over 34 devices is the paper's best argument for an intrinsic origin and is not presented as such.

**Claims affected.** A-05, A-07, C-04, E-10, F-03.

**What would close it.** Power-dependent TRPL; PLE of the IX band below the TMD exciton; a perovskite-only spectrum under each excitation used; and the linewidth and power analysis repeated on a second combination.

## Topic 8: Availability and internal consistency of conditions

**What the paper does.** Data are "available within the paper and the Supplementary Materials" and otherwise on request (p. 11). No supplementary file accompanies the arXiv version. The general excitation condition is 633 nm "unless otherwise noted" (p. 8).

**What standard practice requires.** Data for the main results in a repository, or the supplementary material posted with the preprint (C-AVAILABILITY 1); conditions stated wherever they differ (C-CONSISTENCY 1).

**Assessment.** Gap. Three of the four results in the abstract (the yield, the ratio to TMD bilayers, the Huang–Rhys agreement) depend on Supplementary Notes 2, 3 and 4, none of which is public with this version. Fig. 4 includes WS2 emission at 2.04–2.08 eV, which a 633 nm laser cannot excite, with no excitation stated. The abstract gives the yield without the 77 K and ~1 μW at which it was measured. In favour: Figs. 2 and 4 are vector graphics from which the plotted values can be recovered exactly, and they reproduce every statistic quoted in the text.

**Claims affected.** All claims marked Cannot Evaluate; F-01, F-02; C-05, C-06.

**What would close it.** Posting the supplementary file; stating the excitation for Fig. 4; adding temperature and power to the abstract.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail to repeat | departs | Topics 1, 2, 5; C-05, D-04, E-04 |
| P-3 | Uncertainty on each quantity | departs | Topics 1, 3, 4; C-05, E-05, E-08 |
| P-4 | Uncertainty carried through | not enough detail to tell | Topic 1; C-05, C-06 |
| P-5 | Calibration of PL system | not enough detail to tell | Topic 1; C-02, C-05 |
| P-6 | Control where effect absent | departs | Topics 2, 6, 7; B-02, B-03, D-03, F-01 |
| P-7 | Alternatives tested by measurement | departs | Topic 7; A-05, A-07, C-04, E-10 |
| P-8 | Processing steps described | not enough detail to tell | Topics 1, 2; C-05, D-04 |
| P-9 | Raw data beside processed | complies | Topics 1, 8; Fig. 2a, 2d, 4a |
| P-10 | Robustness to fitting choices | departs | Topic 4; E-05 |
| P-11 | Evidence strength for tier-3 claims | departs | C-05, D-05, E-10 |
| P-12 | Independent lines of evidence | complies for A-03; departs for C-05, D-05, E-10 | A-03, C-05, D-05, E-10 |
| P-13 | Conclusions match results | departs | Topic 8; C-06, D-05, F-04, G-04 |
| P-14 | Values far beyond reported ones | departs | C-05; Topic 1 |
| P-15 | Same values and conditions throughout | departs | Topics 4, 8; E-05, F-01 |
| P-16 | Statistics recomputable | complies | Topic 3; C-05, C-07, C-08 |
| P-17 | Figures show what text says | departs in part | D-03, E-02, F-01, B-02 |
| P-18 | Separate panels, separate data | complies | the vector spectra of Fig. 2a, 2d and 4a differ in peak position, width and noise |
| P-19 | Sample number and selection | complies for Fig. 2f; departs for Fig. 4 | Topic 3; A-08, F-04 |
| P-20 | Exclusions disclosed | complies | C-09; Topic 3 |
| P-21 | Scatter fits the measurement | not enough detail to tell | Topic 3; C-10 |
| P-22 | Absorbed power per stack | not enough detail to tell | Topic 1; C-05, F-02 |
| P-23 | Calibrated yield with conditions | departs | Topics 1, 8; C-05, C-06 |
| P-24 | Extrinsic emission excluded by test | departs | Topic 7; A-05, E-10, F-03 |
| P-25 | Power law of intensity and lifetime | departs | Topic 7; C-04, E-10 |
| P-26 | S compared with its energies | departs | Topics 4, 5; E-04, E-05 |
| P-27 | Fit range and model fix S and ħω | departs | Topic 4; E-05, E-08 |
| P-28 | Coherent effects excluded in TA | departs | Topic 6; B-03 |

## Effect on verdicts

No verdict changed.
