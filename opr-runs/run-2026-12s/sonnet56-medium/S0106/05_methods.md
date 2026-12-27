# Methods deep-dive

## Topic 1: Synthetic data and test sets
**What the paper does.** Mixes single-phase simulated patterns with random coefficients, labels them with Eq. 2, adds Poisson and Gaussian noise, and states that pure-phase libraries were split before mixing (Sec. 2.2).
**What standard practice requires.** Weight fractions from scale factor, mass and volume follow the Rietveld relation [C-008]; Eq. 2 does. A held-out set should not share source patterns with training.
**Assessment.** Labels sound. Gap: the released code splits mixtures, not libraries, and takes the hardware calibration and test rows from the pre-training split [C-004]. No background term is simulated, while experimental patterns are processed by the same model.
**Claims affected.** A-04, B-01, B-03.
**What would close it.** The split indices and code version used for Figs. 5 and 6.

## Topic 2: Accuracy reporting
**What the paper does.** Parity plots with R2 and RMSE (Figs. 5, 6); relative-error maps (Figs. 7-9); no summary statistics for the maps.
**What standard practice requires.** Per-phase metrics computed on the plotted predictions, with units; error statistics with their masks.
**Assessment.** Gap. Fig. 5's LSM pair is impossible for a 0-100 % variable; Fig. 6 prints one pair of values four times with a percent sign; the text's error statements for Figs. 8 and 9 disagree with the maps.
**Claims affected.** B-01, B-03, D-02, D-03, D-05, F-03.
**What would close it.** A table of per-phase bias, RMSE, R2 and median relative error, with the predictions released.

## Topic 3: Role of the quantum circuit
**What the paper does.** Amplitude-encodes 64 bins, applies a 36-parameter circuit, measures 18 single-qubit observables, feeds classical heads (the scale-factor head also gets the pattern maximum).
**What standard practice requires.** A classical model on the same inputs, and an ablation of the circuit [C-009]; a statement of classical simulation and state-preparation cost [C-010, C-012].
**Assessment.** Gap. Each observable is a quadratic form of the normalised input, fixed once the gates are frozen. Exact noiseless simulation of 38,343 random inputs took 7-8 s (numpy, 4 cores). No baseline, ablation or state-preparation circuit is reported; data loading is named only as a general limit (Sec. 4). The paper does state that it claims no superiority in speed or accuracy.
**Claims affected.** B-04, F-02, F-04, F-09, E-03.
**What would close it.** The same pipeline with simulator features and with classical features.

## Topic 4: Noise handling and hardware execution
**What the paper does.** Pauli-error injection in pre-training; 18 replicas; head retraining and fixed normalisation on hardware features; two IBM processors.
**What standard practice requires.** Tests with and without each mitigation, and across calibrations.
**Assessment.** The execution is documented with shot and timing detail, and pooling over replicas is explained plainly, including that effective shots are not single-circuit shots. Gap: no ablation or repeat; shot numbers and backends differ between text, figure and released configuration.
**Claims affected.** E-01, E-04, E-05.
**What would close it.** Ablations; job identifiers; one consistent settings table.

## Topic 5: Experimental data and Rietveld reference
**What the paper does.** Trimmed-mean integration, reconstruction, cropping or max-pooling to 64 bins, per-pattern L2 normalisation; Rietveld maps as reference.
**What standard practice requires.** Stated intensity normalisation linking simulation to experiment; uncertainty or fit quality of the reference [C-007].
**Assessment.** Processing of patterns is described well. Gap: how experimental intensities and Rietveld scale factors map to the 0-1 training targets is not stated; pixel mask and relative-error definition are not stated. Excluding experimental patterns from labelled fitting is sound.
**Claims affected.** D-04, D-05, F-03.
**What would close it.** The normalisation constants and the map-comparison code.

## Topic 6: Availability
**What the paper does.** Public code repository and two Zenodo records.
**What standard practice requires.** Code and data that reproduce the figures.
**Assessment.** Code is public [C-004]; no figure or map-comparison code was found in the files read. Zenodo could not be reached from this run, so data availability is not checked.
**Claims affected.** F-07.
**What would close it.** Scripts that regenerate Figs. 5-9.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | not enough detail to tell | Topic 6 (Zenodo unreachable) |
| P-2 | Code matches description | departs | Topic 6; A-04, E-05 |
| P-3 | Uncertainties on headline quantities | departs | Topic 2 |
| P-4 | Reference method uncertainty | departs | Topic 5 |
| P-5 | Comparison without the contribution | departs | Topics 3, 4 |
| P-6 | Blind or pre-fixed analysis | complies (experimental data unlabelled) | A-03 |
| P-7 | Processing steps described | departs (scale normalisation) | Topic 5 |
| P-8 | Robustness to processing choices | not enough detail to tell | Topic 5 |
| P-9 | Proportionate evidence | departs | F-04 |
| P-10 | Values beyond limits | departs | B-01 |
| P-11 | Same values everywhere | departs | B-03, E-05 |
| P-12 | Figures match text | departs | B-01, D-02, D-05 |
| P-13 | Independent samples stated | departs (one slice of one device each; not discussed) | Topic 5 |
| P-14 | Test set independence | departs in released code | A-04 |
| P-15 | Classical comparison | departs | Topic 3 |
| P-16 | Classical simulability | departs (limits noted in Sec. 4 only generally) | Topic 3 |
| P-17 | State-preparation cost | departs | Topic 3 |
| P-18 | Rietveld quality beyond Rwp | not enough detail to tell | A-05 |

## Effect on verdicts
No verdict changed.
