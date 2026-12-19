# Phase 5: Methods deep-dive

## Topic 1: Proximity-effect modelling (Sec. 3, Table 1, Fig. 2)

**What the paper does.** Solves the one-dimensional self-consistent Usadel equations for a 120 nm Nb/variable Al bilayer at 50 mK with Kupriyanov-Lukichev boundary conditions, using literature parameters (Table 1) and "a clean Nb/Al interface" (pp. 6-7). Reports gaps of 92% and 85% of the Nb gap for 5 nm and 10 nm Al.

**What standard practice requires.** A statement of the interface parameter and a test of its influence; comparison with a measurement of the stack (T_c, tunnelling) where the number carries a conclusion [C-007]. Ref. [28] fits its interface parameter to a measured gap and critical current.

**Assessment.** Sound as a transparent calculation: the numbers are read correctly from Fig. 2b, the inputs match their sources where opened (C-008, C-007), and an independent Cooper-limit estimate gives 85.5% and 92.2%. Gap: R_B is not given, no sensitivity scan is shown, the top electrode (5 nm Al under 50 nm Nb) is not modelled, and nothing is measured on the fabricated stack.

**Claims affected.** B-01, B-02, B-03, D-03.

**What would close it.** R_B and a scan over it and over σ, ξ and d_Al; a calculation for the 50 nm M2 side; a measured T_c or tunnelling gap of the stack.

## Topic 2: Device fabrication and identity of the samples (Sec. 2, Table 2)

**What the paper does.** Describes the Nb/Al/AlOx/Al/Nb trilayer process adapted from Ref. [22], with nominal thicknesses (p. 5), notes that residual sidewall dielectric may contribute TLS loss, and lists three qubits in Table 2.

**What standard practice requires.** Say what the resonators, ground plane and feedline are made of, and which devices carry which data.

