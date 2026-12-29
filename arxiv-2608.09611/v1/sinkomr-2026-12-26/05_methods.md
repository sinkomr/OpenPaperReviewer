# Phase 5: Methods

## Topic 1: thin-film transport and what defines Bc and Tc

**What the paper does.** Four-terminal field sweeps at fixed temperatures on two films (Fig. 1).

**What standard practice requires.** A stated criterion and, for Tc, a zero-field R(T); Li et al. use R = 0.5 Rn [C-002].

**Assessment.** The sweeps are clean, temperature dependence is shown, and raw data are public. Gaps: no criterion, no R(T), probe current misstated (10 and 100 nA, not 1 nA; 17 Hz, not 7.777 Hz, for the 84–540 mK sweeps) [C-001], and the headline film is not the device-chip film.

**Claims affected.** B-01, B-02, B-04, B-05, B-06.

**What would close it.** R(T) on the device-chip film and one stated criterion.

## Topic 2: data processing

**What the paper does.** Plots derived resistances and colour maps.

**What standard practice requires.** Each step stated.

**Assessment.** Gap in the text, partly closed by the public notebooks [C-001]: Fig. 1b is smoothed (Savitzky–Golay, 13 points, order 3), high-temperature data are divided by 10 for amplifier gain and low-temperature data sign-inverted; in Fig. 3 each trace has its zero-bias voltage subtracted, field offsets of −0.7 and −0.8 mT are set by hand, switching current is the first of five points above 1 µV, and the SQUID fit is restricted to ±1.2 mT. None of these changes a conclusion. The titles of two temperature files are swapped relative to the plot labels (B-05).

**Claims affected.** B-05, D-04, D-08.

**What would close it.** A processing paragraph.

## Topic 3: Hall-bar characterisation

**What the paper does.** One mobility–density curve (Fig. 2b).

**What standard practice requires.** A same-wafer reference and percolation density, as in work from this materials platform [C-005].

**Assessment.** Gap. No temperature, geometry, extraction method or data; no reference device; quoted maximum exceeds plotted maximum.

**Claims affected.** C-01, C-03, E-07.

**What would close it.** Reference device, density versus gate, percolation fit, data deposit.

## Topic 4: cross-sectional microscopy

**What the paper does.** One HAADF image and EDX maps across junction 1.

**What standard practice requires.** Lattice-resolved images and line profiles at the interface claimed [C-003].

**Assessment.** The maps show the redistribution of the metals and an unbroken Si-free well layer. They do not resolve contact or crystal quality.

**Claims affected.** A-05, A-06.

**What would close it.** High-resolution STEM and quantitative line profiles in several sections.

## Topic 5: junction and SQUID measurements

**What the paper does.** Gate, field and SQUID maps (Fig. 3).

**What standard practice requires.** Gate settings, switching criterion and fit parameters stated; field tests of the induced state where field resilience is the point.

**Assessment.** Sound for showing proximity coupling; the gate dependence is a built-in control. Gaps: SQUID gate voltages absent; refitted fit amplitudes not stated; no data above about 15 mT.

**Claims affected.** D-01, D-07, D-08, E-07.

**What would close it.** State gates and free parameters; measure in field.

## Topic 6: sample number, uncertainty, availability

**What the paper does.** One device of each kind; no uncertainties.

**What standard practice requires.** Device count and uncertainties.

**Assessment.** Gap, acceptable for a proof of principle if stated. Data for Figs. 1 and 3 are public with code; others are not.

**Claims affected.** E-08, D-09, D-10.

**What would close it.** Uncertainties on Bc, Tc, µ, areas; deposit remaining data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs (partly) | E-08; Topic 6 |
| P-2 | Uncertainties stated | departs | Topic 6 |
| P-3 | Temperature and field calibration | departs | A-02; D-04 |
| P-4 | Control for each effect | departs | C-03 |
| P-5 | Alternatives tested | complies for D-01; departs for D-05 | D-01, D-05 |
| P-6 | Processing described | departs | Topic 2; B-01, D-08 |
| P-7 | Abstract matches results | departs | B-06, C-03, A-06 |
| P-8 | Consistent values and samples | departs | C-01, B-06 |
| P-9 | Number of devices | departs | Topic 6 |
| P-10 | Bc, Tc criterion and R(T) | departs | B-02, B-04, B-05 |
| P-11 | Bc, Tc on device wafer | departs | B-06 |
| P-12 | Mobility reference and percolation | departs | C-03 |
| P-13 | Interface imaging resolution | departs | A-05, A-06 |
| P-14 | Junction settings stated | departs (partly) | D-07; Topic 5 |
| P-15 | Induced state tested in field | departs | E-07 |

## Effect on verdicts

No verdict changed. (Phase 7 later changed D-08 and the severity of A-05; see 07_verification.md.)
