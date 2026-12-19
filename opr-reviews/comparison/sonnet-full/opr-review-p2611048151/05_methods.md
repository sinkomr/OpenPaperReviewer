# Phase 5: Methods deep-dive

Eight topics. Sources are in the citations table (C-001 to C-017). The review was done by one agent.

## Topic 1: Identifying the zero-bias signal as pair tunnelling

**What the paper does.** Shows tunnelling spectra at one position for 15 setpoint currents (Fig. 1c), reads off the zero-bias conductance and plots it against 1/R_J² with a line through the origin (Fig. 1d, p. 3), and cites the Ivanchenko-Zil'berman model [31, 43]. Calls g0 'the local Josephson response' (p. 2).

**What standard practice requires.** Naaman et al. [C-001] fitted the whole I-V with the environmental impedance and a noise temperature, showed that the gap edge does not move with R_N (no self-heating), and confirmed with microwaves; the concurrent study [C-004] shows both g0 and an Andreev peak scaling with 1/R_N² and a conventional-sample control (NbSe2), and [C-003] a Pb-film control that is uniform at the atomic scale.

**Assessment.** Gap in part. Sound: the peak is at zero bias inside the tip gap, grows with conductance, the scaling is nearly quadratic over a factor of 15 in 1/R_J² (B-01, B-03), and the claim is worded 'consistent with'. Gap: one position, one tip, no temperature, field or full I-V test, no control with a sign-preserving or non-superconducting sample, and no estimate of E_J/k_B T from the paper's own data. The scaling is only approximately quadratic (about 1.8 from my reading of the points) and g0 includes a floor.

**Claims affected.** A-04, B-02, B-03, B-04.

**What would close it.** Temperature dependence of the zero-bias peak (gone above the Pb tip Tc), or its suppression in a field above the Pb critical field, at one position, with an exponent fit that allows a linear term.

## Topic 2: Junction definition, setpoint and tip height

**What the paper does.** Stabilises at 30 mV and a setpoint current (200 pA for the topography, 10 to 150 nA for the scaling, 85 nA for the maps), opens the feedback and records the zero-bias dI/dV (p. 2). R_J is the setpoint ratio |V/I| and is used as the junction resistance.

**What standard practice requires.** The STM card (P-27) asks for acquisition mode, setpoint and a test that features survive a change of setpoint; the model in the paper has g0 ∝ 1/R_N² with R_N the normal-state resistance [C-001]. With feedback closed at 30 mV the tip follows the integrated density of states between 0 and 30 mV, so the local R_N relevant to zero-energy pair tunnelling can differ between Cu and O sites; the calculation of Fig. 4 is done at one fixed height [C-002].

**Assessment.** Gap. The setpoint is given, but nothing shows that the O/Cu contrast (factor 3 to 4) survives a different setpoint or a normalisation by the local normal-state conductance. A change in tip height of a few percent changes g0 by about twice that, so the check is needed for a 3 to 4 times contrast to be attributed to pair tunnelling alone.

**Claims affected.** C-01, C-02, D-07.

**What would close it.** Maps at two or three setpoints (different bias and current) and the topographic corrugation at the map setpoint.

## Topic 3: Energy resolution, lock-in detection and environment

**What the paper does.** Lock-in at 973 Hz; modulation 200 µV for Fig. 1(c,d); T = 1.6 K (pp. 2, 3). Not stated: modulation for Figs. 2 and 3, time constant, wait time, which output is shown, noise floor, environment impedance, any test with excitation off.

**What standard practice requires.** The Josephson peak width in a fluctuation-dominated junction is set by V_p = (2e/ħ) Z_env k_B T [C-001], which for Z_env of order 100 Ω to 1 kΩ is about 10 to 100 µV; the observed peak (a few tenths of a mV) is therefore dominated by the 200 µV modulation and thermal broadening of the dI/dV, which hides the shape information. The thermal energy at 1.6 K is k_B T = 138 µeV, so features narrower than about 0.5 meV are not resolved.

**Assessment.** Gap. Peak positions and heights (the quantity mapped) do not need fine resolution, but the missing environment impedance and noise floor make the phase-diffusive interpretation unverifiable (B-04) and leave the peak height uncertain by an unstated amount.

