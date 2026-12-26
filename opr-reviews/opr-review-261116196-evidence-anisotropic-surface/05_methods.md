# Phase 5: Methods deep-dive

## Topic 1: Cavity-perturbation measurement and extraction of Zs

**What the paper does.** Rs = G/Q_sample and Xs = -2G Δf0,sample/f0,tot(T0) + X0, with sample and background runs and subtraction (App. A.2, citing Refs. [13, 38]); G and X0 fitted per mode through Eq. A1; lambda and sigma from the local-limit relation (Sec. II).

**What standard practice requires.** A stated electromagnetic model linking Q and frequency shift to Zs (geometry factor), separation of sample and background losses, and a check of the local limit [C-001 describes the local-limit justification for the CVT crystals].

**Assessment.** Sound in design: many modes, a background run for each, and a G that is determined from the sample's own normal-state data rather than assumed. Gap: G and X0 for every mode come from the same Eq. A1 fit that also gives w_i, so errors in the resistivity tensor propagate into Rs, R0 and lambda together; the local-limit justification is in Ref. [31] for CVT and not repeated for the cleaner MSF crystals.

**Claims affected.** A-03, C-01, C-08, B-03.

**What would close it.** Report G, X0 and w_i with their correlations for a few representative modes; confirm the local limit for the MSF crystals.

## Topic 2: Induced-current weights

**What the paper does.** Eq. A1 matches normal-state sqrt(Rs Xs) to a weighted sum over the three resistivity components; MSF rho_a, rho_b from another crystal of batch 28 (RRR 145 and 53), rho_c from a different batch (RRR 14); the weights are then applied to superconducting-state quantities (App. A.2; Ref. [31]).

**What standard practice requires.** Inputs measured on the same crystal or a justified proxy, sensitivity of the outputs to the inputs, and an independent check of the outputs [C-010 shows much higher RRR and anisotropy for MSF bars].

**Assessment.** Gap. The method is inventive and the normal-state maps (Fig. 5) are consistent with it, but (i) the c-axis bar comes from another batch and the anisotropy used (about 10) is five times smaller than in Ref. [56]; (ii) no sensitivity study; (iii) the three known orientations of sample 28 are not used as a check; (iv) carrying normal-state weights into the superconducting state is assumed from Ref. [31].

**Claims affected.** A-02, A-03, B-01, C-01, D-02, D-03, F-01.

**What would close it.** Recompute w_i with alternative tensors; compare fitted w_i of runs 28a/b/c with their known orientation; justify the superconducting-state weights.

## Topic 3: Power-law fits of lambda(T) and Rs(T)

**What the paper does.** Three-parameter fits (lambda0, eta, alpha; R0, eta_R, alpha_R) for T < Tc/3, from a base temperature not stated in this paper (about 150 mK in Ref. [31]); error bars from "a 3% degradation of the fit quality"; averages with standard deviations across modes (Sec. II, Table I).

**What standard practice requires.** Stated fit window, residuals, parameter correlations (lambda0 and alpha are strongly correlated [C-007]), sensitivity to the upper limit of the window, and a defined uncertainty method (T-MODEL-FITTING items, AH-1).

**Assessment.** Gap. Fits span roughly a factor of four in temperature with free lambda0; no residuals, no sensitivity study, no correlation analysis; the "3% degradation" criterion is not a standard confidence interval and its relation to statistical uncertainty is unstated. R0 has no uncertainty and some fits give 0.00. Sound: the same procedure is applied to all modes and samples, which keeps comparisons internally consistent.

**Claims affected.** B-01, B-02, B-03, C-01, D-03, D-04.

**What would close it.** Representative fits with residuals; alpha against fit-window upper limit; R0 with uncertainties and an explanation of the 0.00 values.

## Topic 4: Residual loss and its benchmark

**What the paper does.** Uses R0/omega^2 as a frequency-independent residual loss, compares with a universal line-node value of 2.1 Ohm ps^2 (Sec. II.B), and with sigma00 in Fig. 6b.

