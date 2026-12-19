# Phase 5: Methods deep-dive

## Topic 1: Angular transport measurement

**What the paper does.** Four-probe resistance in a PPMS-14 with a single-axis rotator at 14 T (Sec. II, p. 3); φ is the angle between B and the a or b axis, current along the a or b axis (Fig. 2(a)). Polar scans for sample 4 (Fig. S4(a)) and a Corbino disk (Fig. S5) are added.

**What standard practice requires.** The contact layout, excitation current and frequency, a check that results do not depend on excitation (heating near the transition), the angular step and the rotator calibration (P-24, P-27, P-23). For in-plane anisotropy, whether the current direction or the crystal axis sets the anisotropy (P-26, AH-3); [15] adds a deliberately canted mounting as a control [C-003].

**Assessment.** Gap. The excitation level, contact geometry, sample dimensions, angular step and rotator calibration are not given. It is not stated which axis carried the current for each sample or how the a/b axis was identified on the mounted film. How the polar scan of Fig. S4(a) was made on a single-axis rotator (a separate mounting, presumably) is not stated. The measurements themselves are standard and the signals are well above noise except in Fig. S5 above 19 K.

**Claims affected.** D-03, D-04, E-11.

**What would close it.** A methods paragraph with the excitation, contact layout, angular step, rotator calibration, which axis carried the current, and how polar and azimuthal configurations were set up.

## Topic 2: Samples and their characterization

**What the paper does.** A complete MBE recipe (p. 3); thickness per sample only in the Fig. S2 legend; STM on a film on Nb-doped STO (Fig. 1(a)); zero-field Rs(T) of all four samples (Fig. S2).

**What standard practice requires.** Thickness determined on the measured films (P-29); characterization on the samples that carry the claim (P-45); consistent values across figures (P-3).

**Assessment.** Sound for the growth recipe; gaps in detail. Thickness calibration is not described. The STM image is of a film on a different substrate. Tc^zero of sample 1 is labelled 21.1 K but the plotted curves reach zero near 24–26 K (A-03); the Fig. 1(b) inset shows 1 UC FeSe while sample 1 is 3 UC. None of these touches the misalignment conclusions, because the superconducting layer is the interfacial unit cell in every sample [C-007].

**Claims affected.** A-01, A-03.

**What would close it.** The thickness calibration, and corrected Tc^zero or a log-scale plot with the resolution.

## Topic 3: Controls for the misalignment attribution

**What the paper does.** Remounts sample 3 with a ~33° in-plane rotation and shows the lineshape change (Fig. 2(d),(e)) with an unchanged zero-field Rs(T) (Fig. S3). Fig. S4(c) shows a second remounted sample (sample 4) without discussion.

**What standard practice requires.** A change in geometry whose outcome differs between misalignment and intrinsic anisotropy (AH-2), as in [13] (45° remount) [C-001] and [15] (deliberate 7–9° canting) [C-003]; ideally an independent measurement of the misalignment (AH-1), as two-axis mapping provides in [14] [C-002].

**Assessment.** Sound for the qualitative attribution: the control that the claim needs was done, and it is strengthened by the sample 4 remount and by the onefold symmetry of the single-dip curves (B-05). Gap for the quantitative claims: there is no independent determination of θfield or θsample (polar scans at two azimuths in the same mounting, a Hall voltage from the out-of-plane component, or a deliberate known tilt), so the fitted angles are not checked.

**Claims affected.** B-05, D-07, E-08, E-11.

**What would close it.** In one mounting, polar scans at two or more azimuths to locate the in-plane orientation directly, compared with the fitted θsample and φ0; or a deliberate known tilt recovered by the fit.

## Topic 4: Model and fitting

**What the paper does.** Derives Eq. (1) in full (SM Eqs. (1)–(7)); illustrates with a quadratic R(θ) (Fig. 3); fits sample 4 with Eq. (1), Eq. (2) (N = 2) and "the measured R(θ) curves (Fig. S4)" (p. 9); quotes θfield = 0.34°, θsample = 0.52°.

**What standard practice requires.** The model form, free and fixed parameters, objective function, residuals, parameter uncertainties and correlations (P-35 to P-40; T-MODEL-FITTING sources, not cited here because no verdict rests on them).

