# Phase 5: Methods deep-dive

## Topic 1: Quantum circuit and hardware execution

**What the paper does.** 6-qubit circuit, amplitude encoding of a 64-bin L2-normalised pattern, two repetitions of Rx/Ry/Rz plus a CX ring, 18 Pauli expectation values (Sec. 2.1, Figs 1, 3). On hardware, 18 replicas on disjoint physical-qubit paths in one circuit, 28 shots per replica per part, 4 parts, 2016 pooled shots per pattern; calibration-aware transpilation; Qiskit Runtime; ibm_boston and ibm_kingston (Secs 2.4, 2.7). The pooling is described carefully and the paper warns that pooled shots are not shots on one circuit (p. 5).

**What standard practice requires.** For a hardware experiment: the encoding circuit, the transpiled depth and two-qubit gate count, the native gate set, the measurement-basis scheme, any readout-error mitigation, and the backend calibration data at run time. Encoding an arbitrary 64-amplitude state costs ≈ 23/24 × 2⁶ ≈ 61 CNOTs in leading order [C-008], several times the 12 CX of the variational layers; quantum-volume work links the errors of a circuit to its width and depth [C-007].

**Assessment.** Gap. None of the items above is reported (`00_extraction.md` §4, items 1–3). Two consequences. (a) How the 2016 shots are divided among ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ is unstated; if each basis gets a third, the shot-noise floor per expectation value is ≈ 1/√672 ≈ 0.04 rather than ≈ 1/√2016 ≈ 0.02 (calculation; upper bounds for a ±1-valued observable). (b) The circuit's error budget is dominated by the unreported encoding and routing. Sweep (calculation; P(no two-qubit error) ≈ exp(−N₂ε₂), single-qubit and readout errors ignored):

| N₂ (two-qubit gates) | ε₂ = 1 × 10⁻³ | ε₂ = 3 × 10⁻³ | ε₂ = 1 × 10⁻² |
|---|---|---|---|
| 12 (variational layers only, as in the noise model) | 0.99 | 0.96 | 0.89 |
| 30 | 0.97 | 0.91 | 0.74 |
| 60 | 0.94 | 0.84 | 0.55 |
| 100 | 0.90 | 0.74 | 0.37 |
| 150 | 0.86 | 0.64 | 0.22 |
| 300 | 0.74 | 0.41 | 0.05 |

The fraction of error-free executions, and with it how far hardware features depart from simulated ones, is most sensitive to N₂, which only the paper can supply. The model stops being informative once correlated (coherent, crosstalk) errors dominate, which an exp(−N₂ε₂) estimate does not capture.

**Claims affected.** A-03, A-11, F-02, F-09, B-03.

**What would close it.** Report the encoding method, transpiled depth and two-qubit count per replica, the basis-measurement layout, readout mitigation, and backend error rates at run time.

## Topic 2: Noise-aware pre-training and head retraining

**What the paper does.** Pre-training on 200,000 simulated patterns with stochastic Pauli errors (p₁q = 5 × 10⁻⁴, p₂q = 5 × 10⁻³) and 2000-sample finite-shot estimates (Sec. 2.3); then the circuit is frozen, 20,000 simulated patterns are run on hardware, PMN statistics are fitted on the 16,000-pattern training split only, and the classical heads are retrained (Sec. 2.5). Experimental patterns never enter any fit (A-09). This separation is sound and stated precisely.

**What standard practice requires.** A noise model validated against the hardware, for example by comparing simulated and hardware feature distributions, and test metrics before and after retraining; repeat runs to show stability (P-26, unverified judgement).

**Assessment.** Gap. The noise model as described covers the variational gates only (0.078 expected error events per circuit, Topic 1 first row) and says nothing of the encoding circuit or readout. No simulated-versus-hardware comparison or before/after-retraining metrics are reported, although both sets of features were produced. The training details (losses, optimisers, epochs for the heads, seeds) are not given. The reported stability (F-02, F-09) therefore rests on head retraining, which is a per-run calibration. The cited premise ([10], [11]) does not describe this scheme (A-12).

**Claims affected.** F-02, F-09, B-03, C-06, A-12.

**What would close it.** Test metrics for heads trained (a) on simulated features only, (b) after retraining on hardware features, (c) without noise injection; the same on a repeat hardware run and on the second backend.

## Topic 3: Synthetic data and the simulation-to-experiment gap

**What the paper does.** Single-phase libraries with sampled lattice parameters and crystallite sizes around the mean-pattern refinements (Table 1, Sec. 3.1); mixtures by Eq. 1 with a phase-count distribution and trace-phase sampling; Hill–Howard weight-fraction labels (Eq. 2, A-07); split 80:20 at the library level before mixing (A-08); Poisson and Gaussian noise; no background (Sec. 2.2).

