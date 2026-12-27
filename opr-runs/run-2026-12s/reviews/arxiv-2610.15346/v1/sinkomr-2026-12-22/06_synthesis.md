# Review of "Programmable memristive circuits for reconfigurable collective pseudomagnetic ordering, transport, and learning"

| | |
|---|---|
| Paper | arXiv:2610.15346, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes threshold-switching circuit units whose binary states are ordered by signed feedback, encoded by a microcontroller into a 6×6 resistor lattice as ferromagnet-, antiferromagnet- or altermagnet-like transport networks, and, in simulation, used as a reservoir. The resistor-lattice measurements do show that the selected rule changes the conduction pattern, most clearly the orthogonal spreading from the two sublattices in the altermagnet-like case. The magnetic reading goes further than the circuit: the lattice has one orbital per site and no second spin sector; its nearest-neighbour network is the same in all three settings, so the measured antiferromagnet and altermagnet spectra lack the weak inter-sublattice coupling of the model; and by the paper's own symmetry operation the ferromagnet rule is invariant under rotation combined with state reversal, contrary to the text. The experimental ordering data are not in the main text, and the reservoir model's calibration is not shown.

**In plain language.** The paper reports a circuit that switches between two states and a small resistor grid whose wiring can be reconfigured. The measurements show that the grid conducts differently depending on the chosen setting. The analogy with three kinds of magnets is only partly carried by what was built and measured. Several parts, including the learning demonstration, are computer simulations.

## 2. What the paper establishes

