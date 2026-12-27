# Methods deep-dive

## Topic 1: Carrier-density proxies (ΔR/R and coherent acoustic phonon amplitude)

**What the paper does.** It uses |ΔR/R|max (1.55 eV probe) and the 27 GHz CAP amplitude Aphonon as relative measures of the photocarrier density n (p. 2; S3). Both are calibrated against E² at a 2 eV pump (Fig. 1c), and against E⁴ and E⁶ at 0.97 and 0.71 eV (Fig. 2c,d; Fig. S14). In the crossover datasets, only one proxy is used per dataset: |ΔR/R|max for Fig. 3a–c and Aphonon for Fig. 3d–i (Fig. 3 caption). The MIR traces carry no |ΔR/R|max because of different time sampling (Figs. S10, S11). The definition of |ΔR/R|max is given as the extremum "near time-zero" (Fig. 1 caption) but as the value "at a pump–probe delay of 500 fs" (S3A). Model support for proportionality outside the calibrated regimes comes from a 1D SBE model and Hubbard maps adapted from [36] (S3B, S3C, Figs. S7, S8).

**What standard practice requires.** A transient observable used as a density proxy should be shown proportional to absorbed density over the regime where conclusions are drawn (ultrafast-spectroscopy item 6). For a displacive CAP, the strain amplitude scales with deposited energy, not carrier number (Thomsen et al. 1986 [C-013], record only). Proportionality to n therefore needs the energy per pair to be constant.

**Assessment.** Sound in the linear and two- or three-photon regimes, where both proxies follow the expected laws. There is a gap in the crossover regime: no dataset there shows both proxies. The near-E² field dependence at 0.42 and 0.38 eV is measured only with Aphonon, where field-dependent energy per pair or heating would also enter. The paper's statement "no measurable change of phonon frequency was resolved" (Methods, p. 7) argues against strong heating.

**Claims affected.** A-03, A-05, C-04, C-05, F-01, F-02, F-03.

**What would close it.** Report both proxies for one crossover-regime scan. The 0.56 eV dataset already has ΔR/R. Alternatively, resample the MIR traces to extract |ΔR/R|max at 0.42 eV and compare its field exponent with Aphonon. Also state which delay defines |ΔR/R|max.

## Topic 2: Field calibration and pulse duration

**What the paper does.** Fields are computed from fluence, using the 1/e² diameter (130 µm pump), a stated "∼100 fs" duration (Methods, p. 7) and vacuum peak fields. The internal field is taken as Ea/2 using ε1 ≈ 9 (S9). In S2 the pulse durations are measured by cross-correlation with the 65 fs probe: NIR 100 fs and MIR 140 fs cross-correlation widths, giving 75 and 125 fs after deconvolution (recomputed: 76 and 124 fs). The probe spot is 80 µm, against a 130 µm pump.

**What standard practice requires.** Peak field should be computed from the measured duration of each beam, with the pulse-shape assumption stated (pulse-characterization item 1). It should be cross-checked in situ against a known field-dependent feature (strong-field item 1). Uncertainties should be propagated to E, Ep and γK.

**Assessment.** Gap. The duration used for each regime in the field conversion is not stated. Using 100 fs for both would misstate the NIR and MIR fields by about 12–15% in opposite directions, and Ep (∝ E²) by about 25–30%. No field uncertainty is given. With an 80 µm probe on a 130 µm pump (both 1/e² diameters), the pump intensity at the probe's 1/e² radius is exp(−2 × 40²/65²) ≈ 0.47 of the peak, and the probe-weighted mean is 1/(1 + 40²/65²) ≈ 0.73 of the peak (about 0.85 in field). This spatial averaging is treated only in the S9 toy model, not in the fits. The in-situ check on the field is the agreement of the step positions with Δ + Ep, which is circular for D-05.

**Claims affected.** A-06, D-04, D-05, C-03, C-06.