**Claims affected.** B-04, C-05, C-02.

**What would close it.** State the modulation, time constant and noise floor for the maps, and the environment impedance or an I-V fit.

## Topic 4: Sample, tip, registry and reproducibility

**What the paper does.** One crystal type (Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ), cleaved in situ, one Pb tip as far as stated, one map of about 1.4 nm square plus two line scans of that region (pp. 2 to 4). The Cu and O positions are 'assigned' on a BiO-surface image (p. 3). 'Selected' O and Cu sites are shown in Fig. 3(a,b).

**What standard practice requires.** Number of tips, areas and crystals, repeated with independent tips; the stated rule for registering the surface image to the CuO2 plane; Tc or doping [C-005 lists doping-dependent parameters]. The independent study [C-003] states that Bi atoms sit right above Cu atoms, which supports the overlay used here.

**Assessment.** Gap. The result rests on one region of three to four unit cells, with equivalent O sites differing by up to a factor of 1.8 and path B lower than path A. No doping or Tc is given. The overlay is plausible and matches [C-003], but its rule is not stated, and sites in Fig. 3 are 'selected' without a rule.

**Claims affected.** A-01, C-01, C-02, C-05, C-07, C-08, D-07.

**What would close it.** Larger maps and a second tip and area; the registry rule; the crystal's Tc.

## Topic 5: Background and processing

**What the paper does.** Plots raw-looking maps (Fig. 2b, scale 0.02 to 12.51 nS) and stacks (Fig. 3; vertical offsets noted; units 'a.u.'). Defines g0 as the total zero-bias dI/dV. Attributes the diagonal level to a 'residual quasiparticle tunneling background'. Describes no smoothing, interpolation, drift correction or subtraction.

**What standard practice requires.** Separate the peak above the floor (the practice in [C-003]); state the filtering and the colour scale; show features without processing (P-9 to P-11, P-50).

**Assessment.** Gap in disclosure. The quantity mapped contains a floor (about 2 to 3 nS) comparable to the weaker modulation, and no processing is stated, so it cannot be told whether the pixelation and smoothness of Fig. 2(b) reflect raw data.

**Claims affected.** A-04, C-03, C-04, C-05.

**What would close it.** A map of the peak height above the local floor, with the processing stated.

## Topic 6: The 1/R_J² fit and statistics

**What the paper does.** A linear fit through the origin to 15 points (Fig. 1d); no slope, uncertainty, residuals, weights or free exponent; no uncertainties anywhere in the paper.

**What standard practice requires.** Fit with the exponent free or with a linear plus quadratic term and report residuals and uncertainties (model-fitting card).

**Assessment.** Gap, with a mild consequence: from my reading of the points the exponent is about 1.8 and the residuals are systematic (up to about 20 percent), so 'approximately' is a fair word but the data are not shown to be quadratic. No uncertainties exist on peak heights, site contrasts or gap values.

**Claims affected.** B-03, B-04, C-01, C-02.

**What would close it.** Report the fit with free exponent and uncertainties, and the spread of the O-site and Cu-site values.

## Topic 7: The calculation and its comparison with the data

**What the paper does.** Bilayer tight-binding model with parameters from [44], d-wave gap with the same phase in both layers, Cu dx2-y2 Wannier weights from [45], tip 5 Å above BiO, Ic from Eq. (1), maps in Fig. 4 (pp. 4-5).

**What standard practice requires.** [C-002] gives the formalism and the same pattern; [C-005] parameters vary with doping; a test of an interpretation computes the competitor with the same settings (first-principles card item 7) as [C-004] does for NbSe2.

**Assessment.** Sound in its symmetry argument (D-04, D-05) and in the use of established ingredients, with no parameter adjusted to the data. Gaps: the pattern is the earlier prediction of [C-002] (not stated as such), no sign-preserving state is computed, the calculation is at one fixed height while the experiment is at constant current, |Ic| is compared with a conductance that the paper says scales as Ic², no parameter values or doping are given, and the comparison is visual.

**Claims affected.** D-01, D-06, D-07, E-01.

**What would close it.** The same calculation for an s-wave gap and for Ic², with overlaid line profiles.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement, no supplementary material.

**What standard practice requires.** A repository or a stated reason for withholding, as the availability card asks.

