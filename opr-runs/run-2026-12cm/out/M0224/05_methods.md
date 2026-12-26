# Methods deep-dive

## Topic 1: compression testing and modulus extraction

**What the paper does.** 5 mm cyclic compression, linear fit to nominal stress-strain, "adapted from ISO 13314" (p.19).

**What standard practice requires.** Strain from the stated gauge height, a stated fit window, and E = kL/A consistency. ISO 13314 and 7743 were not opened.

**Assessment.** Gap: the strain axis is about twice 5 mm/76 mm (B-02), k is defined by an unreachable 25 % strain (A-01), and no fit window is given. The beta, gamma and cube loops are J-shaped, so E depends strongly on the window. Stress agrees with force over area, and loops are shown for every time point, which is sound.

**Claims affected.** A-01, B-01, B-02, C-04, D-02.

**What would close it.** Raw force-displacement files, specimen height used, fit window, replicate loadings.

## Topic 2: mass, density and water

**What the paper does.** Weighs each specimen; divides by 93.51 cm^3 (Tables S1-S3); daily misting in bags.

**What standard practice requires.** Dry mass or moisture content when stiffness of a hygroscopic filler is followed, since drying stiffens lignocellulosics [C-002].

**Assessment.** Weighing and tables are clear and complete (sound). Gap: no water content (C-02, C-03).

**Claims affected.** B-05, B-06, C-02, C-03, G-04.

**What would close it.** Companion specimens dried to constant mass at each day; mass-stiffness curve for killed specimens at controlled humidity.

## Topic 3: controls and replication

**What the paper does.** Uncolonized lattices, one killed alpha, one killed gamma, one conductive-silicone gamma; n = 1 per geometry (stated, p.18).

**What standard practice requires.** A same-age comparison in which each claimed effect should be absent.

**Assessment.** Sound: including a killed control and a nonliving conductive control. Gap: none for healing, dormancy or wireless detection; the same beta specimen carries growth, two damage events, dormancy and revival in sequence, so history and effect cannot be separated.

**Claims affected.** E-02, E-03, E-06, E-07, G-01, G-06.

**What would close it.** Replicate living specimens with damaged/undamaged and fed/dormant arms.

## Topic 4: electrical measurement

**What the paper does.** NI 9220 (1 Gohm), loads 10 Mohm to 1 Gohm, "filtered" peak-to-peak voltage, copper pins in wet inoculum (pp.13, 19).

**What standard practice requires.** Voltage, current and transferred charge; average power from the waveform [C-004]; raw traces.

**Assessment.** Gap: no current or charge; filter unspecified; load sweep and waveform do not follow from the stated picofarad source model (F-02).

**Claims affected.** F-01 to F-07.

**What would close it.** Electrometer measurements of I_sc and Q_sc, frequency sweep, static hold, lead reversal, motionless-lattice baseline.

## Topic 5: wireless signal processing

**What the paper does.** Artifact-phase grouping, 0.5 Hz band filter, recombination synchronized to the wired reference (p.19).

**What standard practice requires.** Detection without the transmitter's reference, and a processed null.

**Assessment.** Gap: no null; processing not specified enough to repeat. Sound: artifacts and the noise-limited 20 cm point are disclosed.

**Claims affected.** G-01, G-02.

**What would close it.** Raw receiver traces, code, and null runs.

## Topic 6: modelling

**What the paper does.** Timoshenko beam model (pp.20-22) and gap-based V-Q-x model (pp.22-24).

**What standard practice requires.** All parameters listed; predictions that follow from them.

**Assessment.** Beam algebra is correct (D-01). Gap: plotted theory moduli are incompatible with Eqs. (13)-(14) and the cube data (D-02); the voltage model has fitted amplitude and baseline and its printed values do not give the plotted peak (F-08).

**Claims affected.** D-02, F-08.

**What would close it.** Code and parameter table.

## Topic 7: data availability and consistency

**What the paper does.** States all data are in the paper and supplement; Videos S1-S3 are not available.

**What standard practice requires.** Raw data and code for processed results.

**Assessment.** Gap: no raw data or code. Sound: tables of weight, density and modulus allow recomputation. Small disagreements in density change, coefficients, dormancy change and the listing abstract.

**Claims affected.** B-08, B-09, B-11.

**What would close it.** Deposit of raw data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | A-01, D-02, G-01 |
| P-3 | Uncertainties on headline values | departs | B-01, F-03 |
| P-4 | Uncertainty propagation | departs | B-08, E-03 |
| P-5 | Instruments and calibration | not enough detail to tell | Topic 1 |
| P-6 | Null controls | departs | Topic 3 |
| P-7 | Blinded scoring | not enough detail to tell | B-11, E-04 |
| P-8 | Alternatives measured | departs | C-03, F-02 |
| P-9 | Processing described, raw shown | departs | Topics 4, 5 |
| P-10 | Robust to processing | not enough detail to tell | G-01 |
| P-11 | Evidence matches claim size | departs | B-06 |
| P-12 | Independent lines | departs | E-02, F-01 |
| P-13 | Conclusions match results | departs | F-05, G-01 |
| P-14 | Consistent values | departs | B-08, B-09 |
| P-15 | Numbers recompute | departs | D-02, F-08, B-02 |
| P-16 | Figures match text | departs | B-11, F-05, G-05 |
| P-17 | Separate data in separate panels | not enough detail to tell | loops compared by eye only |
| P-18 | Number of independent samples | complies | stated n = 1, p.18 |
| P-19 | Scatter fits noise | departs | F-07 |
| P-20 | Strain and stiffness consistent | departs | B-02 |
| P-21 | Water separated from growth | departs | Topic 2 |
| P-22 | Healing against undamaged twin | departs | E-02 |
| P-23 | TENG power and impedance | departs | F-02, F-04 |
| P-24 | Wireless null without reference | departs | G-01 |

## Effect on verdicts

No verdict changed.
