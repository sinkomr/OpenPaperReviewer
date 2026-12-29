# Phase 5: Methods deep-dive

## Topic 1: Samples and replication

**What the paper does.** Fabrication flow in Fig. 2; no device identifiers or counts anywhere; area 50 × 50 µm² appears only on p. 12; the stack is referred to [8].

**What standard practice requires.** The number of independent devices behind each result (C-STATISTICS).

**Assessment.** Gap. Every temperature, wake-up and fatigue comparison could be one device against another, and no spread between devices is known.

**Claims affected.** A-04, A-12, B-02, B-08, C-01.

**What would close it.** A table of devices, per figure, with several devices per condition.

## Topic 2: Switching measurements and state distributions

**What the paper does.** 1 kHz triangular PUND, wake-up of 10^3 cycles at 3 V, temperature series on warming, Gaussians from 10 pulses per state.

**What standard practice requires.** PUND with non-switching subtraction, uncertainty on derived spreads.

**Assessment.** Sound in outline: PUND loops are smooth and closed and agree across temperature, and leakage is shown to be small. Gap: σ from n = 10 carries about 24 % uncertainty, and Fig. 4b normalizes each temperature to its own saturation.

**Claims affected.** A-04, A-05, C-09.

**What would close it.** More repeats, error bars on σ, absolute switched charge against pulse width.

## Topic 3: Reliability

**What the paper does.** 100 kHz cycling with a loop per decade; unipolar-read retention at 4 K.

**What standard practice requires.** One stated stress and read condition, full quoted duration, leakage checks.

**Assessment.** Gap: stress voltage stated as 3 V and as 2 V; cycle counts 10^6, 10^7, 10^8 and 10^9 attach to different observables; retention data stop near 6×10^4 s. Sound: the 300 K and 4 K endurance shown side by side is an informative control, although at 2 V the two temperatures switch very different charge (about ±9 against ±21 µC/cm², Fig. 7a).

**Claims affected.** B-01 to B-07.

**What would close it.** One protocol table; intermediate states and distributions at the quoted cycle count.

## Topic 4: Compute-in-memory simulation

**What the paper does.** Monte Carlo V−C products, equidistant ADC boundaries, linear-range states (p. 10); metrics from [10].

**What standard practice requires.** A measured capacitive weight per state, stated model inputs and a statement that results are simulated [C-001].

**Assessment.** Gap. The weights' statistics come from polarization, not capacitance; the chosen voltage window, sample count and mapping are not given; no MVM is performed. The text does say "Monte Carlo-sampled", but the title and abstract do not say simulated. Sound: showing four bit configurations, including the poor ones.

**Claims affected.** C-01, C-02, C-03, C-05, C-06, C-07, C-08.

**What would close it.** Per-state C–V at 4 K; a measured multiply-accumulate; code.

## Topic 5: HDC emulation

**What the paper does.** Bit flips injected into class and/or test hypervectors of ISOLET (p. 13).

**What standard practice requires.** Error-free baseline, dimension, bit width, run count [C-001].

**Assessment.** Gap: baseline appears only as an unlabelled dashed line; dimension and word length are not given. Sound: reporting all three placements with box plots.

**Claims affected.** D-01 to D-04.

**What would close it.** A parameter list and the baseline number in the text.

## Topic 6: Energy estimates

**What the paper does.** Three inline numbers (p. 12).

**What standard practice requires.** Inputs that match the measured device, and a peripheral model.

**Assessment.** Gap. Read energy uses the window ΔC ≈ 3 pF in place of the total 70–83 pF; program energy of 1 pJ is inconsistent with a switched charge of 0.8 nC; no ADC model.

**Claims affected.** D-05 to D-08.

**What would close it.** Recalculation with stated inputs.

## Topic 7: Data and code

**What the paper does.** No availability statement.

**What standard practice requires.** Data and code, or a reason.

**Assessment.** Gap.

**Claims affected.** C-01, D-01.

**What would close it.** A repository with device data and both simulation codes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Simulations described to repeat | departs | Topics 4, 5 |
| P-3 | Values agree across sections | departs | B-04, B-07, A-09, E-02 |
| P-4 | Derived numbers recompute | departs | A-07, A-09, D-05, D-06 |
| P-5 | Figures show what text says | departs | B-01, C-05, C-06 |
| P-6 | Separate panels, separate data | complies | Figs. 3–9; no repeated trace noticed |
| P-7 | Controls for temperature and wake-up | not enough detail to tell | A-03, A-12; Topic 1 |
| P-8 | Ordinary alternatives tested | departs | A-03, B-09, D-03 |
| P-9 | Conclusions match results | departs | C-02, D-02, D-08 |
| P-10 | Independent lines of evidence | departs | C-01, D-01 |
| P-11 | Processing steps described, raw data | not enough detail to tell | Topics 2, 4 |
| P-12 | Device count stated | departs | Topic 1 |
| P-13 | Scatter fits sample number | not enough detail to tell | A-04, C-09 |
| P-14 | Uncertainties and calibration | departs | Topic 2; A-05 |
| P-15 | Switching separated from leakage | complies | A-01, A-06 |
| P-16 | Endurance protocol consistent | departs | Topic 3 |
| P-17 | Retention to quoted time | departs | B-01 |
| P-18 | Capacitive weight measured per state | departs | C-01, C-03 |
| P-19 | Software baseline given | departs | D-02; Topic 5 |
| P-20 | Energy follows from device values | departs | D-05, D-06 |

## Effect on verdicts

No verdict changed.