**What would close it.** State the duration used for each pump, give field uncertainties, and propagate them to Ep and the predicted resonance positions.

## Topic 3: Fitting and model selection

**What the paper does.** Field dependences are fitted to the tunneling form A E² exp(−Eth,eff/E) (S5 Eq. 15) and compared with fixed-order power laws E^{2N} (Eq. 16). Eth,eff values are given without uncertainties (S5). Polarization dependences are fitted to 2- and 4-fold harmonics, with uncertainties and 2σ limits (Table I).

**What standard practice requires.** The preferred model should be compared with named alternatives using a stated criterion, with residuals and parameter uncertainties (model-fitting items 1–5). The free parameters should be ones the data can resolve.

**Assessment.** Gap for the field fits. The power law is compared only with fixed integer order. On digitized data, a free power law fits as well as or better than the tunneling form (Fig. 3c: exponent 5.6, RSS 0.36 against 0.50; Fig. 3f: exponent 1.75, RSS 10.1 against 13.3). Over field ranges of 1.45 to 2.5 the data cannot separate the two forms. The stated Eth,eff for 0.56 eV does not reproduce Fig. 3c (C-06). The polarization analysis is sound: harmonic amplitudes with uncertainties and detection limits (Table I).

**Claims affected.** C-04, C-05, C-06, C-07, C-09, F-01 to F-04.

**What would close it.** Tabulated data with errors. Fits of the tunneling form, a free power law and a saturated or sequential multiphoton model, with an information criterion and parameter uncertainties. Scans to larger Eth/E.

## Topic 4: Keldysh parameter and regime placement

**What the paper does.** It uses the many-body form γK = ħω/(eEξ) with ξ = 1.96a (S9 Eq. 24; Oka [C-008]) and the internal field. It plots γK on the top axes of Figs. 2e and 3. Fig. 4 uses ξ = a. The ponderomotive energy uses the band picture with m* = 0.45 me [C-004].

**What standard practice requires.** The regime should be placed with one consistent framework, and the sensitivity of the placement to the definition should be shown (P-57; Kruchinin et al. [C-003]; Murakami et al. [C-012]).

**Assessment.** Gap. With the paper's own m* and Ep, the band Keldysh parameter √(Δ/4Ep) is 2.9, 1.5 and 1.2 for Fig. 3a, d and g, against 0.78, 0.41 and 0.34 in the many-body form. The ordering of the datasets is the same in both, so the relative claim (γK decreasing by a factor of 2.4 from Fig. 3a to Fig. 3g) is robust. Whether the data lie below 1 is not. The Fig. 2e γK axis (2.2–2.8) does not follow from Eq. 24 at the stated field (1.85–2.34 recomputed; group B note). The quasi-static scale of the cited many-body theory (about 25 MV/cm internal) is 5–6 times larger than the fitted Eth,eff.

**Claims affected.** C-03, F-01, F-02, F-03, F-05, F-07.

**What would close it.** Give γK in both conventions, explain the Fig. 2e axis, and identify an experimental marker of the crossover that does not depend on the definition.

## Topic 5: Samples, characterization and reproducibility

**What the paper does.** Crystals are grown by CVT (750 → 700 °C, 7 days), with EDX, Raman and XRD stated but not shown. They are cleaved along [001] and measured in vacuum below 7 × 10⁻⁷ torr at 90 K (Methods, pp. 6–7). SHG confirms orientation (S1). Temperature dependence through TN is shown (Fig. S13).

**What standard practice requires.** State how many crystals were measured, which crystal each dataset comes from, and whether the features reproduce across independent growths (reproducibility items 1, 2). Show the characterization data (crystal-growth items 3, 5).

**Assessment.** Gap in disclosure. The number of crystals and the mapping of datasets to crystals are not stated, and no repeat scan is shown for any step. Each step (Δ/3, Δ/5, Δ/6) rests on one frequency scan at one field. The growth route and the vacuum and cleaving protocol are sound and standard.

