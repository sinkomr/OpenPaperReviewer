# Methods deep-dive

## Topic 1: Mechanical testing in the chamber
**What the paper does.** Cubes with lubricated platens, ball joint, thermocouples and 20 min stabilisation; three specimens per compression condition (Secs. 2.3, 3.3).
**What standard practice requires.** Replication, temperature control, friction control (P-1, P-2).
**Assessment.** Sound. Replicate curves overlap closely. Minor gaps: load-cell details and tension specimen number are not given; maximum strain differs from the protocol.
**Claims affected.** A-02, A-03, C-01, C-02.
**What would close it.** Instrument specification and specimen counts.

## Topic 2: DMA and time-temperature superposition
**What the paper does.** Two geometries, horizontal shifts, no vertical shift (Sec. 2.2, Fig. 3).
**What standard practice requires.** Continuity of modulus and loss measures (P-10) [C-001].
**Assessment.** Sound for its use as a guide. The overlap has visible scatter. The shift factors are not used in the constitutive model, which instead fits separate temperature functions.
**Claims affected.** A-04 to A-07, E-02.
**What would close it.** Loss-tangent master curve and tabulated shift factors.

## Topic 3: DIC and localization statistics
**What the paper does.** Incremental ALDIC; pooled increments from four frames of one test per condition (Sec. 3.2).
**What standard practice requires.** A noise floor and replicates (P-7, P-2).
**Assessment.** Gap. Points within one specimen are not independent replicates: 2.6 x 10^4 values describe one specimen. No noise floor is given, so tails and temperature differences in the images cannot be separated from measurement error.
**Claims affected.** B-03 to B-07.
**What would close it.** Static-image noise tests at each temperature; three specimens per condition; a scalar metric with scatter.

## Topic 4: Calibration and validation of the model
**What the paper does.** Shape parameters from one slow test; G_neq, G_back, m and G_eq adjusted by hand at each temperature, then fitted with temperature functions (Sec. 4.3, App. A).
**What standard practice requires.** Held-out data and error measures (P-11) [C-001] [C-002].
**Assessment.** Gap. Every condition in Fig. 14 is a calibration condition; no error metric. The relaxation data give one partial held-out check, which is good practice, and it fails in densification (E-03). The paper states non-uniqueness of parameters.
**Claims affected.** E-03, E-06 to E-11.
**What would close it.** Leave-one-temperature-out prediction, residuals per regime, a non-cubic or indentation validation.

## Topic 5: Identifiability of temperature functions
**What the paper does.** Tanh-plus-linear forms for G_eq and m, exponentials for G_neq and G_back, four temperatures (Eqs. 4.5, 4.20, 4.22).
**What standard practice requires.** Parameters fixed by the data (P-12).
**Assessment.** Gap. Recomputed: at -20, 0, 28, 50 °C, m = 0.069, 0.091, 0.218, 0.301 for Delta_neq = 0.08 °C and the same to 0.0001 for 6 °C; G_eq = 60.6, 48.85, 28.2, 21.3 kPa for Delta_eq = 2.03 or 6 °C (to 0.04 kPa). The smoothed G_neq and G_back differ from the per-temperature symbols of Fig. A.16 by up to about 40 %.
**Claims affected.** E-04, E-05, E-07.
**What would close it.** Tests between 0 and 28 °C, or forms with fewer parameters tied to the measured shift factors.

## Topic 6: Availability and uncertainty
**What the paper does.** Data on request after publication; no code; no uncertainties on moduli, Poisson ratio or density.
**What standard practice requires.** Deposited data and stated uncertainty (P-6, P-9).
**Assessment.** Gap, affecting reproducibility more than any conclusion.
**Claims affected.** E-09.
**What would close it.** A data deposit with curves and images, and the integration code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | calibration and tolerances | not enough detail to tell | Topic 1 |
| P-2 | replicates | departs | Topics 1, 3; B-05 |
| P-3 | alternative mechanisms | departs | B-02, B-06, C-05 |
| P-4 | text against figures | departs | C-03, D-01, A-03 |
| P-5 | conclusions against results | departs | E-07 to E-09 |
| P-6 | uncertainties and processing | departs | Topic 6 |
| P-7 | DIC noise floor | departs | Topic 3 |
| P-8 | matching map scales | departs | B-01 |
| P-9 | curves shown, data available | complies for curves; data on request | Topic 6; C-02 |
| P-10 | TTS overlap | not enough detail to tell | Topic 2 |
| P-11 | held-out validation | departs | Topic 4 |
| P-12 | identifiable temperature functions | departs | Topic 5 |
| P-13 | prior work | complies, with one vague statement | F-01, F-02 |

## Effect on verdicts
No verdict changed.
