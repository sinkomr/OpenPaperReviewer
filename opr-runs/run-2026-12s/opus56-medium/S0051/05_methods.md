# Phase 5: Methods deep-dive

## Topic 1: Low-temperature magnetotransport of the pillars

**What the paper does.** R(H) with an in-plane field at 10 K and between 2 and 4 K, both sweep directions, and for some devices both current polarities (pp. 3-4, 9).

**What standard practice requires.** For a superconducting device with a finite resistance: the bias current, the measurement mode, and I-V curves, so that a change of critical current can be told from a change of barrier resistance [C-001].

**Assessment.** Gap. Sweeping both ways and reversing the current are the right tests and are done well. But the current is not given anywhere, no I-V curve is shown, and dependence on the size of the current is not tested. The central mechanism is a current-induced moment, so its current dependence is the first thing a reader needs.

**Claims affected.** C-06, C-10, D-01, D-10.

**What would close it.** I-V curves at 2 K in both magnetic states and polarities; R against current at zero field.

## Topic 2: The electrodes as part of the measured resistance

**What the paper does.** Treats the 2 K resistance as that of the Pt/Ni/Pt barrier. R(10 K) is 14.2 and 16.7 Ω for rough 20 nm devices and 5.4 Ω for the smooth one (Figs. 3, S2).

**What standard practice requires.** Show that the electrodes are fully superconducting at the measuring current, or measure them separately.

**Assessment.** Gap. Smooth devices settle at about 0.07 Ω below 6 K. Two rough devices lose resistance down to about 3 K and level off near 0.4 Ω. The switching (0.41 Ω) exceeds the smooth barrier's total resistance about six times. That points to the electrodes, or to some other part that is superconducting in one state and resistive in the other. A more resistive rough barrier is the other possibility, but the main device falls to 0.02-0.03 Ω in one state (Fig. 4a).

**Claims affected.** D-01, D-03, D-07.

**What would close it.** R(T) and I-V of an electrode-only track patterned from the same rough stack.

## Topic 3: Subtraction of the two sweep branches

**What the paper does.** Plots ΔR(H), the difference between branches (Figs. 4b, 4d, S2c, S2d). Raw R(H) is shown for one rough device at +I (Fig. 4a).

**What standard practice requires.** The unprocessed data next to the processed data for each headline result (C-PROCESSING 2).

**Assessment.** Sound for detecting hysteresis, and Fig. 4(a) lets the reader check one case. The gap is that the subtraction removes a 0.52 Ω field-odd slope that is larger than the switching and is not mentioned.

**Claims affected.** D-01.

**What would close it.** Raw R(H) for every rough device and polarity, and an account of the slope.

## Topic 4: Controls

**What the paper does.** Compares rough and smooth stacks with the same nominal layers.

**What standard practice requires.** Change one ingredient at a time. For spin-orbit effects, replace Pt with Cu [C-005]; for stray-field effects, put an insulator between superconductor and ferromagnet [C-001].

**Assessment.** Gap. The rough/smooth pair is a useful comparison, but it changes the Nb, the interfaces and the Ni together.

**Claims affected.** A-02, B-06, D-03, D-07, D-11.

**What would close it.** Rough stacks with Cu in place of Pt, and with no Ni.

## Topic 5: Characterization of roughness and magnetism

**What the paper does.** AFM of single 80 nm Nb films; SEM of the milled faces; in-plane M(H) at 10 K (p. 3, Fig. 2).

**What standard practice requires.** Roughness of the buried interfaces (for example X-ray reflectivity or cross-section TEM) and both field orientations for a claim about canted moments.

**Assessment.** The growth contrast is real and visible in three ways: AFM, SEM and M(H). The gap is in what is drawn from it. The low-pressure RMS value does not fit its image (B-02), and no out-of-plane measurement supports canting (B-03).

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Out-of-plane M(H), reflectivity, and the AFM data.

## Topic 6: Replication and reporting of samples

**What the paper does.** Shows three smooth and three rough devices.

**What standard practice requires.** The number made, measured and showing the effect (C-STATISTICS 1, 3).

**Assessment.** Gap, but modest: the effect repeats in three devices. Counts are missing, and layer thicknesses disagree (Nb 160 nm on pp. 2 and 6, 120 nm in the Fig. 3 caption; Ni 15-40 nm in Methods, 20-40 nm in the data).

**Claims affected.** C-01, C-04, C-08.

**What would close it.** A table of all devices with layers, R(10 K), R(2 K), current and ΔR.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | no repository; p. 6 |
| P-2 | Analysis repeatable | not enough detail to tell | claim B-04; Topic 1 |
| P-3 | Same samples and values throughout | departs | Topic 6 |
| P-4 | Derived numbers recomputable | departs | claims B-02, C-05 |
| P-5 | Figures match the text | departs | claims B-04, C-09; Fig. 3 caption letters |
| P-6 | Separate panels, separate data | complies | the orange 2 K curve of Fig. 4(d) repeats Fig. 4(b), as the shared device and temperature imply; other panels differ in scatter |
| P-7 | Control where effect is absent | complies | claim C-02; limits in Topic 4 |
| P-8 | Protection against expectation | not enough detail to tell | not mentioned; unusual in this field |
| P-9 | Alternatives tested | departs | claims A-02, C-06, D-01, D-05 |
| P-10 | Evidence matches tier-3 claims | departs | claims D-01, D-02, D-03 |
| P-11 | Independent lines of evidence | departs | claim D-01: magnetoresistance only |
| P-12 | Conclusions match results | departs | claims D-11, E-01 |
| P-13 | Values beyond physical limits | departs | claims B-02, D-01 |
| P-14 | Processing described | complies | ΔR defined on p. 4 |
| P-15 | Unprocessed data shown | departs | Topic 3: one device only |
| P-16 | Robust to processing | complies | steps visible in raw data, claim C-03 |
| P-17 | Number of devices stated | departs | Topic 6 |
| P-18 | Conclusions rest on effect sizes | complies | claims C-03, C-04 |
| P-19 | Selection disclosed | not enough detail to tell | claim C-08 |
| P-20 | Scatter fits the measurement | complies | claims B-08, C-02 |
| P-21 | Uncertainty on each quantity | departs | only Tc carries bars; claims B-04, C-04 |
| P-22 | Uncertainty carried through | departs | claim C-05 |
| P-23 | Calibration described | not enough detail to tell | thickness by exposure time only, p. 6 |
| P-24 | Bias current and I-V curves | departs | Topic 1 |
| P-25 | Nonreciprocal critical current excluded | departs | claim D-01 |
| P-26 | Field alignment and direction | departs | claims D-01, D-02 |
| P-27 | Light-metal substitution | departs | Topic 4 |
| P-28 | Magnetic state varied within a sample | departs | claim A-02 |

## Effect on verdicts

No verdict changed.