**Claims affected.** A-01, C-01, C-02, D-01.

**What would close it.** A sample table (crystal, thickness, datasets) and at least one repeated frequency scan on a second crystal.

## Topic 6: Alternatives tested by measurement

**What the paper does.** It argues against avalanche ionization (S12: energy balance, intensity against the Rajeev onset [C-007], discrete thresholds), defects (S3D), magnetism-specific channels (Fig. S13) and the 2.22 eV structure (S6). These arguments are mostly by estimate.

**What standard practice requires.** Ordinary alternatives to a tier-3 interpretation should be excluded by measurement where possible (core controls item 3).

**Assessment.** Partly sound: the TN test is a measurement, and the avalanche energy balance is a clean estimate (recomputed: Kmax,h = 0.47 eV against EII = 2.0 eV). Not addressed: sequential or resonance-enhanced absorption through the d–d levels at about 1.1 and 1.7 eV reported in [22] [C-002]. These coincide with 2 × 0.56, 3 × 0.38 and 4 × 0.42 eV. Saturation of such an intermediate step would lower the effective order in the same way as the observed near-E² laws.

**Claims affected.** C-04, C-05, C-09, D-06, F-01.

**What would close it.** A pump-photon-energy scan that crosses a d–d resonance at fixed order, or a fluence dependence of the d–d bleach in a sub-gap pump with a near-infrared probe.

## Topic 7: Simulations

**What the paper does.** It uses a time-dependent Gaussian variational Hubbard model on a square lattice with decoherence, a 100 fs pulse and ξ = a (S10; Fig. 4). It adds a Keldysh two-band toy model with Gaussian pulse and beam averaging (S9, S11).

**What standard practice requires.** Benchmark the model against the observables compared, match its parameters to experiment, and state what the mean-field level misses (P-56; Murakami et al. [C-012]).

**Assessment.** The simulations reproduce the qualitative features compared: persistence of resonances and tunneling-type field laws. They do not include the ponderomotive blueshift seen in experiment; they show a redshift instead. Their γK convention differs from the experiment's. The toy model's own averaging analysis shows a fitted-threshold bias of 25% even at γK,peak ≈ 0.35. The code is not available.

**Claims affected.** E-02, E-04, E-05, E-07, E-08, E-10, F-04.

**What would close it.** Simulations with NiPS3 parameters, the experimental γK convention and pulse durations, and the code deposited.

## Topic 8: Availability

**What the paper does.** "All data and code needed to evaluate and reproduce the results in the paper are present in the paper and/or the Supplementary Materials" (p. 8). No repository is given.

**What standard practice requires.** Numerical data behind main figures, and simulation code, should be deposited or tabulated (core availability items 1, 2).