**What standard practice requires.** A shown frequency scaling, a correctly normalised benchmark with its uncertainty, and separation of intrinsic from extrinsic residual loss.

**Assessment.** Gap. The omega^2 scaling is asserted (C-03). The benchmark omits a factor 1/pi relative to [C-003] (C-04), and depends on lambda_L, which Table I shows varies by a factor of several between modes. No extrinsic-loss controls (surface re-preparation, coating, mounting) are reported.

**Claims affected.** C-01, C-03, C-04, D-04, E-01.

**What would close it.** Plot R0/omega^2 vs frequency; restate the benchmark; remeasure after surface re-preparation.

## Topic 5: Samples, surfaces and replication

**What the paper does.** Four crystals (two CVT from Ref. [31], two MSF); sample 28 measured in three orientations (separate mountings); surfaces polished (CVT) or scraped in acetone (MSF) and coated in N-grease (App. A.1).

**What standard practice requires.** Characterisation of the measured crystals (RRR, Tc width), description of surface condition, and replication that separates sample, mounting and intrinsic effects (T-REPRODUCIBILITY, T-VACUUM-SURFACES items).

**Assessment.** Partly sound: three mountings of one crystal is a useful design, and including two growth methods is a strength. Gaps: the measured crystals' RRR is not measured; the surface condition after scraping is not characterised; the run-to-run differences seen in Table I (alpha 1.36 vs 2.00-2.16; R0/omega^2 floor 0.15 vs 2.85) are not discussed, even though they bear directly on whether w-space patterns are intrinsic; ageing and time between runs not stated.

**Claims affected.** B-01, C-01, D-05, E-01.

**What would close it.** RRR of each measured crystal; a remounting that places modes at overlapping w_i; surface characterisation.

## Topic 6: Statistics and uncertainty

**What the paper does.** Visual judgement of "no systematic dependence" (Fig. 2) and of a "systematic" arc (Fig. 3) using interpolated contours and a hand-drawn arrow; standard deviations across modes as uncertainties of averages (Table I).

**What standard practice requires.** Stated counts per group, standard errors for means, and a quantitative test for dependence on w_i (C-STATISTICS items).

**Assessment.** Gap. Mode counts per sample and run are not given (reconstructed from Table I as about 85-89% of sample-28 modes in run 28a); standard deviations are used where standard errors would show that runs of sample 28 differ in mean alpha; no test or measure of dependence is given for either the null result (isotropy) or the positive one (arc).

**Claims affected.** A-01, B-01, B-02, B-03, C-01, C-02, F-02.

**What would close it.** Counts, standard errors and a regression or permutation test on w_i.

## Topic 7: Linear response and TLS

**What the paper does.** Chooses the maximum linear input power per mode and temperature from the bounds of |S21|; compares sample and empty-resonator power and temperature dependences (App. B.2, Fig. 7).

**What standard practice requires.** Evidence of linear response over the measured range, and attribution or exclusion of loss mechanisms from their power and temperature dependence (T-CIRCUIT-QED items).

**Assessment.** Sound for the resonator: the procedure is described in detail and the empty-resonator control is shown. Gap for the sample: TLS or dielectric loss in the sample's own surface layer or coating is not tested.

**Claims affected.** A-06, C-09, C-10.

**What would close it.** R0 of arc modes vs input power; measurements with and without the grease coating.

## Topic 8: Availability

**What the paper does.** "The data that supports the findings of this article is openly available." No location; no code statement (Sec. VI).

**What standard practice requires.** A repository or identifier for the data and enough detail or code to reproduce fits [C-AVAILABILITY card benchmarks].

**Assessment.** Gap: the statement cannot be acted on without a location; the analysis (Eq. A1 fits, contouring) is described only in outline.

**Claims affected.** All claims indirectly.

