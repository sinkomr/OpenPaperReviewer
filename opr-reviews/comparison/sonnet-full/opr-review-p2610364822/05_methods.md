# Phase 5: Methods deep-dive

Claim ids with two digits (C-05) are claims; three-digit ids (C-003) are citations.

## Topic 1: Sample preparation and composition

**What the paper does.** Cu and Nb are arc-melted, RF-levitation melted and annealed (Sec. II.I). Two samples are reported out of more than 50 prepared. Nominal compositions of 10 and 20 wt% Nb are used throughout. Nb enrichment at the surface (the "cocoon effect") is reported. EDX/EDS composition analysis is "to be shown elsewhere". The anneal is 1-2 h in one place and 48 h in another, and its temperature of 1100 °C is above the stated Cu melting point.

**What standard practice requires.** Composition measured on the samples whose properties are reported (P-39, P-40), a stated and consistent heat treatment, and replicate samples with the spread between them (P-44 to P-46). The solubilities quoted from the Cu-Nb literature [14], [24]-[26] are records that match; their contents were not opened.

**Assessment.** Gap. The measured strips have no composition, the cocoon effect means the nominal values may not describe them, and the processing is stated inconsistently. A strength: the preparation route is described step by step, with temperatures and ramp rates.

**Claims affected.** A-01, A-03, A-04, A-09, B-07.

**What would close it.** EDX/WDS maps of the measured strips, one consistent processing record per sample, and measurements on several independently prepared samples.

## Topic 2: Microstructure

**What the paper does.** SEM images in backscatter mode at 30 kV are described; the images are not in the PDF. Three numbers are given (d_m, D_m, density), and the Conclusion gives a different mean diameter.

**What standard practice requires.** Images with scale bars, the number of grains measured, the definition of each size, imaging conditions and distribution plots (P-37, P-38).

**Assessment.** Gap. The numbers are mutually inconsistent (A-07) and the images are absent (A-06). The micrometre scale contradicts the use of "nano" in the title (A-02).

**Claims affected.** A-02, A-06, A-07, D-07.

**What would close it.** The images and histograms for the measured strips with the definitions of the sizes.

## Topic 3: Magnetometry and ac susceptibility

**What the paper does.** ZFC and FC M(T) of Cu10wt%Nb at 15, 35, 65, 150 Oe (Figs. 1-2); ac susceptibility of Cu20wt%Nb at 1-5 Oe, 75 Hz, h_exc = 5 Oe (Figs. 3-6); M(H) loops at 2 and 3 K (Figs. 9-13). Two-step shielding is observed.

**What standard practice requires.** Sample orientation and demagnetisation, a stated criterion for each transition, a shielding fraction from the sample volume, and for ac susceptibility amplitude and frequency dependence of the second step (P-25, P-27, P-35, P-36, P-50, C-007).

