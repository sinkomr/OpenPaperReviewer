# Phase 5: Methods deep-dive

The topics below look at the methods as a whole. The claim-level findings are in `03_scrutiny/`; this file asks where a calibration or a missing control touches several claims at once, and credits what is done soundly.

## Topic 1: Sample preparation and characterization

**What the paper does.** Self-flux growth of BaFe2S3 from BaS:Fe:S = 1:2.05:3 in a carbon crucible in a quartz tube with 300 mbar Ar, 1100 C for 24 h, cooled to 750 C at 6 C/h (Methods, p. 6). Characterization is stated (powder XRD, SEM/EDX, STEM/EDX) with the data left to ref. [23]; all work is said to be on one batch. XRD uses several 40 micrometre crystals, neutrons use powder ground from crystals (SI Note 2), transport uses crystals.

**What standard practice requires.** For this compound the superconducting ground state depends on the sample: Fe content and disorder matter [C-001, C-007, C-024]. The characterization and ambient-pressure ordering temperature of the pieces used should accompany the pressure data.

**Assessment.** Gap. The synthesis recipe is described in enough detail to repeat. No composition, pattern, ambient resistivity or TN is shown for these crystals; the ambient point in Fig. 3b has no stated source; the authors' own ambient study gives TN = 95 K and a non-collinear magnetic structure [C-021], while the Introduction says 120 K and the refinement uses a collinear model.

**Claims affected.** A-01, C-01, C-02, H-01, F-02.

**What would close it.** Ambient-pressure resistivity, TN, composition and Fe content of the crystals used for each of the four experiments.

## Topic 2: Pressure calibration and consistency between cells

**What the paper does.** XRD: ruby (relative accuracy 5%) with a gold cross-check in He. Neutron: Pb lattice parameter and equation of state, quoted +/-0.2-0.3 GPa. XES: ruby in ethanol-methanol. Transport: ruby at ambient temperature in Daphne 7373. Four cells, three gauges, three media.

**What standard practice requires.** A gauge is used within its stated range and temperature [C-014]; for a claim that compares pressure windows across cells, the scales are shown to agree or the same sample is used. Daphne 7373 is solid above 2.2 GPa and carries measurable shear [C-016, C-017].

**Assessment.** Gap. Recomputed from Tables S1 and S2, the neutron cell volumes at the nominal 5.5 and 7.7 GPa lie on the XRD compression curve at about 3.9 and 6.2 GPa, because of a 1-2% larger c axis, and a and b agree with the nominal pressure at 7.7 GPa; the neutron pressures lie beyond the Pb EOS range at 9.9 GPa and below its temperature range. The low-temperature pressures of the transport cell are not measured. The ruby and gold procedure in the XRD cell is standard.

**Claims affected.** A-03, A-04, F-01, F-02, G-01, E-04.

**What would close it.** A second gauge in the neutron cell at low temperature, the gold and ruby values in the XRD cell, ruby linewidths at low temperature in the transport cell.

## Topic 3: Single-crystal diffraction and structural analysis

**What the paper does.** Helium-medium DAC, CRISTAL beamline, 15 K, reciprocal-plane reconstructions at 0.3 and 1.5 GPa, refinement in JANA2020 at six pressures with deposited CIFs (Methods p. 6; SI Table S1).

**What standard practice requires.** Extinction-rule analysis needs reconstructed planes at the pressures claimed, refinements with consistent errors, and an equation-of-state check across the range.

**Assessment.** Sound for the symmetry change: the reflections violating C-centring are visible at 0.3 GPa and absent at 1.5 GPa, and the helium medium is quasi-hydrostatic. Gaps: the Cmcm stability claim rests on four refinements with R factors up to 0.195 (wR(F2) at 5.5 GPa); the claimed mechanism has no Fe-S-Fe angle; two uncertainties in Table S1 (V at 0.3 and 10 GPa) are inconsistent with those of the axes; the b axis softens between 10 and 12.5 GPa without comment.

**Claims affected.** B-01, B-02, B-03, B-05.

**What would close it.** Reconstructed planes at 10-16.5 GPa, Fe-S-Fe angles, a compression-curve fit and a statement of the Table S1 uncertainties.

## Topic 4: Neutron diffraction and magnetic refinement

**What the paper does.** D1B (2.52 angstrom) at 2 and 5.5 GPa and D20 (2.42 angstrom) at 7.7 and 9.9 GPa; Rietveld for the nuclear phase, then atomic positions fixed and a stripe model fitted over 2theta up to 35 degrees, the moment resting on the (1/2,1/2,1) reflection near 30 degrees; patterns rescaled to 2.52 angstrom for display (Fig. 2; SI Note 2).

**What standard practice requires.** Several magnetic reflections or a spin-direction test, detection limits for null patterns (the same group quotes +/-1 muB at 11.7 GPa for BaFe2Se3 [C-004]), common normalisation across instruments and an independent check of the high-pressure loss of order [C-006].

