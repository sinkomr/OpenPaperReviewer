# Phase 5: Methods deep-dive

## Topic 1: Hardware execution

**What the paper does.** Runs 18 copies of a six-qubit circuit in parallel, in four parts of 28 shots, on ibm_boston and ibm_kingston (Secs. 2.4 and 2.7, pp. 5-7).

**What standard practice requires.** Backend, shots, layout and timing, and a clear account of what an "effective shot" is.

**Assessment.** Sound. Shots and times agree across both datasets at about 300 us per execution. The paper warns that 2016 effective shots are not 2016 shots on one circuit. Not reported: circuit depth, job identifiers, calibration data. The released configuration names a different backend and shot number [C-001].

**Claims affected.** B-01, B-02.

**What would close it.** Job identifiers and the compiled two-qubit gate count.

## Topic 2: Synthetic data and test design

**What the paper does.** Mixes single-phase library patterns, adds noise but no background, and tests on 2,000 held-out patterns (Secs. 2.2 and 2.5).

**What standard practice requires.** Test data independent of training, and scores for every quantity later mapped.

**Assessment.** Gap. Known labels and a fixed normalisation taken only from training data are good practice. But the released code does not split the libraries before mixing and draws the calibration set from the pre-training split [C-001]. No synthetic scores are given for battery weight fractions, and the printed scores for LSM and for all battery scale factors cannot be right.

**Claims affected.** A-01, C-01, C-02.

**What would close it.** A table of R2 and RMSE for each phase and quantity, on patterns new to every training stage.

## Topic 3: From network output to published maps

**What the paper does.** Applies the fixed heads to "all masked experimental pixels" (Sec. 2.5, p. 6) and shows maps beside Rietveld.

**What standard practice requires.** Every step between output and figure stated (P-9), and unprocessed output available (P-10).

**Assessment.** Gap, and the most important one. The zeros in the HQNN maps coincide with the zeros in the Rietveld maps for all seven phases, with no exception in 36,201 phase pixels. A softmax does not return exact zeros, and small values rounded to black would not match the reference in every pixel, so there is a masking step that the text does not describe. The weight fractions still add to 100, so it was followed or accompanied by renormalisation. In 51% of battery pixels this leaves a single phase at 100 wt% whatever the network predicted.

**Claims affected.** D-01, D-03, D-04, D-05, D-06, D-08.

**What would close it.** Unmasked output for every pixel, and a statement of where the mask came from.

## Topic 4: The Rietveld reference

**What the paper does.** Fits the mean pattern of each scan with TOPAS (Fig. 4) and compares the HQNN with per-pixel Rietveld maps whose settings are not given.

**What standard practice requires.** Free parameters, background, texture treatment and an error estimate for a reference that is used as truth. This is a judgement and no source is cited for it.

**Assessment.** Gap. The battery fit has Rwp = 28.1%, and Al and Cu each have one reflection in the window. For rolled foils and graphite, preferred orientation changes the strength of a single reflection, so the reference scale factors are themselves uncertain. The paper calls the comparison one with Rietveld and not with truth, which is right.

**Claims affected.** A-02, A-04, D-01, D-06, D-07.

**What would close it.** Refinement settings, and per-pixel uncertainties from the refinement over the full angular range.

## Topic 5: Controls for the quantum part

**What the paper does.** Freezes a simulator-trained circuit and retrains classical heads on hardware features.

**What standard practice requires.** Classical models of similar size and a version of the model without its quantum character [C-003].

**Assessment.** Gap. There is no baseline, no untrained circuit, no simulator-to-hardware comparison and no test without noise injection. The heads have about 94,000 weights for four phases and could learn from many kinds of 18-number input. The simulated noise follows the ansatz gates but not the state preparation, which needs at least about 29 CNOTs for a general real 64-amplitude state, against 12 in the ansatz. The paper is open about claiming no quantum advantage (pp. 2, 12).

**Claims affected.** B-04, C-03, E-01, E-02, E-03, E-05.

**What would close it.** The same heads trained on 18 principal components, on an untrained circuit, and on noiseless features.

## Topic 6: Uncertainty and replication

**What the paper does.** Gives single values from single runs on one scan of each device.

**What standard practice requires.** Spread over training seeds and hardware runs, and an uncertainty per prediction, as PQ-Net gave through ensembles [C-006].

**Assessment.** Gap. Shot noise alone is up to 1/sqrt(2016) = 0.022 per feature and is visible as grain in the HQNN maps. The four measurement parts already allow an estimate from existing data.

**Claims affected.** B-04, D-01, E-02.

**What would close it.** Maps from each of the four parts separately.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies (archives named, not reachable from here) | Extraction, section 6 |
| P-2 | Code available and matching | departs (available, with differences) | A-01, B-01; Topics 1, 2 |
| P-3 | Uncertainty on headline quantities | departs | C-01, C-02; Topic 6 |
| P-4 | Reference uncertainty carried through | departs | D-01; Topic 4 |
| P-5 | Detector calibration | complies (CeO2 standard, p. 6) | Extraction, section 4 |
| P-6 | Control without the claimed effect | departs | B-04, E-01; Topic 5 |
| P-7 | Choices fixed before the maps were seen | not enough detail to tell | A-03 |
| P-8 | Alternatives tested | departs | E-01 |
| P-9 | Every processing step described | departs | D-01; Topic 3 |
| P-10 | Unprocessed predictions available | departs | D-01; Topic 3 |
| P-11 | Robust to window and binning | not enough detail to tell | D-07 |
| P-12 | Evidence in proportion | departs | E-03, E-05, F-01 |
| P-13 | Independent lines of evidence | complies in part: synthetic and experimental tests, two devices | C-03, D-01 |
| P-14 | Conclusions match results | departs | B-06, E-03 |
| P-15 | Values beyond a limit | departs (LSM score) | C-01 |
| P-16 | Same counts throughout | departs (7,879 against about 10,000) | B-03 |
| P-17 | Recomputable numbers | departs for scores; complies for shots and counts | B-01, B-02, C-01, C-02 |
| P-18 | Figures show what the text says | departs | C-02, D-03, D-05, D-06, D-07 |
| P-19 | Separate panels, separate data | departs: values differ, but zero pixels are identical | D-01; Topic 3 |
| P-20 | Unit of replication | departs (one scan of each device, not discussed) | E-02 |
| P-21 | Effect sizes with uncertainties | departs | Topic 6 |
| P-22 | Exclusions disclosed | departs (phase masks) | D-01 |
| P-23 | Scatter fits the measurement | complies inside the outlines; departs at their edges | D-01, D-03 |
| P-24 | Classical and entanglement-free baselines | departs | E-01; Topic 5 |
| P-25 | Simulator against hardware features | departs | B-04, C-03 |
| P-26 | Uncertainty per prediction | departs | Topic 6 |
| P-27 | Reference well determined | departs for Al and Cu | Topic 4 |
| P-28 | Noise model covers the whole circuit | departs | B-04; Topic 5 |

## Effect on verdicts

No verdict changed.