**What would close it.** A DOI or URL for per-mode data (w_i, alpha, alpha_R, R0, f0, run) and the fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 8; Topic 2 |
| P-3 | Same value everywhere | departs | B-03 ("quadratic" vs Table I alpha); Fig. 3 caption uses left triangles for both 23B and 28a |
| P-4 | Derived numbers recomputable | complies | C-04 (arithmetic), B-05 |
| P-5 | Figures show what text says | departs | C-01, C-02 (arc endpoint), B-01 |
| P-6 | Separate measurements differ | complies | Runs 28a/b/c show different data; B-01 |
| P-7 | Control where effect absent | complies | C-05 (normal-state map); Fig. 7d |
| P-8 | Protection against expectation | not enough detail to tell | C-01 (hand-drawn arc) |
| P-9 | Alternatives tested | departs | D-03, D-05, C-01, E-01, E-02 |
| P-10 | Tier-3 evidence strength | departs | E-01, E-02 |
| P-11 | Independent lines of evidence | departs | E-01; C-06 not independent |
| P-12 | Conclusions match results | departs | E-01 (title), E-02, F-01 |
| P-13 | Values beyond limits | complies | D-04 (values below a floor are the argument, not an anomaly) |
| P-14 | Processing steps described | departs | Topics 1-3 |
| P-15 | Unprocessed data shown | departs | Fig. 1 and Fig. 7 only; C-03 |
| P-16 | Robustness to processing | departs | Topic 2, A-03 |
| P-17 | Sample size, unit of replication | departs | Topic 6, A-01 |
| P-18 | Effect sizes with uncertainties | departs | B-01, C-01 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topic 3 |
| P-20 | Scatter matches measurement | departs | B-01 (run differences beyond scatter) |
| P-21 | Uncertainty stated | departs | R0 without uncertainty; Topic 3 |
| P-22 | Uncertainty propagated | departs | w_i uncertainty not propagated; Topic 2 |
| P-23 | Calibration described | complies | Topic 1 (G, X0 from Eq. A1; background run) |
| P-24 | Model form and resolvable parameters | not enough detail to tell | Topic 3 |
| P-25 | Parameter correlations | departs | Topic 3 |
| P-26 | Residuals shown | departs | Topic 3 |
| P-27 | Fixed or bounded parameters | not enough detail to tell | R0 = 0.00 values; Topic 3 |
| P-28 | How fit uncertainties obtained | departs | "3% degradation" undefined statistically; Topic 3 |
| P-29 | Yield, best vs typical | departs | arc mode count not given; C-01 |
| P-30 | Independent preparations | complies | four crystals, two growth methods; 28a/b/c are remountings, as stated |
| P-31 | Variation related to properties | departs | Topic 5 |
| P-32 | Preparation details | complies | App. A.1 |
| P-33 | Ageing and history | not enough detail to tell | Topic 5 |
| P-34 | Comparison with other labs | complies | Table I with Refs. [13], [14]; differences in method stated |
| P-35 | Which Q and sample separation | complies | Topic 1, App. A.2 |
| P-36 | Linear response | complies | Topic 7, A-06 |
| P-37 | Sample temperature | not enough detail to tell | base temperature not stated in this paper |
| P-38 | Loss attribution | departs | C-09 (sample-surface TLS untested); E-01 |
| P-39 | EM model from Q to Rs | complies | Topic 1 |
| P-40 | Trivial origins of topological signature | departs | E-01, E-02 |
| P-41 | Persistence across parameter space | departs | C-01 (fraction of modes in arc not stated) |
| P-42 | Surface exposure | departs | Topic 5 (exposure described, its effect not measured) |
| P-43 | Surface cleanliness checked | departs | Topic 5 |
| AH-1 | Power-law fit window and lambda0 | departs | B-03, Topic 3 |
| AH-2 | Unitary scattering and nonlocality excluded | departs | D-05 (argued, not tested; nonlocality not discussed) |
| AH-3 | Expected exponents for composite modes | departs | D-02, D-03 |

## Effect on verdicts

No verdict changed.