**Assessment.** Partly sound. The curves show a two-step response whose second step shifts with field (B-01, B-03), which is a recognisable behaviour of a granular superconductor. The gaps are the definitions of TcJ, Hc1J and Hc2J, orientation and demagnetisation, normalisation (the chi' scale is arbitrary), and the absence of an amplitude dependence. Sample identity in Fig. 12 is inconsistent, and the field axis of Fig. 9 is labelled in kOe up to 300.

**Claims affected.** B-01 to B-06, E-04.

**What would close it.** The h_exc and frequency dependence of the second step, a normalised chi', a stated criterion for each characteristic field and uncertainty, and field orientation.

## Topic 4: Transport and critical-current measurement

**What the paper does.** R(T) at several fields and three angles in an "ac" mode (Figs. 14-15); V(I) at 2 K and 4 K with a 10^-7 V criterion (Figs. 16-18); strips 0.4 × 0.2 × 0.01 cm³. A Hall sensor is wired in series with the sample.

**What standard practice requires.** Terminal geometry and voltage-lead spacing, excitation current and frequency, a zero-resistance value, heating checks for currents of 0.1-0.2 A, and a criterion that exceeds the noise (P-24, P-30 to P-33, P-23).

**Assessment.** Gap. The 0.1 µV criterion is at the level of the baseline scatter visible in Fig. 18; the V(I) curves of Fig. 17 and Fig. 18 for the same sample and temperature disagree on the size and field dependence of Ic (C-04, C-05); J_c is not reproduced from the stated cross-section (C-04). The strength is that raw V(I) data are shown for many fields, so that part can be examined.

**Claims affected.** C-02 to C-06, C-07.

**What would close it.** Contact geometry, an excitation scan, repeat V(I) sweeps with the criterion changed, and Ic(H) with error bars.

## Topic 5: Field calibration with a Hall sensor

**What the paper does.** A micro-Hall sensor (5.0 × 0.2 × 0.01 mm³, ten bridges) in series with the sample gives two residual-field readings (0.19 and 0.23 Oe, mean 0.21 Oe).

**What standard practice requires.** Sensor type and sensitivity, calibration data, offset handling, the field and reset history of the magnet before each run (P-5, P-48, P-49).

**Assessment.** Gap. None of these is given. The computation of the mean is right. A field accuracy of about 1 Oe is needed to resolve a 24 Oe period; the paper does not show it has this.

**Claims affected.** C-01, C-05, C-06, E-01.

**What would close it.** Sensor data, a field-versus-nominal-field calibration curve and the magnet history.

## Topic 6: Data processing and the model fit

**What the paper does.** Ic is taken at a voltage criterion; Ic(0) = 156 mA is the normalisation; Eq. 45 is used with H_1 set to 15 Oe or 99.93 Oe, ζ = 0.065, R/λ = 1.5, and an exponent changed from 1/2 to 2 for clarity (Eq. 55). The fit is in a figure that is missing.

**What standard practice requires.** The fit model stated in full, parameters with their basis and uncertainties, residuals, and robustness of the result to the choices (P-9 to P-11, P-41 to P-43).

**Assessment.** Gap. The parameters are not consistent (Eq. 48 as printed is not a constant; read as the constant in sin(ζH), ζ = 0.065 needs H_1 ≈ 62 Oe, which is not stated, and implies a 97 Oe period; the paper's "24 Oe" comes from the exponent-2 curve). The claim that no adjustment was made (E-07) is not correct.

**Claims affected.** C-06, D-06, D-07, E-01, E-02, E-07.

**What would close it.** The data and both model curves with fitted and fixed parameters listed, and the residuals.

## Topic 7: Consistency between techniques and recomputed numbers

**What the paper does.** Many derived values: cooling rate, ξ, λ, κ, resistivity, E_J, junction diameter. They were recomputed in this review (7).

**What standard practice requires.** Derived numbers that follow from their inputs and agree with each other (P-16, P-17).

**Assessment.** Mixed. Arithmetic that is right: Eq. 5 (about 2 eV against the stated 1 eV, same order), λ(2 K), κ, the flux-quantum area (Eq. 59), the final diameter of 1.047 µm, and the Hall mean. Arithmetic that is not: Eq. 20 (5 × 10^-23, not 5 × 10^-24 Ω), Eq. 61 (missing square root and an order of magnitude in the printed length), the ξ(0) estimate (1700 Å against 1220 Å for the stated inputs), the claimed 21 Å difference (the numbers give 210 Å), and the J_c against the plotted current range. ξ(2 K) is smaller than ξ(0) in the same sample.

**Claims affected.** A-05, C-04, C-07, D-01 to D-07.

**What would close it.** A re-derivation with consistent definitions and units.

## Topic 8: Statistics, replication and availability

**What the paper does.** Two samples; no repeats; no uncertainties on any reported number; no data or code availability statement; supplementary items referred to are absent; a private note to a co-author sits in the "Supplementary material" section.

**What standard practice requires.** Replicates, uncertainties, and data and analysis availability (P-1, P-2, P-3, P-20, P-44).

**Assessment.** Gap. The raw V(I) data are shown for many fields, which is a partial strength; the extraction of Ic(H) and J_c and everything on microstructure cannot be checked.

**Claims affected.** All quantitative claims; A-03, C-05, C-06.

**What would close it.** Data deposit and uncertainty analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; F-01 |
| P-2 | Analysis detail | departs | Topics 6, 7; A-05, D-06 |
| P-3 | Uncertainties stated | departs | B-05, B-06, Topic 8 |
| P-4 | Uncertainties carried | departs | D-01 to D-07 |
| P-5 | Calibration described | departs | C-01; Topic 5 |
| P-6 | Control comparison | departs | C-06, E-01; Topic 3 |
| P-7 | Protection against expectation | departs | E-07; Topic 6 |
| P-8 | Alternatives tested | departs | B-04, E-01, E-03 |
| P-9 | Processing steps described | departs | B-05, B-06, C-04; Topic 6 |
| P-10 | Unprocessed data shown | departs | C-05, C-06; Topic 4 |
| P-11 | Robustness to processing | departs | C-06; Topic 6 |
| P-12 | Evidence in proportion to claim | departs | E-01, E-06 |
| P-13 | Independent lines of evidence | departs | E-04, E-03 |
| P-14 | Conclusions match results | departs | E-05, E-04 |
| P-15 | Values beyond limits | not enough detail to tell | B-05, D-01, D-04 |
| P-16 | Same quantity, same value | departs | A-01, A-07, A-09, B-06, C-04 |
| P-17 | Recomputable numbers | departs | Topic 7 |
| P-18 | Figures show what text says | departs | A-06, C-05, B-06; Fig. 12 and Fig. 9 |
| P-19 | Separate data in separate panels | complies | Figs. 3-6, 14-15, 17-18 appear to be different curves; none was found duplicated |
| P-20 | Sample size stated | departs | A-01, A-03 |
| P-21 | Effect sizes with uncertainty | departs | C-06 |
| P-22 | Analysis choices disclosed | departs | C-06, E-07 |
| P-23 | Scatter fits the measurement | not enough detail to tell | C-04, C-05; Fig. 18 |
| P-24 | Zero resistance, residual value | departs | B-02, C-02, C-07 |
| P-25 | Shielding fraction, field known | departs | B-03, B-04 |
| P-26 | Thermodynamic signature | departs | no heat capacity; B-04 |
| P-27 | Definition of each Tc | departs | B-02, B-04 |
| P-28 | Response to field and current | departs | C-02, C-05 |
| P-29 | Which phase superconducts | departs | B-07 |
| P-30 | Terminals and contacts | departs | Topic 4 |
| P-31 | Resistance to resistivity | departs | C-04, C-07 |
| P-32 | Current distribution | not enough detail to tell | C-03 |
| P-33 | Excitation level and heating | departs | C-02; Topic 4 |
| P-34 | Moment from signal; orientation | departs | Topic 3 |
| P-35 | Demagnetising field | departs | B-05, B-06 |
| P-36 | Quantities from M(T), chi(T) | departs | B-04; Topic 3 |
| P-37 | How much of sample examined by SEM | departs | A-06, A-07 |
| P-38 | SEM conditions | complies | 30 kV backscatter is stated in captions; no coating or charging statement |
| P-39 | Composition measured | departs | B-07, A-04 |
| P-40 | Sampled volume, phase specificity | departs | A-04 |
| P-41 | Model form justified | departs | D-06, E-01 |
| P-42 | Residuals, goodness of fit | departs | E-02 |
| P-43 | Fixed parameters and basis | departs | D-06, E-07 |
| P-44 | Samples made, measured, showing effect | departs | A-03 |
| P-45 | Independent preparations | departs | A-03 |
| P-46 | Variation related to sample properties | departs | A-03, B-06 |
| P-47 | Period against enclosed area | departs | D-07, E-01 |
| P-48 | Field at the sample, remanent field | departs | C-01 |
| P-49 | Thermal and field history, ZFC/FC | not enough detail to tell | B-01, C-05 |
| P-50 | ac amplitude/frequency dependence | departs | B-04 |
| P-51 | Ic(H) peak and decay and area consistent with microstructure | departs | C-05, E-01, D-07 |
| P-52 | Critical-state model assumptions | not enough detail to tell | B-04; the models [45], [46] are cited but not applied quantitatively |

## Effect on verdicts

No verdict changed.