- A circuit unit shows hysteresis between two conduction branches (A-03, A-05).
- The linear analysis of the feedback chain is correct, and numerics show the expected ordering (B-03, B-04).
- In the circuit model, bond pinning against a collective channel gives a depinning boundary that this review reproduced with a two-line estimate (B-05, B-06).
- In the 2D model the collective resistance tunes selection between uniform and staggered states, with stated sampling intervals; recovery after eight flips, return to either target from the same setting and a reliability region are reported with clear criteria (C-01, C-02, C-04, C-05, C-06). The uniform basin is much wider than the staggered one.
- The four-band model's symmetry statements for AFM and AM hold (D-01 to D-03).
- On the built lattice, the AFM-type spectrum is degenerate on X-M-Y, and AM-type voltage spreading is orthogonal between sublattices while AFM-type is not (E-04, E-07, E-08). The full 36×36 impedance matrix was measured.
- The simulated reservoir reaches 93.11%, comparable to linear readout of raw pixels, rising with size; its state evolution is what carries earlier columns into the final read (F-02 to F-05).
- Background statements on altermagnets and memristor reservoirs are supported (G-01, G-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The built lattice does not carry the magnetic analogy as described (D-05, E-01, E-02, E-03, E-05)

The paper says each programmed circuit realizes the low-energy two-band sector of Eq. 9. In that model the antiferromagnet and altermagnet sectors pair opposite pseudospins on the two sublattices, coupled only weakly through t⊥ (Fig. 4f,j). The methods keep the nearest-neighbour network the same in all three settings, and the measured splitting at Γ is about 0.40 mS for AFM and AM against 0.42 mS for FM (Fig. 4d,h,l, read to ±0.05 mS). With one sector there is no pseudospin to polarise or split: the labels come from the model. In the AFM setting both selectors are constant over a checkerboard input, so all sites are equivalent and the degeneracy on X-M-Y also follows from band folding. What stands: three different resistor networks with the diagonal anisotropy the rules prescribe, and in the AM case rotation-related spreading on the two sublattices (Fig. 5c). Resolution: publish resistor values, overlay the calculated Laplacian bands of the built circuit, show eigenvector weights, and word the analogy to match.

#### I-2: The ferromagnet rule keeps a rotation-plus-reversal symmetry (D-04)

Eq. 20 (Q = m, P = mη) is the same pair of formulae as the altermagnet rule, Eq. 19. The operation used there, (m, η, ρ) → (-m, -η, -ρ), leaves P and ρQ unchanged for the uniform state, so a sublattice-exchanging spatial operation does restore the FM circuit, against the statement after Eq. 20. A reversed uniform pattern of course stays reversed; the paper's test, for the AFM and AM rules as here, is invariance of the encoded conductances. The FM and AM circuits differ through the input pattern. Resolution: correct the statement, or define an FM rule that breaks this symmetry.

#### I-3: Real space does not separate the ferromagnet and antiferromagnet settings (E-09)

Fig. 5a and 5b show the same spreading direction for both injection sites. The stated difference, amplitude, cannot be read from max/min colour bars. Momentum-space spectra do differ, by a small splitting on X-M-Y. Resolution: scaled voltages with uncertainties and a real-space measure that differs.

#### I-4: Experimental evidence for the states and their ordering is mostly not shown (A-01, A-04, B-01, B-02)

The main text has one I-V loop. The 36-unit cycle data and all coupled-unit waveforms are in a supplement that is not available; Fig. 2e,g are numerical. Retention is not shown, and the paper does not say whether the unit is an emulator circuit or contains a memristive device. Resolution: supply the supplement, with retention data and a schematic.

#### I-5: The stages are not shown to be connected (G-03, G-04)

The binary maps reach the encoder by offline transfer, two-dimensional ordering is simulated, and no measured map is shown to come from collective dynamics. The abstract's modular route is a design in which parts are shown separately. Resolution: an end-to-end hardware run, or wording that says which links are offline or simulated.

#### I-6: The reservoir model is called device-calibrated without a shown calibration (F-01)

No fit or parameters tie the model to the hardware, and the simulated 2 µs column time is far from the 1 kHz measurement. What stands is that a numerical threshold-memristor model produces history-dependent features. Resolution: show the fitted parameters and the model overlaid on measured responses.

## 4. Minor and cosmetic points

- C-05 (supported; note): the uniform pattern is also reached with 18 of 36 sites flipped, where the input has zero overlap with it (Fig. 3e), and unrelated inputs and the opposite-sign pattern are not tested.
- F-03 (supported; note): with the state frozen, the one read depends on the last image column, blank in 98.6% of test images (computed in this review), so chance accuracy follows from the protocol (commonest test digit 11.35%; reported 11.43%). It does not show what nonlinear dynamics add beyond memory.
- A-02: Eq. 2 omits the resistance bounds of the cited model; ref. 40 uses stochastic switching.
- C-03: the shift of the crossover from 1000 Ω to 1365 Ω is attributed to the drive without a drive-off test.
- E-06: FM amplitude difference cannot be read.
- E-10: the SVD cutoff analysis is not available.
- F-06: no timing sweep is shown.
- Fig. 2c has no current unit; Fig. 6h has no spread; 4,000 training images are unaccounted for.
- Ref. 28 has a published correction to figure brackets and one formula [C-009]; nothing here depends on them. RuO2 magnetic order is disputed [C-006].

## 6. References

Ref. 18 [C-003], ref. 41 [C-004] and ref. 48 [C-005] support their use. Ref. 2 [C-001] and ref. 40 [C-002] support theirs in part: ref. 2 has a bounded threshold law and ref. 40 stochastic memristors. Other references were not opened.

## 7. Methods

- Unit characterisation: one loop, no parameters or retention.
- Coupled-unit experiment: not shown.
- Simulations: interval statistics and criteria are sound; parameters and code are missing.
- Transport: complete impedance-matrix measurement with correct current bookkeeping; no component values, tolerances, uncertainties or theory overlay.
- Reservoir: clear splits and paired seeds; no calibration or isolating control.
- Availability: data on request, no code, supplement absent.

## 8. What would settle the open questions

Smallest set for the main transport and symmetry findings (there are no Critical findings):

1. Component values and calculated Laplacian bands of the built circuit over Fig. 4d,h,l, with eigenvector weights.
2. Correction of the FM symmetry statement.

Then:

3. Coupled-unit waveforms, 36-unit cycle and retention data, and a unit schematic.
4. A hardware run from collective ordering to readout to encoder.
5. Recovery tests with unrelated inputs.
6. Reservoir model fit; optionally a linear-memory control.
7. Scaled Fig. 5 data showing how FM and AFM differ.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: binary states as pseudospins, experimentally | established in part |
| B-01: signed feedback selects order, experimentally | not established (evidence not available) |
| B-06: domain-wall control in simulation | established |
| C-05: pattern recovery | established |
| D-05: FM, AFM, AM transport analogs | established in part |
| E-02: spectra reproduce the three relations | established in part |
| E-08: AFM and AM spread voltage differently | established |
| E-09: three signatures in momentum and real space | established in part |
| F-01: device-calibrated reservoir features | established in part |
| G-04: modular route from dynamics to order, transport, learning | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Binary states as pseudospins | 2 | Partially Supported | Major | Medium |
| A-02 | Threshold rule attribution | 1 | Partially Supported | Minor | High |
| A-03 | Hysteretic I-V loop | 1 | Supported | none | High |
| A-04 | 36-unit reproducibility | 2 | Cannot Evaluate | Major | High |
| A-05 | State variable set by history | 1 | Supported | none | Medium |
| B-01 | Experimental order selection | 2 | Cannot Evaluate | Major | High |
| B-02 | Coupled-unit measurements | 2 | Cannot Evaluate | Major | High |
| B-03 | Linear mode selection | 1 | Supported | none | High |
| B-04 | Numerical ordering | 1 | Supported | none | Medium |
| B-05 | Bond pinning | 1 | Supported | none | High |
| B-06 | Depinning diagram | 2 | Supported | none | High |
| C-01 | Crossover in 2D | 1 | Supported | none | High |
| C-02 | Crossover resistance | 1 | Supported | none | High |
| C-03 | Cause of the shifted crossover | 2 | Unsupported | Minor | Medium |
| C-04 | Recovery after eight flips | 1 | Supported | none | High |
| C-05 | Return to either pattern | 2 | Supported | none | Medium |
| C-06 | Operating region | 1 | Supported | none | High |
| D-01 | AFM and AM rules | 1 | Supported | none | High |
| D-02 | AFM boundary degeneracy | 2 | Supported | none | High |
| D-03 | AM splitting in the model | 2 | Supported | none | High |
| D-04 | FM rule symmetry | 2 | Contradicted | Major | Medium |
| D-05 | Three transport analogs | 2 | Partially Supported | Major | High |
| E-01 | Circuit as low-energy sector | 2 | Contradicted | Major | Medium |
| E-02 | Spectra reproduce theory | 2 | Partially Supported | Major | Medium |
| E-03 | Measured pseudospin polarisation | 2 | Unsupported | Major | High |
| E-04 | AFM degeneracy observed | 1 | Supported | none | High |
| E-05 | Measured AM splitting | 2 | Partially Supported | Major | Medium |
| E-06 | FM voltage profiles | 1 | Partially Supported | Minor | High |
| E-07 | AM orthogonal spreading | 1 | Supported | none | High |
| E-08 | AFM versus AM spreading | 2 | Supported | none | High |
| E-09 | Three signatures resolved | 2 | Partially Supported | Major | Medium |
| E-10 | SVD cutoff check | 1 | Cannot Evaluate | Minor | High |
| F-01 | Device-calibrated features | 2 | Partially Supported | Major | High |
| F-02 | Reservoir accuracy | 1 | Supported | none | Medium |
| F-03 | What the OFF control shows | 2 | Supported | none | Medium |
| F-04 | Comparable to raw pixels | 1 | Supported | none | Medium |
| F-05 | Size scaling | 1 | Supported | none | High |
| F-06 | Timing as design parameter | 2 | Unsupported | Minor | High |
| G-01 | Altermagnet background | 1 | Supported | none | Medium |
| G-02 | Memristor reservoir background | 1 | Supported | none | High |
| G-03 | Ordering linked to transport | 2 | Partially Supported | Major | Medium |
| G-04 | Modular route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pershin et al. 2009 | full text | confirmed |
| C-002 | Dowling and Pershin 2022 | full text | confirmed |
| C-003 | Šmejkal et al. 2022 | full text (preprint) | confirmed |
| C-004 | Du et al. 2017 | full text | confirmed |
| C-005 | Rikvold et al. 2016 | full text | confirmed |
| C-006 | Hiraishi et al. 2024 | full text (preprint) | confirmed |
| C-007 | Lee et al. 2018 | full text (preprint) | confirmed |
| C-008 | Lanza et al. 2019 | abstract | corrected |
| C-009 | Correction to Feng et al. 2022 (ref. 28) | full text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available; A-04, B-02 and E-10, and the experimental part of B-01, rest on it.
- No raw data or code were available; no simulation was rerun. The check of the OFF control used the public MNIST test images and a bilinear resize written for this review.
- Values from plots carry the stated reading uncertainties.
- Most of the paper's references were not opened.
