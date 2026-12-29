# Phase 5: Methods deep-dive

## Topic 1: What "one autonomous run" establishes

**What the paper does.** Shows one progression through eight stages on one tile (Fig. 1d, p. 3); states that fallbacks were not invoked and multi-tile validation is future work (p. 10-11).

**What standard practice requires.** Prior work reports repeated runs and a success rate (10 of 13) [C-001] or a continuous run over many transitions [C-002].

**Assessment.** Gap for any statement about reliability or unattended operation; sound as an existence demonstration.

**Claims affected.** A-01, A-03, C-05, D-04, G-02, G-03.

**What would close it.** Repeated cold-start runs over several tiles with successes, failures, fallbacks and wall time.

## Topic 2: Runtime accounting

**What the paper does.** Fig. 1d gives stage durations (0-6-7-22-23-25-45-50-70 min); text says "within 1 hour" (p. 3, p. 10).

**What standard practice requires.** A stated start and stop event and which steps were manual.

**Assessment.** "Within 1 hour" holds for the autonomous part (stages 1-7, 50 min); the 20 min last segment matches the manually launched optimiser (p. 9-10), which the Fig. 1d caption should say. The PSO timing "∼20 minutes" is not tied to a number of rounds.

**Claims affected.** G-01, E-02.

**What would close it.** Timestamped log.

## Topic 3: Comparability of the optimised and unoptimised qubit data

**What the paper does.** Fig. 4d compares Rabi traces; S6-S7 give fields, frequencies and rounds. Values:

| Data | Field (mT) | Drive frequency (MHz) | Rabi period (µs, read) |
|---|---|---|---|
| Fig. 4b resonances / 4d left (tune-up) | 30 along x (p. 4, not restated) | 175, 191 | 2.4, 3.1 |
| Fig. S7a top, rounds 1-4 | (5.18, 20.00, 0.00), \|B\| = 20.7 | 92.26 | 6.4 |
| Fig. S7a bottom / 4d right | (−19.80, 19.31, −0.82), \|B\| = 27.7 | 92.04, 106.44 | 2.9, 3.75 |

(\|B\| computed here: sqrt(5.18² + 20.00²) = 20.66; sqrt(19.80² + 19.31² + 0.82²) = 27.67. The frequency of the 4d-left traces is inferred from the caption's colour convention and Fig. 4b.)

**What standard practice requires.** Before/after comparisons at fixed conditions, with fitted decay time and visibility; field-orientation dependence of hole-qubit coherence is large [C-004].

**Assessment.** Gap: the Rabi-trace comparison confounds pulse optimisation with field. Within round five, at one field, the score itself rose from 0.642 to 0.917. The disclosure in the supplement is clear; the main text and the Fig. 4d caption do not carry it.

**Claims affected.** E-02, E-03.

**What would close it.** One optimisation at fixed field, with before and after traces.

## Topic 4: Physical consistency of frequencies

**What the paper does.** S-T0 oscillations (Fig. 3f) and Larmor resonances (Fig. 4b).

**What standard practice requires.** At one field and operating point, f(S-T0) = sqrt(J² + (f1 − f2)²) ≥ |f1 − f2| (two-spin Hamiltonian, neglecting spin-orbit corrections near the anticrossing).

**Assessment.** Calculation: f(S-T0) = 1/85 ns = 11.8 ± 0.3 MHz; |f1 − f2| = 16 ± 1 MHz. Gap: not reconciled. Possible reasons (not tested): g-factors that change with detuning between the pulse point and the drive point; different fields for Fig. 3 and Fig. 4. The scale of the Larmor frequencies itself is ordinary: g = h f/(µB B) = 175 MHz/(13.996 GHz/T × 0.030 T) = 0.42, and 0.45 for 191 MHz.

**Claims affected.** C-03.

**What would close it.** S-T0 and Larmor frequencies at one stated field and point, or the field sweep.

## Topic 5: Network benchmarking

**What the paper does.** Benchmarks on 200, 30 and 130 hand-labelled experimental images (S6); OOD threshold on 360 images (S2); training on simulation (S5).

**What standard practice requires.** Test data independent of threshold selection, origin and labelling stated (unverified judgement).

**Assessment.** Sound in using experimental images and reporting errors in pixels and mV; gaps in origin of images, threshold chosen on the test set (triple points), and counts that do not reconcile.

**Claims affected.** F-02, F-03, F-04.

**What would close it.** State the devices and tiles of the images; fix thresholds on a separate set.

## Topic 6: Run configuration, data and code

**What the paper does.** Tables S1-S3 list hyperparameters; data and code "upon publication" (p. 17).

**What standard practice requires.** The configuration of the shown run and the code, so that autonomy can be checked.

**Assessment.** Good level of detail in S1-S5; gaps: sensor bounds differ from Fig. 2a, screening-gate value and shots per point not given, no code yet. The physical pulse voltages of Fig. S7c (P2 near −155 to −170 mV) cannot be related to the tune-up's vP2 ≈ −247 mV (Fig. 3) from what is given.

**Claims affected.** A-04, A-03.

**What would close it.** Release code, configuration and logs; state the virtual-to-physical mapping.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | claims C-03, E-02; Topic 3 |
| P-3 | Controls for interpretations | complies | claims C-02, D-02 |
| P-4 | Processing described | not enough detail to tell (signal to probability) | claim D-01; Topic 6 |
| P-5 | Conclusions match results | departs | claims D-03, F-06, G-03 |
| P-6 | Internal consistency | departs | Topics 2-4; claims A-04, B-04 |
| P-7 | Before/after same conditions | departs | Topic 3 |
| P-8 | Number of runs and tiles | complies (stated: one) | Topic 1 |
| P-9 | Repeated runs and success rate | departs | claim G-03; Topic 1 |
| P-10 | Manual inputs listed | not enough detail to tell | claim A-04 |
| P-11 | Before/after metrics as numbers | departs | claim E-02 |
| P-12 | Independent benchmark data | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
