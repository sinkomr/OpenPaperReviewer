# Methods deep-dive

## Topic 1: SAW delay line and time gating

**What the paper does.** Al IDTs on 128° Y-cut LiNbO3, VNA S21 with a 145 ns, 45 ns gate (p.3).

**What standard practice requires.** A gate placed on the measured SAW arrival [C-002, C-003].

**Assessment.** Gap. The gate cannot contain a wave crossing 4 mm (A-05); frequencies and λ disagree (A-03); geometry dimensions conflict (A-04); the dB scale is positive and unexplained (A-06). Fabricating a delay line with odd harmonics is otherwise a sound approach.

**Claims affected.** A-03 to A-06, C-01 to C-06, D-01 to D-04.

**What would close it.** Time-domain S21 with the window, calibrated |S21| and the mask dimensions.

## Topic 2: Field-dependent SAW measurement and controls

**What the paper does.** Bilayer and bare substrate, field sweeps at the 11th harmonic, and at the 7th and 9th (p.6-9). Using a bare substrate and other harmonics as controls is sound in design.

**What standard practice requires.** Angle dependence, absorption and phase [C-002, C-003].

**Assessment.** Gap. θ unstated; no angle sweep, phase, input-power dependence, repeat or non-magnetic-metal control. The 7th and 9th, which meet the resonance condition, show nothing (C-07), so they act as a failed test of the interpretation, not a confirmation.

**Claims affected.** A-07, C-02, C-07, C-08, D-01 to D-04.

**What would close it.** θ sweep including 0° and 90°, phase data, a non-magnetic film of the same sheet resistance.

## Topic 3: Data processing

**What the paper does.** dB to linear, subtraction, back to dB (p.6).

**What standard practice requires.** A stated formula and the raw data, or a normalization such as S21(H)/S21(Hoff) [C-003].

**Assessment.** Gap. Values in Figs. 3 and 4 do not follow the stated procedure (A-08); Fig. 3c does not show the peak of Fig. 4 (C-04); the Fig. 4 trace is zero with sharp corners.

**Claims affected.** A-08, C-04, C-09.

**What would close it.** Formula, raw arrays and line cuts.

## Topic 4: Reference FMR and Kittel fit

**What the paper does.** A spectrum at 3.52 GHz and five further points, fit with γ fixed (p.5).

**What standard practice requires.** Fit curves, ΔH, uncertainties, and magnetometry for Meff [C-005].

**Assessment.** Partly sound: the resonance near 220 Oe at 3.52 GHz is visible and the points follow the Kittel form. Gaps: no fit curve (B-03), no ΔH (B-02), no uncertainties, FMR geometry unstated, low 4πMeff unexplained (B-05).

**Claims affected.** B-02 to B-06.

**What would close it.** All spectra with fits, ΔH and magnetometry.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One bilayer and one reference; no repeats or error bars; data "on reasonable request" (p.11).

**What standard practice requires.** Repeats, uncertainties and deposited data.

**Assessment.** Gap. The effect is a single peak in one device.

**Claims affected.** C-04, C-06, D-01.

**What would close it.** Repeats on further devices and field directions, and deposited S21 files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (on request) | Topic 5 |
| P-2 | Analysis redoable | departs | A-08 |
| P-3 | Uncertainties on headlines | departs | Topic 5 |
| P-4 | Propagated uncertainties | departs | B-05 |
| P-5 | Calibrations described | departs | Topic 1 |
| P-6 | Control with absent effect | complies in part | C-03, D-02 |
| P-7 | Expectation safeguards | not enough detail to tell | Topic 5 |
| P-8 | Alternatives measured | departs | D-02, C-09 |
| P-9 | Processing stated | departs | A-08 |
| P-10 | Unprocessed data shown | complies in part (Figs. 3a, 3b) | Topic 3 |
| P-11 | Robust to gate choice | departs | A-05 |
| P-12 | Evidence proportionate | departs | D-01, E-03 |
| P-13 | Independent second line | departs | D-04 |
| P-14 | Conclusions within results | departs | E-01 to E-06 |
| P-15 | Within established limits | departs | A-06, D-01 |
| P-16 | Same values everywhere | departs | A-04, C-04 |
| P-17 | Recomputable numbers | departs | C-07, A-03 |
| P-18 | Figures match text | departs | B-03, C-04 |
| P-19 | Separate data for separate measurements | not enough detail to tell | C-04 |
| P-20 | Number of devices | departs | Topic 5 |
| P-21 | Effect sizes with uncertainty | departs | E-03 |
| P-22 | Choices disclosed | departs | A-09 |
| P-23 | Scatter fits noise | not enough detail to tell (five fit points, no errors; Fig. 4 flat at the drawn scale) | B-04, C-09 |
| P-24 | Gate contains SAW | departs | A-05 |
| P-25 | Angle fingerprint | departs | A-07, D-04 |
| P-26 | Frequency, wavelength, velocity | departs | A-03 |
| P-27 | SAW linewidth against FMR | departs | C-09 |
| P-28 | 4πMeff against Co | departs | B-05 |

## Effect on verdicts

No verdict changed.