**Assessment.** Gap. The data exist only as plotted points. The analysis here had to digitize Fig. 3. The simulation code is described in S10 well enough to rewrite in outline, but no parameters file or code is given.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Deposit the Fig. 2–4 data and the simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code availability | departs | Topics 7, 8 |
| P-3 | Uncertainties on quantities | departs | Topics 2, 3; C-06 |
| P-4 | Uncertainty propagation to Ep, γK | departs | Topic 2; D-05 |
| P-5 | Field calibration described | not enough detail to tell | Topic 2; A-06 |
| P-6 | Null or control comparison | complies | Fig. 1c, Fig. 2; A-03, B-01, B-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested by measurement | departs | Topic 6; C-05 |
| P-9 | Processing steps described | complies | S4; A-03 |
| P-10 | Unprocessed data shown | complies | Figs. S10–S12 |
| P-11 | Robustness to proxy choice | departs | Topic 1; A-05 |
| P-12 | Tier-3 evidence excludes alternatives | departs | F-01; Topic 6 |
| P-13 | Independent lines of evidence | complies | F-01 (steps, field laws, polarization, theory) |
| P-14 | Conclusions match results | departs | F-04, F-06, F-10 |
| P-15 | Values beyond limits without comment | departs | Topic 4; C-05 |
| P-16 | Same quantity, same value | departs | A-06; Topic 4; A-03 |
| P-17 | Derived numbers recomputable | complies | D-04, D-05, C-10 |
| P-18 | Figures match stated parameters | departs | C-06 |
| P-19 | Separate panels, separate data | complies | Figs. 2–3, S10–S12 |
| P-20 | Number of samples stated | departs | Topic 5 |
| P-21 | Effect sizes with uncertainties | complies | Table I; C-08, C-09 |
| P-22 | Analysis choices disclosed | not enough detail to tell | Topic 3 |
| P-23 | Scatter against noise | complies | C-09; Table I |
| P-24 | Excitation parameters stated | complies | Methods p. 7; Topic 2 |
| P-25 | Damage or heating excluded | not enough detail to tell | Topic 1 (phonon frequency unchanged) |
| P-26 | Time zero and coherent artefact | complies | S2; A-03 note |
| P-27 | Proxy assignment to density tested | departs | Topic 1; A-05 |
| P-28 | Field calibrated in situ | departs | Topic 2 |
| P-29 | Focal and temporal averaging | departs | Topic 2; E-10 |
| P-30 | Pump parameters at sample | not enough detail to tell | Topic 2; A-06 |
| P-31 | Expected power law and polarization | complies | B-01, B-02, B-04 |
| P-32 | Photo-induced change excluded | not enough detail to tell | Topic 1 |
| P-33 | Pulse shape and deconvolution | complies | S2; A-06 |
| P-34 | Coherent artefact vs pulse | complies | S2 |
| P-35 | Retrieved vs measured FROG | not applicable | S2 uses cross-correlation for the pump |
| P-36 | Measuring crystal suitable | not enough detail to tell | S2 |
| P-37 | Where pulse measured | complies | S2 (at the sample position) |
| P-38 | Model form justified | departs | Topic 3; C-04 |
| P-39 | Correlated parameter uncertainties | departs | Topic 3; C-06 |
| P-40 | Weighting and residuals | departs | Topic 3 |
| P-41 | Model-selection criterion | departs | Topic 3; C-04, C-05 |
| P-42 | Fixed parameters disclosed | complies | S5 (N fixed) |
| P-43 | Samples measured and typical | departs | Topic 5 |
| P-44 | Independent preparations | not enough detail to tell | Topic 5 |
| P-45 | Sample history | complies | Methods p. 7 (fresh cleave, vacuum) |
| P-46 | Comparison with other laboratories | complies | A-02, A-04; C-07 for field scales |
| P-47 | Growth route reported | complies | A-01 |
| P-48 | Competing phases checked | not enough detail to tell | A-01 (XRD stated, not shown) |
| P-49 | Measured composition | not enough detail to tell | A-01 (EDX stated, not shown) |
| P-50 | Homogeneity, single grain | complies | S1 SHG |
| P-51 | Sample per measurement | departs | Topic 5 |
| P-52 | Origin of σ1(ω), d–d bands | departs | A-02; Topic 6 |
| P-53 | Anisotropy relative to axes | complies | B-04; S1 |
| P-54 | Imported DFT quantities | departs | D-03; ref_35 |
| P-55 | Calculated vs measured masses | departs | D-03 |
| P-56 | Hubbard model matched to experiment | departs | Topic 7; E-02, E-08 |
| P-57 | Keldysh definition consistent | departs | Topic 4; C-03 |
| P-58 | Ponderomotive shift vs field | departs | D-05, D-06 |
| P-59 | CAP amplitude ∝ density | departs | Topic 1; A-05 |
| P-60 | Low-order alternatives tested | departs | Topic 6; C-04, C-05 |

## Effect on verdicts

No verdict changed.