**What standard practice requires.** The simulation software and instrument profile, the noise parameters, and a treatment of background that matches the experimental input; and a quantified measure of transfer to experimental data (P-29, unverified judgement).

**Assessment.** Sound in design: the label definition is standard, and splitting before mixing prevents leakage. Gap in description: simulation software, profile function, photon-count range and Gaussian level are not stated, and it is not said how experimental backgrounds were handled when the training patterns have none. The simulation-to-experiment gap is assessed only by comparison with Rietveld maps (Topic 5), without an aggregate metric.

**Claims affected.** B-01, B-02, F-03, D-08, E-05.

**What would close it.** The simulation recipe and parameters; the background treatment of experimental patterns; aggregate errors on the experimental maps.

## Topic 4: Controls, baselines and what the quantum stage contributes

**What the paper does.** No classical baseline, no ablation of the circuit, the entanglement or the pattern maximum. The paper says it does not claim superiority (p. 2).

**What standard practice requires.** For a claim about what a quantum component contributes, the same downstream model on classical features of comparable size, and an entanglement-free variant [C-001] (P-6, P-8, P-24).

**Assessment.** Gap. Two analyses done in this review show what such controls would test. (a) The noiseless circuit features are 18 fixed quadratic forms of the normalised pattern, ≈ 7 × 10⁴ multiply-adds per pattern classically (A-11); the classical heads hold ≈ 37,000–47,000 parameters against the circuit's 36 (F-06). (b) A constant-predictor null on the experimental maps (Groups D, E): in the nearly uniform SOFC anode bulk, a constant does as well as the HQNN (YSZ 0.04 vs 0.06; NiO 0.03 vs 0.05 median relative error); for battery LCO, graphite and Cu weight fractions the HQNN does much better than a constant (0.03–0.17 vs 0.13–0.41); for Al it does no better (0.28 vs 0.28) and for the Al scale factor much worse (0.67 vs 0.23). The disclaimer on p. 2 bounds speed and accuracy claims but not the paper's statements about what the circuit encodes (F-08) or about robustness (D-09, F-02).

**Claims affected.** A-11, B-03, B-05, D-06, D-09, E-06, E-10, F-06, F-08.

**What would close it.** The same heads on classically computed noiseless and simulated-noise features, on random 18-dimensional quadratic projections, and on an entanglement-free circuit; and a trivial-predictor row in every agreement table.

## Topic 5: The Rietveld reference

**What the paper does.** Mean-pattern refinements in TOPAS v7 (Fig. 4; Rwp 13.6 % SOFC, 28.1 % battery); per-pixel "conventional non-linear least-squares Rietveld refinement" maps used as the reference (Secs 3.2–3.3).

**What standard practice requires.** The refinement strategy (refined parameters, background, profile), fit statistics and estimated standard deviations [C-002] (P-28).

**Assessment.** Gap. The per-pixel protocol and fit quality are not reported, nor is any per-pixel uncertainty. Where the paper attributes HQNN error to "challenging diffraction profiles for both classical and quantum feature extractors" (D-08), the error maps cannot separate HQNN error from reference error. A battery mean-pattern Rwp of 28.1 % is high; it may reflect averaging very different voxels rather than per-pixel fit quality, but the paper gives no per-pixel figure that would show which.

**Claims affected.** F-03, D-08, E-05, E-07, A-14.

**What would close it.** The per-pixel refinement recipe, maps of Rwp and of the weight-fraction e.s.d.'s, and error maps normalised by those e.s.d.'s.

## Topic 6: Metrics, statistics and their consistency

**What the paper does.** Per-phase R² and RMSE on 2,000 simulated test patterns (Figs 5, 6); relative-error maps for the experimental data (Figs 7–9); timings (Table 2).

**What standard practice requires.** Defined metrics, consistent with each other and with the plots; uncertainties; aggregate experimental metrics; repeat runs (P-3, P-15, P-17, P-21, P-23).

**Assessment.** Gap. The LSM pair R² = 0.963, RMSE = 9.9 % is impossible for a target in [0, 1] if R² = 1 − MSE/Var (B-01). The four identical Fig. 6 labels contradict the plotted scatter, and the stated RMSE of 0.1 % is excluded by the plotted outliers by a factor of 15–70 (B-02). Fig. 5's first panel is labelled LCO instead of LSM. "Relative error" and the scale-factor normalisation are not defined. No uncertainties, no repeat runs, and no aggregate experimental metric; each experimental result is one slice of one device on one run. Counts and shot numbers vary between sections (A-04, A-05, C-05).

**Claims affected.** B-01, B-02, B-04, A-04, A-05, C-05, F-03, E-04, E-07, E-09.

