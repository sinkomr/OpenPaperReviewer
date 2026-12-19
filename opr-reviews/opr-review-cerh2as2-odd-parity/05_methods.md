# Phase 5: Methods deep-dive

## Topic 1: From spectra to Delta K

**What the paper does.** Two-peak Gaussian fits; K from the peak frequency corrected with nu_Q and theta (p. 6); Delta K from Eq. 1, i.e. K(0.06 K) - K(0.6 K) plus a linear normal-state slope times 0.54 K (p. 8). Raw spectra are shown at three fields (Fig. 2A-C) and at 0.6 K and lowest T for four fields (Fig. S4).

**What standard practice requires.** The fitting model justified by the spectra and residuals shown; the slope range and its uncertainty stated and propagated; robustness of the headline number to the processing choice (T-MODEL-FITTING 1, 4, 7; C-PROCESSING 1, 3). Ref. 35 (C-011) shows how much a Knight-shift conclusion can hinge on measurement conditions.

**Assessment.** Gap. At 1.2 and 8 T the fits are appropriate and K(T) is shown, so the processing is visible. But (a) the slope range for Eq. 1 is not stated, and at 8 T the sign of Delta K depends on it: this review gets -0.003% to +0.007% for two reasonable ranges, against +0.012 +- 0.003% plotted; (b) the plotted error bars do not appear to include the slope uncertainty; (c) at 4.5 and 6 T the SC-state spectra contain a split As(2) line overlapping As(1), which the two-peak model cannot describe; (d) K(T) and spectra are not shown for 6 and 10 T, although both enter Fig. 3B.

**Claims affected.** D-01, D-04, D-07, D-08, D-09, D-14, E-03.

**What would close it.** State the slope range; propagate its uncertainty into Delta K; show K(T) and the fits at 6 and 10 T; show the 4.5 and 6 T SC-state fits with all components.

## Topic 2: RF heating and sample temperature

**What the paper does.** Sample immersed in the mixture; phase-detection heat-up test (refs 35, 36) at 1.2, 4.5 and 8.0 T; power chosen at the arrows of Fig. S3 (SM pp. S3-S4).

**What standard practice requires.** A heat-up test at every field where an SC-state Knight shift is used, with the bound on the electron temperature it implies (T-NMR-MUSR 2; T-CRYOGENICS-THERMOMETRY 2, 5; C-011).

**Assessment.** Sound at 1.2 T; adequate at 4.5 T; at 8 T the chosen power is about 2 dB below a power that suppresses superconductivity, and the test bounds the electron temperature only below ~0.13-0.15 K because the detection intensity is flat below that (Fig. S3E). No test at 6 or 10 T. The 8 T 1/T2 data (Fig. 4), which drop below T_SC, are independent support that the nuclei see the SC state. The paper's own data show heating rises with field, which makes the untested 10 T point the weakest.

**Claims affected.** A-07, D-04, D-08, D-14.

**What would close it.** Heat-up tests at 6 and 10 T; at 8 T, Delta K at two RF powers.

## Topic 3: Two set-ups and field alignment

**What the paper does.** Setup 1 (horizontal magnet, < 7 T) and setup 2 (vertical magnet, > 7 T), each with a single-axis rotator; theta ~ 1.6 and ~7.3 deg from normal-state peak positions (Figs. S1, S2).

**What standard practice requires.** The field direction known for each data set, and a comparison across set-ups at an overlapping field when a conclusion depends on data from both (T-SAMPLE-ENVIRONMENT 1; C-CONTROLS 1).

**Assessment.** Gap. The method of finding theta is sound and the 7.3 deg value is well constrained; 7.3 deg is far below the 35 deg at which SC2 disappears (ref. 5, C-009), so the high-field state is still SC2. But every Delta K < 0 comes from setup 1 and every Delta K >= 0 from setup 2, and no field was measured in both, although setup 2 reached ~5.8-6 T (Fig. S2B). Whether the same crystal and coil were used is not stated. The change of RF frequency (about 9 MHz at 1.2 T to about 58-73 MHz at 8-10 T) changes RF penetration and heating, which the paper notes. A tilt of 7.3 deg changes the projected susceptibility by only ~1% (cos 7.3 deg = 0.992), so misalignment itself cannot hide a reduction; the concern is the change of apparatus, not the angle.

**Claims affected.** A-06, D-07, D-14, E-03, E-04, E-05, E-06.

**What would close it.** Delta K at 6 T in setup 2, or at a field between 7 and 8 T in both.

## Topic 4: Samples and replication

**What the paper does.** One crystal, grown by a modified Bi-flux recipe (SM p. S2), described as of improved quality; comparisons with "early-stage" samples from earlier studies.

**What standard practice requires.** Characterization of the measured crystal and, for a headline claim, a second crystal (T-CRYSTAL-GROWTH 6, 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 1-3; C-STATISTICS 1).

**Assessment.** Gap. The phase diagram (Fig. 1C) agrees with the better crystals of ref. 10 (C-005), which is real evidence of quality. But no RRR or composition is given, the sample-dependent conclusions (A-02, B-06, B-07) compare one crystal with another measured years apart, and the SC1 reduction is ~2.5 times smaller than in ref. 17 (C-002) without comment.

**Claims affected.** A-02, B-06, B-07, D-14, E-06.

**What would close it.** RRR/specific heat of the NMR crystal; Delta K at 1.2 and 8 T on a second crystal.