**Assessment.** Sound for the derivation, which was rechecked analytically and numerically (C-01). Gap for the fit: no parameter other than the two angles is reported, there are no uncertainties, residuals or statement of which parameters were shared across temperatures, and the use of R(θ) is undefined (Topic 5). The model has enough parameters to fit smooth curves with one- and twofold harmonics, so the visual agreement is weak evidence on its own (D-04).

**Claims affected.** D-04, D-07, D-08, E-08, E-11.

**What would close it.** A table of fitted parameters per temperature with uncertainties and correlations, residual plots, and the fitting code or a precise recipe.

## Topic 5: Consistency between data sets

**What the paper does.** Shows, for sample 4, polar scans (Fig. S4(a)), azimuthal scans before (Fig. S4(b)) and after (Fig. S4(c)) remounting, and replots S4(b) with fits in Fig. 4(a).

**What standard practice requires.** The same quantity with the same value wherever it appears, or an explanation (P-3); stated thermal history and mounting for each data set (P-41, P-47).

**Assessment.** Gap. At the same nominal temperature and field, the R(θ = 0) minima of Fig. S4(a) are well above the R(φ) values of Fig. S4(b) (for example about 98 Ω against 55–70 Ω at 20 K; about 183.5 Ω against 161.4–161.8 Ω at 25 K), although R(φ) in this mounting passes through θ = 0 and cannot fall below R(θ = 0) of the same state. Fig. S4(c) after remounting is in turn higher than S4(b) (about 265.5 Ω against 199 Ω at 30 K; 1–2.7 Ω against 0–0.25 Ω at 10 K). These offsets suggest different cooldowns with different effective temperatures, a change in the sample between mountings, or different contacts; none is stated. It matters because the R(θ) of Fig. S4(a) is the input to the Fig. 4 fit, and because the comparison of the two mountings of sample 4 (B-05) assumes the same sample state. For sample 3, Fig. S3 shows no such change.

**Claims affected.** D-04, D-07; B-05 only as supporting evidence (sample 3 is unaffected).

**What would close it.** The mounting, cooldown and temperature calibration of each panel of Fig. S4, and the rescaling applied to R(θ) before the fit.

## Topic 6: Separating extrinsic sources of a twofold term

**What the paper does.** Adds an "intrinsic" N-fold term to fit asymmetric dips (Eq. (2)); notes that its mechanism is not understood (p. 9); shows Corbino data on a different sample (Fig. S5).

**What standard practice requires.** Showing that an anisotropy is not set by the measurement geometry, substrate, other layers or strain (P-34, P-30, AH-3).

**Assessment.** Gap. With the current along a crystal axis and φ referenced to a crystal axis, a dependence on the field-to-current angle cannot be told from a crystal-axis anisotropy. The 10 UC FeTe capping is a conducting parallel layer and parent FeTe is antiferromagnetic [C-006, abstract only], so it may carry its own anisotropic magnetoresistance; the twofold term persists above Tc^onset, where the superconducting misalignment effect is weak. The Corbino sample shows no resolved twofold term at 19–25 K, which is suggestive but on a different film. The paper does not claim rotational symmetry breaking, so this limits only the "intrinsic" label and the framework claim.

**Claims affected.** D-03, E-11.

**What would close it.** Current along two orthogonal directions (or a Corbino disk) on the same film; a FeTe-only control film on STO.

## Topic 7: Replication, sample size and uncertainty

**What the paper does.** Shows four samples ("representative"), one deliberate remount (sample 3) and one undiscussed remount (sample 4); no uncertainties on any quantity.

**What standard practice requires.** The number of samples measured and how the shown ones were chosen (P-17, P-19, P-43); uncertainties on reported values (P-21).

**Assessment.** Gap. How many films were measured, and how many showed each lineshape, is not stated. The headline control is a single remount of one sample at one temperature. No value carries an uncertainty, including the 33° rotation and the fitted angles. The qualitative conclusion is robust to this (large lineshape change; second sample); the quantitative claims are not.

**Claims affected.** B-03 (note only), D-07, D-08, E-08, E-11.

**What would close it.** The number of films and mountings measured with their lineshapes; uncertainties on the fitted quantities.

## Topic 8: Availability of data and analysis

