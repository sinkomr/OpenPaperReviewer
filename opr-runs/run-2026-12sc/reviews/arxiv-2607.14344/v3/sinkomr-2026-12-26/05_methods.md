# Phase 5: Methods deep-dive

## Topic 1: Two-tone spectroscopy

**What the paper does.** Qubit tone during a resonator drive, followed after a depletion time by a separate readout (read from released file metadata [C-011]); Fig. 3.

**What standard practice requires.** A stated pulse sequence, extracted frequencies and widths with uncertainties, residuals against the model; identification of weaker lines [C-009].

**Assessment.** Gap. The method is sound and the revival is clear, but the sequence, extraction and residuals are not given.

**Claims affected.** C-01, C-02, C-05, C-07

**What would close it.** A pulse diagram, extracted f01 and f12 with uncertainties, and a residual panel.

## Topic 2: Photon-number and drive-amplitude calibration

**What the paper does.** Power is rescaled for resonator frequency shift and room-temperature compression (App. E 2, Fig. 17), then one scale is fitted. n uses pφzpf derived from χz. Fig. 4 uses a separate AC-Stark data set, fitted in the released notebook with the same Bessel model and χz.

**What standard practice requires.** A calibration independent of the model under test, such as an AC-Stark measurement [C-010], with uncertainty.

**Assessment.** Gap. θac from the fit is sound within the model. n rests on χz, which has no shown measurement; App. C circuit values imply a coupling 1.3 times larger. The corrections matter: the reviewer's refit without them has 66 to 77 MHz rms residual instead of 15 MHz.

**Claims affected.** A-03, A-04, C-03, C-04

**What would close it.** Report the χz measurement and the independent n calibration with uncertainties.

## Topic 3: Readout and IQ processing

**What the paper does.** Post-selected preparation, 600 ns integration, rotation by the |0⟩ distribution angle, referencing to |0⟩, theory scaled by one factor and mirrored in sign (App. D).

**What standard practice requires.** Raw data shown; sign and rotation conventions fixed independently of the theory where possible.

**Assessment.** Sound for the zero crossing: raw histograms are shown (Fig. 14) and the code is released. The overall sign and scale of the comparison are free.

**Claims affected.** D-01, D-02, D-04, E-04

**What would close it.** Calibrate the demodulation sign with a known displacement.

## Topic 4: Drive-induced transitions

**What the paper does.** State populations after a drive pulse over two cooldowns (Fig. 19).

**What standard practice requires.** Population against power, classification by drive-frequency dependence [C-003].

**Assessment.** Gap. Populations are shown, a good control; no frequency dependence, and no threshold for what counts as detrimental.

**Claims affected.** A-01, D-06, D-07, E-05

**What would close it.** Frequency sweep of the dips; simulated populations through the collapse.

## Topic 5: Theory and numerics

**What the paper does.** Averaged Hamiltonian, Floquet spectra, semiclassical resonator simulation.

**What standard practice requires.** Check of the averaged model against Floquet numerics [C-007].

**Assessment.** Sound, apart from the E_J2 value (8 MHz from Eq. C12, not 17 MHz).

**Claims affected.** B-01 to B-05, E-07

**What would close it.** Correct the number.

## Topic 6: Uncertainty and replication

**What the paper does.** One device, two cooldowns; few uncertainties are quoted (Table I has only a bound on d and averages).

**What standard practice requires.** Uncertainties on device parameters and derived quantities.

**Assessment.** Gap, of limited weight for the sign change, which is large compared with the noise.

**Claims affected.** A-04, C-07, E-01, E-02

**What would close it.** Uncertainties in Table I and on the collapse photon number.

## Topic 7: Data and code availability

**What the paper does.** Data, figure notebooks and measurement software on Zenodo (ref 54).

**What standard practice requires.** Repository with identifier.

**Assessment.** Sound. The record is open and allowed the reviewer to refit Fig. 3.

**Claims affected.** C-01, C-02, C-03

**What would close it.** None.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 7 |
| P-2 | Code and analysis available | complies | Topic 7 |
| P-3 | Quantities carry uncertainty | departs | Topic 6; A-04, C-07 |
| P-4 | Uncertainty propagated | departs | Topic 2; C-04 |
| P-5 | Calibration described | departs | Topic 2 |
| P-6 | Null comparison shown | complies | Figs. 3, 4 low-power points; D-01 |
| P-7 | Protection against expectation | not applicable | deterministic sweeps |
| P-8 | Alternatives tested by measurement | departs | C-05, D-07 |
| P-9 | Processing steps described | departs | Topic 1; C-03 |
| P-10 | Unprocessed data available | complies | Topic 3, 7 |
| P-11 | Robust to processing choices | complies | C-02 refit; Topic 2 |
| P-12 | Evidence excludes ordinary explanations | complies | C-09, D-04 |
| P-13 | Independent lines of evidence | complies | C-09 |
| P-14 | Conclusions match results | departs | A-01 |
| P-15 | Values within established limits | complies | Table I, E-01 |
| P-16 | Same values everywhere | departs | A-03, B-03 |
| P-17 | Derived numbers recompute | departs | A-03, B-03 |
| P-18 | Figures show what is said | complies | C-10 note |
| P-19 | Separate data in separate panels | complies | Figs. 4, 14, 19 |
| P-20 | Sample and run count stated | complies | one device, two cooldowns |
| P-21 | Effect sizes with uncertainty | departs | Topic 6 |
| P-22 | Selection choices disclosed | departs | C-03 excluded window |
| P-23 | Scatter fits measurement | not enough detail to tell | Figs. 3, 19; residual structure in C-02 |
| P-24 | Line identity independent of fit | not enough detail to tell | C-07 |
| P-25 | Line extraction stated | departs | Topic 1 |
| P-26 | Photon number independent of model | not enough detail to tell | C-04; Fig. 4 AC-Stark axis |
| P-27 | Couplings measured and consistent | departs | A-03, A-04 |
| P-28 | Readout sign fixed independently | departs | D-02 |
| P-29 | Populations measured during drive | complies | Fig. 19; D-06 |
| P-30 | Transitions classified by frequency | departs | Topic 4 |
| P-31 | Averaged model checked by Floquet | complies | B-02, Topic 5 |

## Effect on verdicts

No verdict changed.
