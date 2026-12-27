# Phase 5: Methods deep-dive

## Topic 1: Reference method (per-pixel Rietveld maps)

**What the paper does.** Refines the mean pattern of each dataset with TOPAS v7 (Fig. 4; R_wp 13.6 % SOFC, 28.1 % battery; Sec. 3.1, p. 7) and then shows per-pixel "Rietveld" weight-fraction and scale-factor maps (Figs. 7–9, top rows; Sec. 3.2, p. 9). Eq. (2) is the stated weight-fraction relation.

**What standard practice requires.** A per-pixel reference states its refined parameters, constraints, convergence and uncertainty; the round robin on quantitative phase analysis (C-008, abstract only) found "a great deal of variation" between the participating laboratories' results (several methods, Rietveld among them) and little documentation of how errors were derived.

**Assessment.** Gap. The per-pixel protocol, parameter table, mask definition and uncertainty are not described. The mean-pattern fits are shown and are acceptable for the SOFC; the battery fit has R_wp of 28.1 % with large residuals at the strongest peaks (Fig. 4). Every agreement statement depends on this reference.

**Claims affected.** A-07, D-02 to D-09, D-05.

**What would close it.** The refinement protocol, the parameter table, per-pixel esd, and the code.

## Topic 2: Synthetic training and calibration data

**What the paper does.** Single-phase libraries with uniform sampling of a, c and crystallite size within narrow windows set from the mean-pattern refinements (Table 1; Sec. 3.1); mixtures by Eq. (1) with specified phase-number probabilities; Poisson plus Gaussian noise; "no synthetic background term" in the hardware-calibration sets (Sec. 2.2, pp. 4–5); 80:20 library split before mixing (p. 5); 200,000 patterns for pre-training and 20,000 for hardware calibration split 16,000/2,000/2,000 (Fig. 2). Experimental patterns are not used for fitting (Sec. 2.2, 2.4, 2.5).

**What standard practice requires.** Training patterns that reproduce the features of the real data (background, peak profile, texture), with an independent test (C-006 adds Poisson noise and a background to its training libraries), and a test split that cannot leak.

**Assessment.** Sound in several respects: the roles of simulated and experimental data are kept separate and stated, normalisation statistics come from the training split only, and the 80:20 library split is made before mixing. Gaps: no background in the hardware-calibration patterns while the experimental patterns carry one (no treatment of the experimental background is stated); simulator windows tuned to the same samples (disclosed); no check that the 16,000/2,000/2,000 split respects the library partition (A-06); no test of sensitivity to the 64-bin max-pooling or interpolation.

**Claims affected.** A-01, A-02, A-06, C-01, D-05.

**What would close it.** A test on a second sample with different lattice parameters; a background-inclusive training set; the split by library row.

## Topic 3: Hardware execution and noise treatment

**What the paper does.** 18 replicas of the 6-qubit circuit on disjoint qubit paths, 28 shots each, four parts, 2016 pooled shots per pattern; calibration-aware transpilation; two IBM devices (Sec. 2.4, 2.7); noise-aware pre-training with fixed Pauli rates (Sec. 2.3); heads refitted on hardware features (Sec. 2.5).