## Topic 5: Derived quantities and internal consistency

**What the paper does.** H_int from splittings; H_P from Delta K; K_dia from Eq. S1.

**What standard practice requires.** Derived numbers reproducible from the stated inputs, one value per quantity (C-CONSISTENCY 1, 2).

**Assessment.** Sound for the calculations: H_int = 27 mT (stated ~25), H_P = 3.80 and 4.06 T (stated 3.9 and 4.0), K_dia = 0.0043% (stated ~0.003%). Inconsistencies in inputs: H_c2 is ~13 T (p. 8, p. 9), 14 T (SM p. S5) and ~12.2-12.8 T in Fig. 3C; "H_int ~ 13 mT" (p. 9) is not tied to a field; the SM lists "As(1)" twice for the nu_Q crossover fields; Fig. S2 does not name the fitted site. None changes a conclusion.

**Claims affected.** B-02, D-05, D-10, D-12 (all keep their verdicts).

**What would close it.** One H_c2 value (and its dependence on theta); correct the labels.

## Topic 6: Relaxation measurements

**What the paper does.** 1/T2 from single-exponential echo decay; 1/T1 not measured because of RF heating (SM p. S2).

**What standard practice requires.** Decay curves shown and the form justified; the T1 contribution to T2 considered when T2 is read as a fluctuation probe (T-NMR-MUSR 3, by analogy).

**Assessment.** Gap for interpretation, sound as a measurement. No decay curves are shown; the T1 (Redfield) and spectral-diffusion contributions are not separated, so the fluctuation and criticality readings (C-02 to C-05) are suggestive. Only three fields.

**Claims affected.** C-02, C-03, C-04, C-05.

**What would close it.** Decay curves, a T1 estimate at a few points, and more fields.

## Topic 7: Uncertainties and data availability

**What the paper does.** Error bars on K, Delta K and H_int without a stated origin; data to be deposited at KURENAI on publication.

**What standard practice requires.** Stated uncertainty sources and data access for the headline results (C-UNCERTAINTY 1, 2; C-AVAILABILITY 1, 2).

**Assessment.** Gap. The Delta K error bars vary by a factor of ten between 8 T (+-0.003%) and the other fields (+-0.012-0.031%) without explanation; the data are not yet available.

**Claims affected.** D-04, D-07, D-09, D-14.

**What would close it.** A sentence on how error bars were obtained; deposit the spectra and K(T) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 1 |
| P-3 | Uncertainties stated | departs | Topic 7 |
| P-4 | Uncertainty propagated | departs | Topic 1; D-10 |
| P-5 | Field and temperature calibration | complies | SM p. S2 (Cu NMR); Topic 2 |
| P-6 | Like-for-like control across change | departs | Topic 3; D-14 |
| P-7 | Alternatives to zero Delta K tested | not enough detail to tell | D-04, D-09, D-14 |
| P-8 | Processing steps described | complies | p. 6, Eq. 1; Topic 1 |
| P-9 | Raw spectra for headline values | complies | Figs. 2A-C, S4 (not 6 or 10 T in K(T)) |
| P-10 | Delta K robust to slope choice | departs | D-04; Topic 1 |
| P-11 | Tier-3 evidence strength | departs | E-03, E-06 |
| P-12 | Independent technique | departs | E-06 (NMR only; other probes cited) |
| P-13 | Abstract matches body | departs | E-05, E-03 |
| P-14 | One value per quantity | departs | Topic 5 |
| P-15 | Derived numbers reproduce | complies | Topic 5; B-02, D-05, D-10 |
| P-16 | Figures show text claims | departs | D-07, B-05, C-04 |
| P-17 | Separate panels distinct | complies | Figs. 2, S3, S4 inspected; no duplicated traces |
| P-18 | Number of samples | departs | Topic 4 |
| P-19 | Effect sizes with uncertainties | complies | Fig. 3B |
| P-20 | Choice of fields disclosed | not enough detail to tell | D-07 |
| P-21 | Scatter vs error bars | complies | Figs. 2D-F, 3B (scatter consistent with bars) |
| P-22 | Shift reference and A_hf | complies | p. 9; C-004 |
| P-23 | SC-state Knight shift corrections and heating | complies | D-03, D-05, A-07 (partly) |
| P-24 | Line assignment, static field | complies | SM p. S2 (ref. 16); B-02, E-01 |
| P-25 | T2 fit and decay curves | departs | Topic 6 |
| P-26 | SC state established at each field | complies | Figs. 2D-F bottom, 3C, S3 |
| P-27 | Phase I/AFM transition identification | complies | A-01, A-04, B-05 (critical field not bracketed) |
| P-28 | QCP claim supported | departs | C-05 |
| P-29 | AFM long-range, intrinsic | complies | B-03 |
| P-30 | Absence of AFM bounded | complies | B-04 |
| P-31 | Electron temperature at each field | departs | A-07; Topic 2 |
| P-32 | Fit model and residuals | departs | D-01 |
| P-33 | Fixed parameters stated | departs | A-06, D-01 (nu_Q values not given) |
| P-34 | Field direction per data set | complies | A-06; Topic 3 |
| P-35 | Cause of sample dependence | departs | B-07; Topic 4 |
| P-36 | Sample characterized; which sample | departs | A-02; Topic 4 |

## Effect on verdicts

No verdict changed.