**Assessment.** Gap. Only Qubit 3 carries temperature data (the abstract's "a device"). The resonator, feedline and ground-plane material of the Nb device is not stated, which matters for G-02 and for the Al bondwire discussion (E-05). Table 2 gives ranges for Qubits 1 and 2 without any figure.

**Claims affected.** G-02, E-05, A-01.

**What would close it.** State the resonator material and layout; show the temperature dependence for the other two qubits or say they were not measured.

## Topic 3: Spectroscopy, time-domain measurement and calibration (Sec. 4, S1, S2)

**What the paper does.** Punchout, two-tone spectroscopy, T1 and Ramsey with 4096-8192 shots, no parametric amplifier, HEMT at 3 K; powers are "referenced at the point of generation" (p. 10). Mixing-chamber temperature set with a stage heater, 15 min settling (p. 12). Photon number "approximately 4-8" at −60 dBm (p. 13).

**What standard practice requires.** A calibrated on-chip photon number (for example from AC Stark or measurement-induced dephasing), and a thermometry statement for the sample [C-002 on n̄/n_crit].

**Assessment.** The spectroscopy is routine and the transitions are consistent (C-02). Gaps: no total attenuation or photon calibration (F-06), no sample thermometry above 400 mK (the qubit at 8.755 GHz is expected to be 26-45% excited from 0.4 to 2 K if thermalised, but no population measurement is shown), no fit uncertainties on T1 and T2*.

**Claims affected.** F-06, D-01, E-01.

**What would close it.** Photon-number calibration; qubit population versus temperature (for example from a two-tone line ratio).

## Topic 4: Temperature dependence of coherence and model fits (Sec. 4, Fig. 4, S4)

**What the paper does.** Averages of five measurements with s.d. error bars at nine temperatures; fits to the model of Ref. [5] and to Bose-Einstein and "quasiparticle" curves, with no parameters stated.

**What standard practice requires.** Report fit parameters (T1,0, gap, x_qp, χ, κ) and their uncertainties, and compare each with an independent value [C-001].

**Assessment.** Sound for the data (repeat-based error bars, reproduced T_φ). Gap: a thermal-bath factor with a single parameter already fits T1 (χ² = 1.7, 8 dof), so a quasiparticle term is not needed; an Arrhenius quasiparticle fit requires ≈ 65 µeV (not excluded, since the activation energy of a gap-asymmetric junction is the gap difference, but no parameter is shown); the readout-photon model is ≈ 3σ off in T2*.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** The fit parameters and a statement of which terms were free.

## Topic 5: Resonator analysis versus temperature (Sec. 5, Figs. 5-6)

**What the paper does.** Circle fits at −60 dBm (dressed) and 0 dBm (decoupled), plotted relative to 50 mK; a two-parameter Bose-Einstein fit to the detuning; maps at four temperatures.

**What standard practice requires.** A reference at the same low power or with the qubit detuned; fit results with uncertainties at every temperature shown; common colour scales.

**Assessment.** Sound: the series are smooth, the circle-fit method is standard, the fit statistics are reproducible from the figure (E-06), and the reference and dressed series differ by a clear factor (E-03). Gap: the dressed analysis ends at ≈ 1.2 K while the headline range is 2 K; the reference is at 60 dB higher power; f_fit is not identifiable between 5.8 and 9.3 GHz; the colour scales differ.

**Claims affected.** E-01, E-04, E-06, E-07, E-08.

**What would close it.** Circle-fit results to 2 K with uncertainties, and a detuned-qubit control run.

## Topic 6: Master-equation simulation (Sec. 5, Eqs. (8)-(11), S3, Fig. 6c)

**What the paper does.** Solves the steady state of a multilevel driven transmon-resonator with thermal collapse operators; truncation 8 × 12; drive 0.01 photons; circle fit of the simulated S21; parameters from Table 3.

**What standard practice requires.** Convergence checks (done: 8 × 12 against 9 × 13, within 5%), data and model on common axes, and ablations that isolate the mechanism [C-002, C-006].

**Assessment.** Sound as a calculation: I reproduced it independently from Table 3 (−95 kHz and −7.2 × 10^-5 at 1.2 K at 8 × 12; Fig. 6c ≈ −1.6 × 10^-5 and ≈ −6.8 × 10^-5). The ablations the text describes show no results, and my runs show the detuning is carried by the transmon's thermal occupation, not by the third-order term (F-01). The model's loss is ≈ 2.4 times the measured loss (F-04), and the drive in the model is three orders of magnitude below the experiment's quoted photon number (F-06).

**Claims affected.** F-01, F-02, F-03, F-04, F-05.

**What would close it.** Plot data and model together; show the ablations; run the model at the experimental photon number.

## Topic 7: Al reference comparison (Sec. 6, Fig. 7, S5)

**What the paper does.** Measures one Al transmon from another laboratory in the same cryostat to 500 mK.

**What standard practice requires.** A reference that differs from the device in the one property tested [C-001 for the Al-junction behaviour], and replicate devices.

**Assessment.** Sound as an observation (G-01). Gap: the circuits differ in resonator, frequencies, coupling and fabrication, and the 500 mK panel uses a different window and scale, so the attribution to the gap (G-02) is not tested.

**Claims affected.** G-01, G-02, H-03.

**What would close it.** A matched Al-junction device on the same layout and resonator material.

## Topic 8: Statistics, replication and sample size

**What the paper does.** One device for all temperature series; five runs for T1 and T2*; one reference device.

**What standard practice requires.** The number of independent units behind each result; the unit of replication (cooldown, device, run).

**Assessment.** Gap: the five runs may be repeats on one cooldown, and the dispersive series has no repeat. This leaves the device-to-device and cooldown-to-cooldown variation unknown, but does not change a claim, since the claims are about one device.

**Claims affected.** C-03, E-08, G-01.

**What would close it.** Repeat of the 1-2 K punchout on a second cooldown or a second qubit.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** The Supplementary Information is inside the PDF; no data or code statement; the circle-fit code is cited (Qkit [60]); the QuTiP parameters are in Table 3.

**What standard practice requires.** A data and code statement; the QuTiP script is short enough to share.

**Assessment.** Gap for data and the simulation script; mitigated by the complete parameter table, which let me reproduce the simulation.

**Claims affected.** none.

**What would close it.** A repository with the raw VNA maps, the Fig. 4 data and the simulation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code and analysis detail | departs | Topic 9; F-05 |
| P-3 | Uncertainty on reported quantities | departs | D-02, E-06; Topic 4 |
| P-4 | Uncertainty carried through | departs | B-01, F-06 |
| P-5 | Calibration (power, temperature) | departs | Topic 3; F-06 |
| P-6 | Control where the effect should be absent | departs | E-01, E-04, G-02 |
| P-7 | Protection against expectation | not enough detail to tell | E-01 |
| P-8 | Alternatives tested by measurement | departs | D-03, E-07, F-01, G-02 |
| P-9 | Processing steps described | complies | Topic 5 (circle fit, normalisation) |
| P-10 | Unprocessed data shown | complies | Fig. 5 shows raw maps |
| P-11 | Robustness to processing choices | departs | E-06, E-07 |
| P-12 | Evidence in proportion to claim | complies | no tier-3 claim; headline tier-2 claims judged in groups C-H |
| P-13 | Independent lines of evidence | departs | E-01 |
| P-14 | Conclusions match results | departs | H-02, H-03, H-05 |
| P-15 | Values beyond established limits | complies | operating temperature is within the physics (qubit about half excited at 2 K, H-04) |
| P-16 | Same values everywhere | complies | C-03 (Q-5 noted); Tables 2, 3 agree |
| P-17 | Recomputable numbers | complies | A-02, C-01, H-04, S3 T_φ |
| P-18 | Figures show what the text says | departs | E-01 (colour scales), G-01 (500 mK window) |
| P-19 | Separate panels, different data | complies | Figs. 3, 4, 6b, 6c are different data |
| P-20 | Number of independent units | departs | Topic 8 |
| P-21 | Effect sizes, not thresholds | departs | E-07 |
| P-22 | Analysis choices disclosed | departs | E-01, E-06 (fit range) |
| P-23 | Scatter fits the measurement | complies | Fig. 4 error bars vs scatter; no sign of over-smoothing |
| P-24 | Gap prediction tested | departs | B-01, B-02; Topic 1 |
| P-25 | State-dependent vs state-averaged shift | departs | C-01, F-01 |
| P-26 | Photon number vs n_crit | departs | F-06 |
| P-27 | T1(T) model with gap and parameters | departs | D-02, D-03 |
| P-28 | Simulation amplitude and ablations | departs | F-01, F-04, F-05 |

## Effect on verdicts

No verdict changed.
