# Phase 5: Methods deep-dive

## Topic 1: Linewidth and Q extraction

**What the paper does.** Q from the width of the impedance peak (Methods p.21; Fig. 5c-e), defined on |Z|^2; sweeps with 0.5-0.6 Hz steps at the lattice optimum, about 10 Hz for the dimer.

**What standard practice requires.** Several points across the linewidth, a stated lineshape, fit uncertainties and repeats; Petersan and Anlage compare methods on 801 points over about four bandwidths and find nonlinear least-squares Lorentzian fitting more accurate and precise for noisy data [C-010].

**Assessment.** Gap. The lattice peak has one point above the half-power level; the fit is a Lorentzian in |Z| (Methods), a shape that differs from a single pole's |Z|, and with a single-pole shape the width has no lower limit; no uncertainty. The single-node line is well sampled and sound.

**Claims affected.** D-01, D-04, D-06, F-01.

**What would close it.** Steps of 0.05 Hz, complex (amplitude and phase) fit, up and down sweeps, ring-down.

## Topic 2: Impedance measurement and loading

**What the paper does.** Current inferred from the voltage across a 1 MΩ shunt (pp.20-21); 15 pF input plus about 15 pF stray per channel (S5.4).

**What standard practice requires.** Parallel capacitance at the sense node is calibrated out, or a known load is measured (unverified judgement).

**Assessment.** Gap for absolute |Z|: about 27 kΩ of reactance in parallel with 1 MΩ at 198 kHz. Q is little affected by a flat factor. The frequency sources and paired two-channel acquisition are described.

**Claims affected.** C-04.

**What would close it.** Open, short and known-load calibration of the chain.

## Topic 3: Controls for attribution

**What the paper does.** Compares a 32-node lattice with one node and a 2-node dimer, each tuned separately (88 mV against 1.15 V drive, different coupling modules). The gapless lattice is only simulated (S6.2).

**What standard practice requires.** A control that differs only in the tested ingredient, tuned by the same protocol (unverified judgement).

**Assessment.** Gap. This is the main weakness: predicted lattice/dimer advantage about 2 (1.4 with the paper's disorder profile), measured about 18.

**Claims affected.** E-01, E-05, F-05.

**What would close it.** Build the c1 = c2 lattice; same tuning and sampling for all.

## Topic 4: Disorder model

**What the paper does.** Gain-resistance disorder with exp(-10 d/8) profile; reactive disorder treated only in S11.5 text (S6, Fig. 4).

**What standard practice requires.** The profile comes from measured noise, and sensitivity to it is shown.

**Assessment.** Gap: for independent gain noise the ranking against the dimer reverses between α = 10 and α = 5 (recomputed, B-01). The clean-limit circuit model itself is sound: couplings, EPs and coefficients were reproduced.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** Per-converter noise measurement and a profile sweep.

## Topic 5: Gain-loss calibration and operating point

**What the paper does.** Nominal 270 Ω loss, 180 Ω gain, estimated 12 mΩ series resistance (p.19); tuning of κ, f and drive.

**What standard practice requires.** Effective admittances measured at the operating frequency and amplitude.

**Assessment.** Gap: nominal values imply net loss, the pseudo-spectra imply net gain; κc = 4.18 nF is below the model EPs. Component preselection and magnet trimming of nodes are careful steps.

**Claims affected.** C-02, E-02, C-01.

**What would close it.** Impedance of isolated gain and loss nodes against drive.

## Topic 6: Stability and noise

**What the paper does.** 5-minute voltage records and Allan deviations at five couplings (Ext. Data Fig. 1).

**What standard practice requires.** For a linewidth claim, width and centre frequency against time, against controls; EP noise is judged through linewidth [C-005].

**Assessment.** Gap. Reporting Allan deviations and the ratio is useful for amplitude noise; no linewidth or frequency stability is measured.

**Claims affected.** E-03, E-04, D-05.

**What would close it.** Repeated sweeps or ring-downs over hours.

## Topic 7: Spectrum reconstruction

**What the paper does.** Eigenvalues from (I+T)(I-T)^-1 of measured transfer ratios, arbitrary units, grounded configuration (pp.16-17, S3).

**What standard practice requires.** Calibrated units and an uncertainty or a comparison with the model.

**Assessment.** Qualitative only; adequate for mode localisation, not for locating zeros at the 1e-4 level. The paper states that the configuration differs from the impedance measurement.

**Claims affected.** E-02, D-05.

**What would close it.** Calibrated, complex eigenvalues with model overlay against κ.

## Topic 8: Data and code availability

**What the paper does.** Data "will be made available in a Zenodo repository upon publication"; no code statement (p.24). The supplement (S1-S11) is included.

**What standard practice requires.** Raw sweeps and analysis code available for review (unverified judgement).

**Assessment.** Gap at the time of review. The supplement is detailed and permits model reconstruction.

**Claims affected.** D-01.

**What would close it.** Deposit sweeps for Fig. 5 and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 8 |
| P-2 | Uncertainties on Q values | departs | D-01; Topic 1 |
| P-3 | Impedance and frequency calibration | departs | C-04; Topic 2 |
| P-4 | Measured band-gap control | departs | E-01; Topic 3 |
| P-5 | Ordinary causes of sharp peak | departs | D-01, E-01 |
| P-6 | Fitting steps and raw data | departs | D-01; Topic 1 |
| P-7 | Tier-3 evidence excludes alternatives | departs | E-01, E-04, E-05 |
| P-8 | Conclusions match results | departs | B-04, F-04, F-05 |
| P-9 | Values beyond previous bests | departs | D-01, F-01 |
| P-10 | Numbers agree and recompute | departs | C-02; A-02, A-05 recompute |
| P-11 | Separate panels are separate | not enough detail to tell | D-07 |
| P-12 | Repeats and data selection | departs | D-01, D-04; Topic 1 |
| P-13 | Scatter consistent with measurement | not enough detail to tell | D-01; Topic 6 |
| P-14 | Linewidth sampling and fit | departs | D-01; Topic 1 |
| P-15 | EP noise measured | departs | E-04; Topic 6 |
| P-16 | Gain and loss measured | departs | C-02, B-02; Topic 5 |
| P-17 | Measurement-chain loading | departs | C-04; Topic 2 |

## Effect on verdicts

No verdict changed.
