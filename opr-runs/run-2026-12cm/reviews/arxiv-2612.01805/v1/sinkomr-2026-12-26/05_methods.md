# Methods deep-dive

## Topic 1: Film thickness and interfaces

**What the paper does.** CMP from 5 µm to nominal 3-70 nm on bonded Si (p. 1-2). No thickness or interface data.

**What standard practice requires.** Thickness measured per film; bonded interface resolved [C-010].

**Assessment.** gap. Thickness is the x axis of Fig. 2c,d and of the critical thickness. Calculation: with LiNbO3 alpha from [C-009], eps0|alpha| = 8.854e-12 x 2.012e9 = 0.0178, so heff = (sum d_i/eps_i)/0.0178. The Au/CLN/Si value 9.5 nm implies sum d_i/eps_i = 0.17 nm. A hypothetical 2 nm interlayer with eps = 3.9 adds 0.51 nm, or about 29 nm to heff. Whether such a layer exists here is unknown; if it did, the model and the 8 nm switching could not both hold.

**Claims affected.** A-01, C-02, C-07.

**What would close it.** TEM cross-sections under electrodes.

## Topic 2: PUND polarimetry

**What the paper does.** Reset, P, U, N, D with subtraction; three sets averaged (p. 2).

**What standard practice requires.** Transients, pulse timing and leakage separation shown; loops without switching can occur [C-012].

**Assessment.** gap. The sequence is a sound choice. No transient, amplitude, width, delay, scatter or charge-to-Pr factor is given. +Pr exceeds −Pr in magnitude at every thickness (by about 1 to 18 µC/cm2; 11.5 against 1.3 at 8 nm for MgO:LN), which is unexplained. Electrode area 5.0e-5 cm2 (r = 40 µm), so 2Pr = 150 µC/cm2 is 7.5 nC.

**Claims affected.** A-03, A-04, B-05, B-06, C-01.

**What would close it.** Raw P, U, N, D currents at each thickness.

## Topic 3: Processing of loops

**What the paper does.** Fig. 2a,b "plotted from the experimental results".

**What standard practice requires.** Every step from raw data to figure stated.

**Assessment.** gap. Curves are smooth with flat plateaus and no data points; construction not described.

**Claims affected.** A-04, B-04.

**What would close it.** Describe construction or show measured data.

## Topic 4: PFM

**What the paper does.** +10 V writing on 3.5 µm squares, phase imaging (p. 3).

**What standard practice requires.** Amplitude and phase with background treatment, and switching spectroscopy [C-007, C-008].

**Assessment.** gap. Sound: written contrast is visible at all three thicknesses. Phase difference is not a measure of polarization.

**Claims affected.** D-02.

**What would close it.** Background-corrected amplitude and phase, spectroscopy.

## Topic 5: Retention and endurance

**What the paper does.** Three times to 15 days; five points to 4x10^8 cycles at ±5 V (p. 4).

**What standard practice requires.** Cycling above the switching voltage, stated frequency, several devices.

**Assessment.** gap. Retention is sound over its range. Cycling amplitude is at or below the plotted positive switching voltage of the 12 nm films (5.0 V CLN, 5.6 V MgO:LN, the latter only if the same wave was used).

**Claims affected.** D-03, D-04, D-05.

**What would close it.** Higher amplitude, frequency stated, switching current during cycling.

## Topic 6: Depolarization model

**What the paper does.** Eq. 1-2 and Table I.

**What standard practice requires.** Parameters stated and sourced; limits of single-domain screening [C-004, C-006, C-011].

**Assessment.** gap. Eq. 2 is the standard form and Table I is consistent with it (Pmax about 74.5 and 77 µC/cm2). alpha, beta, d_i, eps_i are not given. Eq. 1 as written lacks a factor 1/2 on the depolarization energy. The formula treats Si like a metal with a fixed d/eps; for doped Si the screening depends on carrier density and bias polarity, and only an upper bound on resistivity is given.

**Claims affected.** C-03, C-05, C-07, E-05, E-06.

**What would close it.** Parameter table and semiconductor screening treatment.

## Topic 7: Statistics and availability

**What the paper does.** "three sets of data" averaged; data on request.

**What standard practice requires.** Unit of replication, scatter, uncertainty, deposited data.

**Assessment.** gap. No uncertainty on any quantity; not stated whether the three sets are devices or repeats; no code.

**Claims affected.** B-05, B-06.

**What would close it.** Scatter per thickness and deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 7 |
| P-2 | uncertainties and calibration | departs | Topics 1, 7 |
| P-3 | control or null | departs | claim C-01; Topic 2 |
| P-4 | processing and raw data | departs | Topics 2, 3 |
| P-5 | conclusions match results | departs | claims C-07, D-05 |
| P-6 | independent lines of evidence | departs | claim D-02; Topic 4 |
| P-7 | internal consistency | departs | claims B-06, D-04 |
| P-8 | replication and scatter | not enough detail to tell | Topic 7 |
| P-9 | PUND transients and leakage | departs | Topic 2 |
| P-10 | charge balance, cycling amplitude | departs | Topics 2, 5 |
| P-11 | PFM beyond phase contrast | departs | Topic 4 |
| P-12 | thickness and interface | departs | Topic 1 |
| P-13 | model parameters and limits | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
