# Phase 5: Methods deep-dive

## Topic 1: FBAR equivalent-circuit extraction

**What the paper does.** Fits |Z11| to an MBVD circuit; derives fs, fp, kt², Q from elements (§4.6, S5).

**What standard practice requires.** De-embedded complex impedance, C0 consistent with geometry, both resonances visible when kt² is large. This is unverified judgement based on the parallel-plate relation and circuit algebra.

**Assessment.** Gap. EB C0 is 27–35 pF against about 5 pF from geometry, NEB 1.3–5 pF. From the Fig. 5 magnitudes (|Z| ≈ 13 Ω and |S11| ≈ −4.7 dB off resonance) the EB background is nearly resistive, so the raw terminal behaviour, not only the fit, differs from a 5 pF capacitor in series with Rs; the NEB numbers (22 Ω, −6.4 dB) give about 5.5 pF. A missing series inductance of about 0.6 nH reproduces the EB |Z| with C0 = 5.3 pF and kt² = 2.2 % (hypothesis; because NEB devices of the same design show no such cancellation, the cause would have to be specific to EB devices). Fit R² near 99 % and the §2.7 check on minimum |S11| do not test this. Q and resonance peak frequency are robust.

**Claims affected.** C-04, D-01, D-02, D-03, E-01, E-04.

**What would close it.** Open/short de-embedding, complex fit over a wider span, released-device capacitance versus frequency.

## Topic 2: Antenna gain measurement

**What the paper does.** Probe-fed device, horn 24.1 cm away, gain by substitution (§4.5).

**What standard practice requires.** A non-magnetic control of the same design, far-field separation, and a check against the small-antenna bound, as in ref. 11 [C-001].

**Assessment.** Gap. No control, no field dependence, separation about two wavelengths, horn model and gain not given. Comparative measurements on one bench are a sound way to rank two device sets, and every one of the five widths shows the same ordering.

**Claims affected.** C-06, C-08, E-02.

**What would close it.** Al or Ta/Cu dummy stack with matched sheet resistance; S21 versus saturating field; far-field chamber.

## Topic 3: FMR and magnetometry

**What the paper does.** Broadband derivative FMR on unpatterned stacks with Kittel and linewidth fits; VSM.

**What standard practice requires.** Fit uncertainties and a common fit range.

**Assessment.** Sound for the existence and size of the shift and the field-direction asymmetry, which are clear. Gap: no uncertainties; NEB linewidth curved; nothing on released films.

**Claims affected.** A-05, A-06, A-07, C-03.

**What would close it.** Uncertainties, repeat films, device-level FMR.

## Topic 4: Domain imaging and stress

**What the paper does.** Wide-field Kerr imaging of released discs; curvature-based bilayer stress.

**What standard practice requires.** Stated number of devices; vector information for angles; a stress model that includes uniform stress.

**Assessment.** Partly sound: imaging released devices directly, with illumination corrected for bending, is well suited to the question, and the NEB result is consistent with the stress estimate. Gap: top layer only, angle not measured, neutral-axis arithmetic does not reproduce, canting inconsistent with the energy estimate.

**Claims affected.** B-01, B-04, B-05, B-06, B-07.

**What would close it.** Vector MOKE on several devices; macrospin or micromagnetic model; corrected S4.

## Topic 5: Sampling and statistics

**What the paper does.** 52 devices with clear resonance; Spearman and Mann–Whitney tests.

**What standard practice requires.** Unit of replication and exclusions stated.

**Assessment.** Sound tests and device counts per width. Gap: devices without clear resonance excluded, number fabricated given only as at least 5 per width; apparently one deposition per stack; error bars undefined.

**Claims affected.** D-04, C-06.

**What would close it.** Number fabricated and excluded per width; a second wafer per stack.

## Topic 6: Consistency and availability

**What the paper does.** Data on request; device-level fits not supplied.

**What standard practice requires.** Text matching figures; data accessible.

**Assessment.** Gap: §2.4 numbers disagree with Fig. 5 (S11, S21 difference, |Z| peaks, NEB dip frequency); H_EB differs between S1 and §2.1; FMR range given as 4–17 GHz (§4.2), 4–16 GHz (§2.1) while Fig. 1 shows data from about 3 GHz.

**Claims affected.** A-03, C-01, C-02.

**What would close it.** Corrected text; deposit S-parameter files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | complies | S4, S5 |
| P-3 | Uncertainties | departs | A-03, A-05, A-06 |
| P-4 | Calibrations described | not enough detail to tell | Topic 2 |
| P-5 | Control present | departs | C-06, E-05 |
| P-6 | Randomization, blinding | not enough detail to tell | Topic 5 |
| P-7 | Alternatives measured | departs | C-08, D-06, E-04 |
| P-8 | Processing described | complies | §4, S5 |
| P-9 | Raw data shown | departs | only two devices' spectra |
| P-10 | Fit robustness | departs | C-04, A-06 |
| P-11 | Tier-3 evidence | departs | D-01, E-01, C-06 |
| P-12 | Independent evidence | departs | B-04, B-07 |
| P-13 | Conclusions matched | departs | E-04, E-05, C-03 |
| P-14 | Limits exceeded | departs | D-01, C-06 |
| P-15 | Same values everywhere | departs | A-01, A-03, C-01 |
| P-16 | Recomputation | departs | B-01 |
| P-17 | Figures match text | departs | C-01, C-02, B-06 |
| P-18 | Distinct data in panels | complies | no repeated traces noticed |
| P-19 | Unit of replication | departs | Topic 5 |
| P-20 | Effect sizes, tests | complies | D-04, D-05 |
| P-21 | Exclusions disclosed | departs | Topic 5 |
| P-22 | Scatter plausible | complies | Figs. 6–8 |
| P-23 | C0 against geometry | departs | Topic 1 |
| P-24 | Non-magnetic control | departs | Topic 2 |
| P-25 | Chu bound | departs | C-06 |
| P-26 | Far field | not enough detail to tell | Topic 2 |
| P-27 | Released-film FMR | departs | C-03 |

## Effect on verdicts

No verdict changed.