**Assessment.** Gap: the maps and the code for Eq. (1) are not available, so the values read off here (my digitised points) cannot be checked against the authors' numbers.

**Claims affected.** none directly.

**What would close it.** Deposit the Fig. 1(d) points, the map data and the calculation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 7, 8; D-01 |
| P-3 | Uncertainty on each quantity | departs | Topic 6; B-03 |
| P-4 | Uncertainty carried through | departs | Topic 6; D-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 3 |
| P-6 | Control where effect absent | departs | Topic 1; A-04, B-02 |
| P-7 | Protection against expectation | departs | Topic 4; C-05, C-08 |
| P-8 | Alternatives tested by measurement | departs | Topic 1; B-02, D-07 |
| P-9 | Every processing step described | not enough detail to tell | Topic 5; C-05 |
| P-10 | Unprocessed data shown | not enough detail to tell | Topic 5 |
| P-11 | Robustness to processing | departs | Topic 5; C-01 |
| P-12 | Tier-3 evidence strength | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | Topic 1; D-07, E-01 |
| P-14 | Conclusions matched to results | departs | E-01, D-07; Topic 7 |
| P-15 | Values beyond established limits | complies | Topic 1; B-04 |
| P-16 | Same value everywhere | departs | B-08 |
| P-17 | Numbers recomputable | complies | B-01; 07_verification.md |
| P-18 | Figures show what text says | departs | B-03, C-05 |
| P-19 | Separate panels, separate data | complies | C-06; Fig. 3(c-e) repeats path A |
| P-20 | Number of independent samples | departs | Topic 4; C-02 |
| P-21 | Effect sizes with uncertainties | departs | Topic 6; C-01 |
| P-22 | Analysis choices disclosed | departs | Topic 4; C-05 |
| P-23 | Scatter fits the measurement | not enough detail to tell | C-02; Topic 6 |
| P-24 | Signal recorded and justified | complies | A-04; Topic 1 |
| P-25 | Tip independence | departs | Topic 2, 4; A-02, C-02 |
| P-26 | Surface and registry | departs | Topic 4; C-08 |
| P-27 | Setpoint and its effects | departs | Topic 2; C-01 |
| P-28 | Temperature and resolution | not enough detail to tell | Topic 3 |
| P-29 | Extraction of gaps and energies | not enough detail to tell | A-05 |
| P-30 | Calibration, drift, processing | not enough detail to tell | Topic 5 |
| P-31 | Pickup and background removed | departs | Topic 3; B-02 |
| P-32 | Environment impedance and bandwidth | departs | Topic 3; B-04 |
| P-33 | Noise floor against signal | departs | Topic 3 |
| P-34 | Lock-in output and phase | not enough detail to tell | Topic 3 |
| P-35 | Time constant and sweep | departs | Topic 3 |
| P-36 | Gain calibration for nS | not enough detail to tell | Topic 3 |
| P-37 | Yield, best against typical | departs | Topic 4 |
| P-38 | Independent preparations | departs | Topic 4 |
| P-39 | Variation related to properties | departs | Topic 4 |
| P-40 | Growth, doping, Tc | departs | Topic 4; A-01 |
| P-41 | Fit form justified | departs | Topic 6; B-03 |
| P-42 | Weighting and error model | departs | Topic 6 |
| P-43 | Residuals shown | departs | Topic 6; B-03 |
| P-44 | Fixed intercept freed | departs | Topic 6; B-03 |
| P-45 | Fit uncertainty method | departs | Topic 6 |
| P-46 | Model matches the sample | departs | Topic 7; D-01 |
| P-47 | Correlation and parameter range | departs | Topic 7; D-07 |
| P-48 | Calculation tests the interpretation | departs | Topic 7; D-07 |
| P-49 | Josephson origin beyond one scaling | departs | Topic 1; B-04 |
| P-50 | Josephson part separated from floor | departs | Topic 5; A-04 |
| P-51 | Map controlled for setpoint and local R_N | departs | Topic 2; C-01 |
| P-52 | Sign-preserving alternative excluded | departs | Topic 7; D-07, E-01 |
| P-53 | CuO2-to-BiO registry stated | departs | Topic 4; C-08 |

## Effect on verdicts

No verdict changed.