**What standard practice requires.** The state-preparation cost and noise of an amplitude-encoded input, shots per measurement basis, and the spread of the output over repeats and devices (C-010 for the loader's gate count).

**Assessment.** Gap and sound parts. Sound: replication of the circuit to pool shots, with an explicit warning that "effective shots" are not 2016 shots of one circuit (p. 5), is a clear and fair description. Gaps: no loader circuit or noise treatment (B-03); inconsistent shot counts (2,048 in Fig. 2, 2,000 in Sec. 2.3, 2016 in Sec. 2.4; B-05); no statement of how X, Y and Z are measured; no repeats; the cross-backend result is not reported; SOFC calibration features come from one device (ibm_boston) and experimental features from another (ibm_kingston), with the heads' calibration set not clearly matched to the experiment's device (Sec. 2.7).

**Claims affected.** B-03, B-05, B-06, C-04, F-01, F-02.

**What would close it.** The transpiled circuit, per-basis shots, repeat runs and the cross-backend result.

## Topic 4: Isolating the contribution of the quantum circuit

**What the paper does.** Describes the architecture (Sec. 2.1) and states that the circuit "effectively encodes" and "successfully encodes" features (Secs. 3.1, 3.3, 4). No classical baseline, no noiseless simulation of the circuit, no ablation and no feature analysis appear.

**What standard practice requires.** Equal-size classical features and a noiseless simulation of the same model as controls (C-009: classical baselines routinely match or beat small quantum models, and removing entanglement often does as well).

**Assessment.** Gap. The model has about 36 circuit parameters and about 3.7–4.7 × 10⁴ classical weights per tower (B-08), and the scale-factor tower also receives a classical intensity input (B-02). What the circuit adds cannot be told from the paper. The paper's own scope statement (F-09) is accurate and is an example of a limitation stated plainly.

**Claims affected.** C-04, C-05, D-04, D-11, F-04, F-06, F-07.

**What would close it.** The refit of the heads on an 18-dimensional classical projection, an MLP on the 64 bins and a noiseless statevector run, on the same split and the same experimental maps.

## Topic 5: Metrics and statistics on the synthetic test sets

**What the paper does.** Reports R² and RMSE per phase on 2,000 held-out synthetic SOFC patterns (Fig. 5) and a single R² and RMSE for four battery scale factors (Fig. 6).

**What standard practice requires.** Per-quantity metrics with definitions, units and the target distribution; uncertainty from repeats or intervals (no outside source was opened for this point).

**Assessment.** Gap. The LSM R² and RMSE pair is not jointly possible for a 0–100 wt.% target (C-01); the battery panels print identical values although their scatter differs and an RMSE of 0.1 % on a 0–1 scale does not match the figure (C-02); the first SOFC panel is labelled LCO; test-set composition (15 % single-phase) inflates R². No uncertainty is given.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Per-phase definitions and values; the target histograms.

## Topic 6: Assessing agreement with Rietveld on the experimental maps

**What the paper does.** Shows map triplets (Rietveld, HQNN, relative error with a 0–1 colour scale) and describes them in words: "below 5–10%", "well below 5%", "closely track", "slight edge deviations" (pp. 9–11).

**What standard practice requires.** Parity plots and summary statistics per phase with the reference's uncertainty.

**Assessment.** Gap, with a positive: the paper shows the error maps and the data are shown at pixel resolution, so a reader can quantify the agreement, as was done here. Quantified (extraction, section 3): dominant phases agree to about 4–6 % at the median; Al, Cu and several scale factors much less (D-05 to D-09). The colour scale of 0–1 cannot resolve 5 % (0.05 is black), which is why the text's numbers cannot be read from the figures.

**Claims affected.** D-02, D-05 to D-09.

**What would close it.** Per-phase histograms and parity plots.

## Topic 7: Timing and throughput accounting

**What the paper does.** Table 2 lists pre-training, QPU feature acquisition, head retraining and head inference, with a caption stating what is excluded; Sec. 2.4 reports about 6 h of classical compilation for the battery jobs.

**What standard practice requires.** End-to-end wall time including all stages, against a comparator run on equivalent hardware.

**Assessment.** Sound on disclosure: the exclusions are stated in the caption and the 6 h appears in the text. Gap in interpretation: milliseconds for head inference are used to claim "practical throughput" (E-03) while the stages that dominate the time are outside the table.

**Claims affected.** E-01 to E-05, F-03, F-10.

**What would close it.** A single end-to-end time line and comparison.

## Topic 8: Data processing and availability

**What the paper does.** Describes XRD-CT acquisition, integration (pyFAI), trimmed-mean outlier filtering, reconstruction (parallax-Net or filtered back projection), binning and normalisation (Sec. 2.6–2.7), and names a code repository and two Zenodo records (p. 12).

**What standard practice requires.** Every step to be repeatable and the unprocessed data to be reachable (core cards P-9, P-10, P-1, P-2).

**Assessment.** Largely sound for the acquisition and reduction chain, which is described with settings (energies, beam sizes, steps, filters). Gaps: the normalised scale factor and the per-pixel Rietveld mapping (Topic 1) are undefined; the experimental background treatment is not stated; whether the same two slices were published earlier in [17] and [23] is not said. The code and data links could not be opened from this environment, so availability is as stated and not checked.

**Claims affected.** A-07, D-05, D-07.

**What would close it.** The definitions above, and a statement of which of the datasets are new.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and located | not enough detail to tell | Topic 8; data statement p. 12 (not opened) |
| P-2 | Code or enough detail to repeat | not enough detail to tell | Topic 3, Topic 8; B-03 |
| P-3 | Uncertainty on headline quantities | departs | Topics 5, 6; D-05, C-01 |
| P-4 | Uncertainty carried through | departs | Topic 1; A-07 |
| P-5 | Calibration described | departs | Topic 3; F-01, F-02 (detector calibration is described; device calibration is not) |
| P-6 | Control where the effect should be absent | departs | Topic 4; C-04, F-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2; A-01, A-06 |
| P-8 | Alternatives tested | departs | Topic 4; C-04, C-05, D-11 |
| P-9 | Every processing step described | departs | Topics 1, 8; A-07 |
| P-10 | Unprocessed data shown or available | not enough detail to tell | Topic 8 |
| P-11 | Robustness to processing choices | departs | Topic 2; no test of 64-bin pooling or windows |
| P-12 | Tier-3 evidence strength | not applicable | no claim was given tier 3 |
| P-13 | Independent lines of evidence | departs | Topic 4; F-01, F-06 |
| P-14 | Conclusions matched to results | departs | E-03, F-03, F-04, F-06, F-07, C-04 |
| P-15 | Values beyond established limits | departs | C-01 (R² and RMSE pair impossible for a bounded target) |
| P-16 | Same values everywhere | departs | A-04, B-05, E-05, C-01 label |
| P-17 | Numbers can be recomputed | departs | C-01, C-02, B-05 |
| P-18 | Figures show what the text says | departs | D-06, D-07, D-08, C-01 |
| P-19 | Separate panels, separate data | complies | no duplicated data found; identical printed metrics are C-02 |
| P-20 | Sample size and unit of replication | departs | one slice per device system; patterns are pixels of one slice (D-05); test size stated (2,000) |
| P-21 | Effect sizes with uncertainties | departs | Topic 6; D-05 |
| P-22 | Exclusions and examples disclosed | departs | masks and "representative" insets not defined (Topic 6) |
| P-23 | Scatter fits the measurement | departs | C-02, C-03 |
| P-24 | Rietveld reference described | departs | Topic 1; A-07 |
| P-25 | Accuracy against QPA standards | departs | C-01, D-05 |
| P-26 | Training data match experimental data | departs | Topic 2 (no background; tuned ranges; one sample each) |
| P-27 | Quantum contribution isolated | departs | Topic 4 |
| P-28 | State-loading cost and noise | departs | Topic 3; B-03 |

## Effect on verdicts

No verdict changed.

Phase 7 (verification) later re-judged C-05, F-02 and F-06 (Unsupported to Partially Supported) and lowered the severity of F-04 (Major to Minor); the reasons are in `07_verification.md`, section 5. Topic 4 above is unchanged: the weight-fraction tower sees only the 18 features, so the features carry composition information, but what the circuit adds is still not isolated.