**Assessment.** Mixed. Strong: the same instrument (D20) shows the peak at 7.7 GPa and not at 9.9 GPa, so the disappearance is not an instrument effect, and positions agree with the refined cells; an independent Moessbauer study supports persistence to about 9 GPa and a sudden loss near 9.9 GPa [C-006]. Gaps: one reflection, a collinear model that differs from the authors' own ambient result [C-021], no detection limit at 9.9 GPa, lattice errors of 0.02-0.04 angstrom at 2 and 5.5 GPa, no widths or normalised intensities, and an inconsistent temperature (10 or 20 K) for the 5.5 GPa pattern.

**Claims affected.** C-01, C-02, C-03, C-05, A-06.

**What would close it.** Moment detection limit at 9.9 GPa, widths and integrated intensities, a second magnetic reflection, patterns at 8-9 GPa.

## Topic 5: X-ray emission spectroscopy and the IAD analysis

**What the paper does.** Fe Kbeta spectra at 300 K in a membrane DAC, 10 keV excitation, Ge(620) analyser, 1.2 eV resolution; FeS2 as S = 0 reference; IAD gives S/S0, with errors from photon statistics in 7050-7060 eV (Fig. 3; Methods p. 7).

**What standard practice requires.** An IAD needs a defined normalisation and window, references measured under the same conditions and a calibration of the IAD to the moment; covalency is known to contribute [C-011, C-012], and spin-state changes are the usual reading of satellite loss under pressure in Fe compounds [C-013, C-025].

**Assessment.** Gap. The spectra are clean and the resolution is good, and the paper itself states that the IAD is covariant with covalency and that nothing is orbital-resolved. Missing: window, normalisation, alignment, the pressure of the FeS2 reference, the definition of S0 (the ambient point is 0.93), an absolute calibration, a check that the 300 K spin signal is representative of the 10-20 K moment, and the SI note the main text promises. The non-monotonic 7.1 and 9.4 GPa points exceed their error bars.

**Claims affected.** D-02, D-03, D-04, D-05, G-01, G-02, G-03.

**What would close it.** Stated processing, a calibration to a known moment, spectra of an Fe sulphide of known spin state under pressure, temperature dependence of the satellite.

## Topic 6: Transport and the evidence for superconductivity

**What the paper does.** Four-probe dc resistivity in a DAC with Daphne 7373, Pt leads and silver epoxy; ruby at ambient temperature; curves to 2 K at 0 to 12 GPa; onsets marked by arrows at 10 and 22 K; T^2 fits over 2-40 K (Methods p. 7; Fig. 4; SI Fig. S3).

**What standard practice requires.** A resistive drop is supported by zero resistance, field or current dependence, or susceptibility; in a solid-medium DAC zero resistance is often unreachable, so field and current dependence are the usual tests [C-001].

**Assessment.** Gap on the superconductivity, sound on the normal state. The curves are clean, the sample is carried through the insulator-to-metal evolution, and the room-temperature resistivities near 1 x 10^-3 ohm cm agree with a metallic state [C-008]. The 7.5 GPa drop is 3.5%, the 8.2 GPa drop 58%, neither reaches zero, and no field or current test is given; the drops sit 1.4-3.5 GPa below the pressures at which other studies find superconductivity (9.6 to 11 GPa), and nothing is seen at 12 GPa, where those studies find it, or at 9.8 GPa, where [C-008] does [C-001, C-005, C-008]. The T^2 coefficient is not given with an uncertainty.

**Claims affected.** E-02, E-03, E-04, E-05, E-06, A-04, F-02.

**What would close it.** Field and current dependence of the 8.2 and 7.5 GPa curves, ac susceptibility, an explanation of the pressure offset to other work.

## Topic 7: Combining experiments to argue coexistence and decoupling

**What the paper does.** The headline claims compare quantities obtained in different cells, at different temperatures and on different sample forms: order (neutron, 10-20 K, powder, Pb scale), local spin (XES, 300 K, crystals, ruby), superconductivity (transport, down to 2 K, crystals, ruby at ambient temperature).

**What standard practice requires.** A coexistence claim is shown on one sample, or with a probe that sees both; a comparison of two moments needs the same temperature and units [C-004 for the practice of aligning S0 with 4 muB].

**Assessment.** Gap. The cross-experiment comparison is the main logical step of the paper and none of the alternatives to it (pressure-scale offset, phase separation, a gradient in the powder, temperature differences) is tested. The authors state the limits of the interpretation (nothing is orbital-resolved; the picture is not a direct measurement) and propose a finer neutron mesh.

**Claims affected.** F-01, F-02, F-03, G-01, G-02, G-03, G-04.

**What would close it.** Muon or Moessbauer measurements of order and susceptibility on the same sample, or resistivity and neutron data on the same crystal in a common cell.

## Topic 8: Statistics, uncertainties and replication

