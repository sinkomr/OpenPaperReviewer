# Phase 5: Methods deep-dive

## Topic 1: SAW transmission with time gating, as used

**What the paper does.** S21 of the delay line is measured with a vector network analyzer and "A temporal gate centered at 145 ns with a width of 45 ns" (p. 3). No time-domain trace, VNA power, bandwidth, averaging or calibration is given. All S21 values are plotted on positive dB scales (Figs. 1(b), 3).

**What standard practice requires.** The gate is placed on the first acoustic transit, at t = L/v, so that electromagnetic feedthrough near t = 0 and the triple transit at 3L/v are removed [C-001], [C-002]. The delay follows from the geometry: the paper's reference [12] uses this same gate for a 438 μm line at 3912 m/s (transit 112 ns) [C-003]; in a millimetre-scale line the acoustic pulse arrives at 0.7 μs [C-004].

**Assessment.** Gap. For the stated 4.2 mm line the transit is 820 ns (with the 5120 m/s implied by the paper's own f0 and λ) to 1074 ns (with 3912 m/s), so a gate from 122.5 to 167.5 ns closes before the acoustic signal arrives. Either the gate or the device is not as described, and in both cases the reader cannot tell what the gated signal contains. Gating is the paper's only protection against electromagnetic feedthrough that involves the film.

**Claims affected.** A-05, C-07, E-01, E-03, E-07, and through them every interpretation of Figs. 3 and 4.

**What would close it.** The time-domain response of both devices with the gate drawn on it, on and off resonance, and the ungated spectra.

## Topic 2: Device description

**What the paper does.** It gives the IDT finger width and spacing (4 μm each), the wavelength (16 μm), the delay-line length (4.2 mm), the film size (4 × 4 mm²) and its separation from the IDTs (about 1 mm) on p. 3, and the transmission spectrum in Fig. 1(b). The field angle θ is defined but its value is not given.

**What standard practice requires.** One consistent description, in which the fundamental follows from the period and the substrate velocity [C-003], [C-002], and the field angle is stated, since the magnetoelastic drive depends on it and vanishes at 0° and 90° for the dominant strain [C-001].

**Assessment.** Gap. Three inconsistencies: the fundamental in Fig. 1(b), 0.320 ± 0.015 GHz, needs 5120 m/s at λ = 16 μm, against about 3900 m/s for a Rayleigh wave on this cut, and matches λ = 12 μm (A-03); a 4 mm film cannot be 1 mm from each IDT in a 4.2 mm line (A-04); the gate does not match the line (Topic 1). Two of the mismatched values, the gate and the 0.32 GHz fundamental, are the values reported in the paper's reference [12] for a 438 μm line with λ = 12 μm [C-003]. The review records the coincidence and draws no inference from it beyond this: the reader cannot be sure that the settings described are those of the device measured.

**Claims affected.** A-03, A-04, A-05, A-06.

**What would close it.** A dimensioned micrograph of the device, the measured delay, and the value of θ.

## Topic 3: Controls

**What the paper does.** Two controls: a bare LiNbO3 delay line (Fig. 3(b)), and the 7th and 9th harmonics of the bilayer (Fig. 4).

**What standard practice requires.** A comparison in which the effect should be absent for each alternative explanation (C-CONTROLS). In this field the standard discriminating test is the dependence on the in-plane field angle, a "fingerprint to distinguish acoustically driven FMR from conventional FMR" [C-001], used the same way in [C-003]; and harmonics are compared at their own resonance fields [C-001], [C-003].

**Assessment.** Partly sound, with gaps. The bare line is a real control and does what it can: it shows that the substrate and set-up alone give no field dependence (C-03, C-04). It cannot test anything that involves the film (C-07). The harmonic control fails on two counts: the paper's Kittel relation puts the 7th and 9th harmonics in resonance at 91.5 and 150.1 Oe, inside the ranges plotted for them, so they are not off-resonant controls (D-04); and each harmonic is plotted over a different field range, so no other harmonic is shown at the field of the peak (D-07). There is no angle dependence, no non-magnetic film and no phase data.

**Claims affected.** C-07, D-04, D-05, D-06, D-07, E-01, E-02, E-03.

**What would close it.** All harmonics over the same field range; the angle dependence at the 11th harmonic; S21 phase.

## Topic 4: Data processing

**What the paper does.** Gating (Topic 1); an unstated normalization that puts the S21 baseline at 0 dB and the peaks at up to +16 dB; conversion to linear units, subtraction of the bare-line data, and conversion back to dB "exclusively for visualization purposes" (p. 6). Results are shown as perspective surfaces (Fig. 3) and three line traces (Fig. 4).

**What standard practice requires.** Each step with its formula and parameters, and raw data beside processed data (C-PROCESSING). The cited work normalizes each device to its own off-resonance field, "S21(µ0H)/S21(µ0Hoff)" [C-002], which needs no second device.

**Assessment.** Gap. The plotted ΔS21 has a baseline at 0.00 ± 0.09 dB, which a difference of two equal linear transmissions cannot give; it behaves as a ratio (C-05). The normalization of S21 is not stated. No raw trace of either device against field is shown, and the three views of the result (Figs. 3(a) minus 3(b), 3(c), and 4) do not agree on its width (C-06). Subtracting a second device adds its device-to-device differences to the signal; the usual self-normalization would not.

**Claims affected.** A-06, C-05, C-06, D-03.

**What would close it.** The formula for ΔS21; S21 against field in dB for each device at fixed frequency; the same data normalized to an off-resonance field of the same device.

## Topic 5: Conventional FMR and the Kittel fit

**What the paper does.** Broadband FMR on the Co film at five frequencies from 3.5 to 8 GHz; resonance fields from a Lorentzian fit; a one-parameter Kittel fit with γ fixed at 2.8 GHz/kOe (pp. 4-5, Fig. 2). It states that a damping analysis is outside its scope.

**What standard practice requires.** Fitted parameters with uncertainties, the fit shown on the data, and data covering the range where the fit is used (P-28; this benchmark is the review's unverified judgement, with no source opened for it).

**Assessment.** Sound for the use made of it at 3.52 GHz, with gaps elsewhere. The five points follow the relation within 2.5% in frequency (B-03), and a data point sits at 220 Oe and 3.5 GHz, exactly where the SAW comparison is made, so that comparison needs no extrapolation. The gaps: no uncertainty on 4πMeff (the points give 6.7 ± 0.2 kG, B-04); no stated linewidth and no fit curve in Fig. 2(a) despite the caption (B-02); a mislabelled axis in Fig. 2(b); no data below 3.5 GHz, although the relation is then applied to harmonics at 2.24 and 2.88 GHz; and no statement of whether the FMR film is the device film.

**Claims affected.** B-02, B-04, D-04.

**What would close it.** The fit with uncertainties, the linewidth, and FMR at the lower harmonic frequencies.

## Topic 6: Consistency between the FMR and SAW measurements

**What the paper does.** It compares the field of the SAW feature with the Kittel field (Figs. 3(a), 4).

**What standard practice requires.** Agreement in position at several frequencies and a width at least that of the FMR line: the paper's reference [12] finds the SAW-driven line about 1.7 times wider than the waveguide-FMR line [C-003]; in a Co/Pt film the resonance field and linewidth of the acoustic absorption and of the spin-pumping signal coincide [C-004].

**Assessment.** Gap. Position agrees at one frequency (220.5 ± 1 Oe against 221.9 Oe). Width is not settled: it is 10 ± 1.5 Oe in Fig. 4, a factor of twelve below the 120 ± 15 Oe of Fig. 2(a), and about 75 Oe (50 to 100 Oe) in Fig. 3(a), of the order of the FMR line (C-06; the Fig. 3(a) reading was corrected in Phase 7). Across the 17 Oe base of the Fig. 4 peak the film's FMR absorption changes by about 2%. If Fig. 4 gives the true width, the two techniques do not describe one resonance of one film, or the SAW feature is not governed by that resonance; if Fig. 3(a) does, the width is compatible with the FMR line and Fig. 4 does not show the measured dependence. The sign is also opposite to the absorption reported in the cited work [C-001], [C-002], [C-004], though transmission peaks have been reported in some devices [C-003].

**Claims affected.** C-02, D-03, D-06, E-02, E-07.

**What would close it.** The SAW feature at more than one frequency, with its width compared to the FMR linewidth at each.

## Topic 7: Replication, uncertainty and the energy balance

**What the paper does.** One bilayer and one bare line. No repeated sweep, sweep direction, error bar or uncertainty appears anywhere. No absolute power, reflection coefficient or absorbed power is reported.

**What standard practice requires.** The number of devices and repeats stated, uncertainties on reported quantities (C-STATISTICS, C-UNCERTAINTY), and, for a claim about energy transfer, a power balance: the cited work determines the SAW power from S11 and computes the absorbed power, and ties the two by energy conservation [C-002].

**Assessment.** Gap. The central result is a single trace from a single device. The claims about energy transfer and efficiency (E-04, E-05, E-06, F-06) have no measured power behind them, and the paper names no energy source for the magnetization other than the acoustic wave whose power is said to increase.

**Claims affected.** C-06, D-03, E-04, E-05, E-06, F-06.

**What would close it.** Repeat sweeps on more than one device; calibrated |S21| and |S11| for both devices on and off resonance.

## Topic 8: Availability

**What the paper does.** "Data will be made available on reasonable request." (p. 11). No supplementary material, repository or code.

**What standard practice requires.** The data behind the main results in a repository with an identifier, or a stated reason why not (C-AVAILABILITY).

**Assessment.** Gap. The open questions above could be settled quickly from the raw S21 files (ungated, both devices, all fields); they are not available to a reader.

**Claims affected.** None directly.

**What would close it.** Deposit of the raw VNA data and the processing script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described well enough to repeat | departs | C-05; Topic 4 |
| P-3 | Uncertainty on each quantity | departs | B-02, B-04, D-03; Topics 5, 7 |
| P-4 | Uncertainty carried into comparisons | departs | C-02; Topic 6 |
| P-5 | Calibration and reference level | not enough detail to tell | A-06; Topic 1 |
| P-6 | Control where effect should be absent | departs | complies for the bare line (C-03, C-04); departs for the harmonics (D-04, D-07); Topic 3 |
| P-7 | Alternatives tested by measurement | departs | C-07, E-03, E-07; Topic 3 |
| P-8 | Processing steps and parameters | departs | A-05, C-05; Topics 1, 4 |
| P-9 | Raw data beside processed data | departs | C-06; Topic 4 |
| P-10 | Robustness to gate and normalization | not enough detail to tell | A-05, C-07; Topic 1 |
| P-11 | Evidence strength for tier-3 claims | departs | E-02, E-03, E-04, E-05, E-06 |
| P-12 | Independent lines of evidence | departs | E-01; Topic 3 |
| P-13 | Abstract and conclusion match results | departs | D-05, D-06, E-05, E-06, F-01, F-06 |
| P-14 | Values beyond established limits | departs | A-06, E-04; Topic 7 |
| P-15 | Same lengths and settings everywhere | departs | A-03, A-04, A-05; Topic 2 |
| P-16 | Numbers recomputable | departs | A-03, A-05, D-04; the Kittel fit does recompute (B-03) |
| P-17 | Figures show what the text says | departs | B-02, C-06; Fig. 2(a) caption, Fig. 2(b) axis |
| P-18 | Separate presentations mutually consistent | departs | C-06, D-03; Topic 4 |
| P-19 | Number of devices and repeats | departs | D-03; Topic 7 |
| P-20 | Selection choices disclosed | departs | D-05, D-07; Topic 3 |
| P-21 | Scatter fits the measurement | not enough detail to tell | D-03; Topic 4 |
| P-22 | Harmonics follow f0 = v/λ | departs | A-03; Topic 2 |
| P-23 | Gate contains the acoustic transit | departs | A-05; Topic 1 |
| P-24 | Sign and line shape of the resonance | departs | E-04; Topic 6 |
| P-25 | Field-angle dependence shown | departs | E-01, E-02; Topic 3 |
| P-26 | Acoustic width against FMR width | departs | C-02, D-03; Topic 6 |
| P-27 | Resonance at each harmonic's Kittel field | departs | D-04, D-05, D-06; Topic 3 |
| P-28 | FMR fit parameters and range | departs | B-04 (no uncertainties; no data below 3.5 GHz); the fit itself is sound (B-03); Topic 5 |

## Effect on verdicts

No verdict changed.