**What would close it.** Recomputed per-phase metrics with definitions; aggregate per-phase errors for every experimental map; repeat-run spread.

## Topic 7: XRD-CT acquisition, reduction and input processing

**What the paper does.** Beamline, energy, spot, detector, exposure, scan grid and CeO₂ calibration for both datasets; trimmed-mean outlier filtering, pyFAI integration, parallax-Net (SOFC) or filtered back-projection (battery) reconstruction; 2θ windows; interpolation (SOFC) or max-pooling (battery) to 64 bins, with a stated reason for max-pooling (Secs 2.6, 2.7).

**What standard practice requires.** The steps and parameters (P-9), unprocessed data (P-10), and robustness to processing choices (P-11).

**Assessment.** Sound for acquisition and reduction, which are described with their parameters and cite established tools. Gap in robustness: the 2θ window and 64-bin reduction are fixed by the 6-qubit register and their effect is not tested; the paper acknowledges this limitation (p. 9, p. 12). The masking rule that gives 7,879 and 18,343 pixels is not stated.

**Claims affected.** C-05; context for F-03.

**What would close it.** The mask rule; results for one alternative window or binning, or the effect of 64-bin reduction on Rietveld results from the same reduced patterns.

## Topic 8: Availability

**What the paper does.** Code at a GitHub repository; data on Zenodo (two DOIs) (p. 12).

**What standard practice requires.** Data and code with identifiers (P-1, P-2).

**Assessment.** Sound as stated. Neither could be opened in this run (zenodo.org was not reachable from this session; the code repository was outside the session's permitted scope), so availability is not verified. Whether the deposits include the hardware feature vectors, the Rietveld per-pixel results and the simulated datasets is not stated in the paper.

**Claims affected.** None directly.

**What would close it.** A statement of what each deposit contains, including the raw hardware counts and features.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifiers | complies (as stated; not opened) | Topic 8 |
| P-2 | Code or reimplementable detail | not enough detail to tell | Topics 1, 2, 8; F-01 |
| P-3 | Uncertainties on metrics | departs | Topic 6; B-01, D-06, E-04 |
| P-4 | Noise propagated into predictions | departs | Topics 1, 2 |
| P-5 | Detector and hardware calibration described | departs (detector calibration stated; hardware calibration not) | Topic 1; C-01, C-06 |
| P-6 | Control without quantum contribution | departs | Topic 4; F-06, F-08 |
| P-7 | Held-out data, exclusion from fitting, inset choice | complies (split and exclusion); inset choice not stated | A-08, A-09; D-04 |
| P-8 | Alternatives to quantum features tested | departs | Topic 4; B-05, F-08 |
| P-9 | Processing steps repeatable | not enough detail to tell | Topics 3, 5, 7; E-07, E-08 |
| P-10 | Unprocessed data available | not enough detail to tell | Topic 8 |
| P-11 | Robustness to processing choices | departs (acknowledged limitation) | Topic 7 |
| P-12 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence for agreement | departs (one reference analysis) | Topic 5; F-03 |
| P-14 | Conclusions matched to results | departs | C-04, D-07, F-04, F-06, F-07, E-10 |
| P-15 | Values beyond established limits | departs | B-01, B-02 |
| P-16 | Same counts and values everywhere | departs | A-04, A-05, C-05 |
| P-17 | Derived numbers recomputable | complies for architecture and shots; departs for B-01, B-02 | A-01, A-02, A-03, C-02; B-01, B-02 |
| P-18 | Figures show what text says | departs | B-02, B-04, E-09, Fig. 5 label |
| P-19 | Separate panels carry separate values | departs | B-02 |
| P-20 | Number of independent units stated | complies (2,000 test patterns; one slice per device; one run) | C-01; D-09 |
| P-21 | Agreement as effect sizes with uncertainty | departs | Topic 6; F-03 |
| P-22 | Analysis choices disclosed | not enough detail to tell (mask rule, inset choice, metrics shown) | Topic 7; D-04, E-02 |
| P-23 | Scatter consistent with metrics | departs | B-01, B-02 |
| P-24 | Classical baseline and quantum ablation | departs | Topic 4; F-06, F-08 |
| P-25 | Encoding, depth, measurement scheme, mitigation reported | departs | Topic 1 |
| P-26 | Noise model matches hardware | departs | Topic 2; F-02 |
| P-27 | Standard weight-fraction relation | complies | A-07 |
| P-28 | Reference refinement quality reported | departs | Topic 5; A-14 |
| P-29 | Simulation-to-experiment gap quantified | departs | Topic 3; F-03 |

## Effect on verdicts

No verdict changed. The constant-predictor null and the noise-budget estimate were made during Phase 3 and are already reflected in the blocks.