**What the paper does.** Refinement and photon-statistics errors are quoted; the moment is 1.4(2), 1.4(2), 1.3(2) muB; pressure errors are given for the neutron data; ranges of 6.5 +/- 1 and 9.0 +/- 0.8 GPa derive from the spacing of pressures; no statement of the number of crystals or runs.

**What standard practice requires.** Uncertainties that include calibration and are carried into derived quantities; the number of independent samples per result.

**Assessment.** Gap. The pressure uncertainties are not carried into the overlap, the ordered-moment errors are large (+/-14%), the number of independent crystals per technique is not stated, and each curve and spectrum is a single run.

**Claims affected.** A-03, C-02, C-03, E-05, F-01, D-04.

**What would close it.** A table of values with errors; replicate crystals and runs.

## Topic 9: Availability of data and supplementary material

**What the paper does.** CIFs deposited under CCDC 2543119-2543124; neutron data at two ILL DOIs; XES and transport data "upon reasonable request" (Additional information, p. 9). The SI covers XRD, neutron and transport but not XES.

**What standard practice requires.** The data behind each headline figure are deposited or shown; the supplementary material includes the processing for each technique.

**Assessment.** Partly sound. Deposits exist for the structural and neutron data, which could not be opened from this environment; the XES spectra and resistivity curves that carry the headline claims are not deposited, and the XES details promised in the main text are missing.

**Claims affected.** A-05, D-02, D-05.

**What would close it.** Deposit of XES spectra, resistivity data and the XES supplementary note.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind main results available | departs | A-05; Topic 9 |
| P-2 | Analysis described well enough to repeat | departs | D-02, E-02; Topics 5, 6 |
| P-3 | Quantities carry uncertainties and origin | departs | A-03, C-02, E-05, D-04; Topic 8 |
| P-4 | Uncertainties carried into derived quantities | departs | F-01, D-05; Topic 8 |
| P-5 | Calibrations described | departs | A-02, A-03, D-02; Topics 2, 5 |
| P-6 | Control where effect should be absent | complies | E-02, C-02; the 5.5 and 9.8 GPa curves, the 9.9 GPa pattern and the FeS2 reference exist, but the nulls lack detection limits |
| P-7 | Each interpretation tested against ordinary alternatives | departs | F-02, F-03, G-02, B-05; Topic 7 |
| P-8 | Steps from raw data to plot described | departs | D-02, C-03; Topic 5 |
| P-9 | Unprocessed data shown or available | departs | A-05; Topic 9 |
| P-10 | Features survive reasonable processing changes | departs | D-02, D-05, E-05; Topics 5, 6 |
| P-11 | Tier-3 evidence excludes ordinary explanations | departs | F-02, F-03, G-02; Topic 7 |
| P-12 | More than one independent measurement on the same sample | departs | F-02, G-01; Topic 7 |
| P-13 | Conclusions no stronger than results | departs | F-02, G-02, G-04; Topic 7 |
| P-14 | Values beyond established limits accounted for | departs | E-02, E-03, E-04, E-06; Topic 6 |
| P-15 | Same value wherever it appears | departs | A-06, H-01, H-02, C-05; Topics 1, 4 |
| P-16 | Derived numbers recomputable | complies | F-01, E-05, A-03; the midpoints, the A values and V = abc recompute, with two Table S1 uncertainties inconsistent |
| P-17 | Figures show what the text says | departs | D-03, D-04, B-03; Topics 3, 5 |
| P-18 | Separate panels show different data | complies | C-03; Figs. 2 and S2 are the same patterns with and without fits and are not presented as separate measurements |
| P-19 | Number of independent samples stated | departs | A-01, E-04; Topic 8 |
| P-20 | Effect sizes with uncertainties, not thresholds | departs | C-02, E-02, E-05; Topic 8 |
| P-21 | Analysis choices fixed in advance or disclosed | not enough detail to tell | D-02; Topic 5 |
| P-22 | Scatter is what the measurement should give | departs | D-03, B-03; the 7.1 and 9.4 GPa XES points differ by two error bars, R factors vary in Table S1 |
| P-23 | IAD-to-spin relation calibrated for this system | departs | D-02, D-05; Topic 5 |
| P-24 | Spin-state and covalency changes excluded | departs | D-02, G-02; Topic 5 |
| P-25 | Medium hydrostatic over the range | departs | A-04; Topic 2 |
| P-26 | Pb EOS used within range and temperature | departs | A-03; Topic 2 |
| P-27 | Cross-cell pressure consistency | departs | A-03, F-01, E-04; Topic 2 |
| P-28 | Resistive drop backed by zero resistance or field, current, susceptibility test | departs | E-02, E-03; Topic 6 |
| P-29 | Loss of order corroborated by an independent probe | departs | C-02; corroborated by the uncited study [C-006], not by this paper |

## Effect on verdicts

No verdict changed. The Phase 5 look at the cross-experiment logic (Topic 7) and at the neutron and XRD lattice parameters (Topic 2) was already built into the Phase 3 blocks A-03, F-01, F-02 and G-01, and it left their verdicts as written.