**What the paper does.** "The data … are not publicly available. The data are available from the authors upon reasonable request." No code.

**What standard practice requires.** Data in a repository or a stated reason, and code or a recipe sufficient to reproduce the fit (P-1, P-2).

**Assessment.** Gap. With no data, no code and no fit recipe, the quantitative results cannot be reproduced from the paper.

**Claims affected.** D-04, D-07, E-11.

**What would close it.** Deposit of the R(φ) and R(θ) data and the fitting script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topics 4, 8; D-04 |
| P-3 | Same value throughout | departs | A-03; Topic 5 |
| P-4 | Recomputable numbers | complies | C-01, D-07 |
| P-5 | Figures match text | complies | B-01, B-02, D-01, D-06 (A-03 label excepted) |
| P-6 | Separate measurements differ | complies | D-04 (Fig. 4(a) replots S4(b), consistent) |
| P-7 | Control comparison | complies | B-03, B-04 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 7 |
| P-9 | Alternatives tested | departs | D-03; B-05 complies |
| P-10 | Evidence proportional to claims | complies | B-05 (tier 2) |
| P-11 | Independent lines of evidence | departs | Topic 3 |
| P-12 | Conclusions match results | departs | E-08, E-11 |
| P-13 | Values beyond limits | not applicable | none found |
| P-14 | Processing steps described | departs | Topic 5 (R(θ) rescaling) |
| P-15 | Unprocessed data shown | complies | Figs. 2, S4 raw curves |
| P-16 | Robustness to processing choices | departs | C-05; Topic 4 |
| P-17 | Number of samples and unit | departs | Topic 7 |
| P-18 | Effect sizes with uncertainties | departs | D-07, D-08 |
| P-19 | Analysis choices disclosed | departs | Topic 7 |
| P-20 | Scatter consistent | complies | Fig. 4(a), Fig. S5 noise visible |
| P-21 | Uncertainty stated | departs | Topic 7 |
| P-22 | Uncertainty carried through | departs | Topic 4 |
| P-23 | Calibration described | departs | Topic 1 |
| P-24 | Terminal configuration and contacts | not enough detail to tell | Topic 1 (schematic only) |
| P-25 | R to Rs conversion | not enough detail to tell | Topic 1 |
| P-26 | Current distribution, contact pairs | departs | D-03; Topic 6 |
| P-27 | Excitation level | not enough detail to tell | Topic 1 |
| P-28 | Growth conditions | complies | A-01 |
| P-29 | Thickness determination | not enough detail to tell | A-01; Topic 2 |
| P-30 | Signal from film, not capping | departs | D-03; Topic 6 |
| P-31 | Zero resistance with resolution | departs | A-03 |
| P-32 | Tc definition | complies | A-03 (onset defined) |
| P-33 | Field response, critical-field criterion | complies | A-05 (Fig. S4(a)) |
| P-34 | Anisotropy spontaneous, not geometry | departs | D-03; Topic 6 |
| P-35 | Model form and parameters | departs | D-04; Topic 4 |
| P-36 | Parameter correlations | departs | D-07 |
| P-37 | Objective function | departs | Topic 4 |
| P-38 | Residuals and fit quality | departs | D-04 |
| P-39 | Fixed and shared parameters | departs | D-04 |
| P-40 | Fitted uncertainties | departs | D-07 |
| P-41 | Thermal and field history | departs | Topic 5 |
| P-42 | Atmosphere and exposure | not enough detail to tell | B-03 |
| P-43 | Yield, typical vs best | departs | Topic 7 |
| P-44 | Independent preparations | complies | Fig. S2 (four films) |
| P-45 | Variation related to sample properties | complies | B-02 (thickness noted; remount isolates mounting) |
| P-46 | Preparation and handling details | departs | Topic 1 (mounting method not stated) |
| P-47 | Ageing and history between measurements | departs | Topic 5 (sample 4) ; complies for sample 3 (Fig. S3) |
| AH-1 | Independent misalignment measurement | departs | Topic 3 |
| AH-2 | Deliberate change of geometry | complies | B-03, B-05 |
| AH-3 | Field-to-current vs field-to-axis separated | departs | D-03; Topic 6 |
| AH-4 | Model fitted to the remount control | departs | E-08 |

## Effect on verdicts

No verdict changed.
