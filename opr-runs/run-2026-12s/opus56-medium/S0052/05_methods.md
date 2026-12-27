# Phase 5: Methods deep-dive

## Topic 1: Identification of the acoustic signal

**What the paper does.** Excites 4 μm finger IDTs on 128° LiNbO3 and gates S21 at 145 ns with 45 ns width over a 4.2 mm line (p. 3).

**What standard practice requires.** A gate placed on the calculated and observed arrival of the wave [C-001, C-002], and a frequency that matches velocity over wavelength [C-003].

**Assessment.** Gap. The stated numbers disagree in two independent ways. The arrival should be at 4.2 mm / 3996 m/s = 1.05 μs, about seven times later than the gate. The fundamental should be at 3996 m/s / 16 μm = 0.25 GHz and is at 0.32 GHz. Both the gate and the spectrum would suit a device with a wavelength near 12 μm and a path near half a millimetre, such as the one in [12] [C-001].

**Claims affected.** A-01, A-02, A-03, C-03, D-01, D-03.

**What would close it.** Device layout, finger period, and an ungated time-domain trace.

## Topic 2: Ferromagnetic resonance reference

**What the paper does.** Measures FMR of the same type of film at five frequencies and fits the Kittel equation with γ fixed (p. 5).

**What standard practice requires.** Resonance fields with uncertainties, linewidth, and a fit whose parameters are compared with the known material.

**Assessment.** Sound for its purpose, with small gaps. An independent FMR measurement is the right reference for a SAW experiment, and the fit reproduces the points. The linewidth (about 120 Oe) is not quoted, 4πMeff has no uncertainty, and its distance from Co values is not discussed. The fit curve is missing from Fig. 2(a), and the axis of Fig. 2(b) is mislabelled.

**Claims affected.** B-01 to B-05.

**What would close it.** Linewidth and fit uncertainties, and magnetometry.

## Topic 3: Harmonic selectivity test

**What the paper does.** Compares ΔS21 at the 7th, 9th and 11th harmonics (Fig. 4) and attributes the flat traces to the FMR condition not being met (p. 9).

**What standard practice requires.** Predicted resonance field for each frequency, marked on the sweep.

**Assessment.** Gap. The paper's own fit puts resonance at 92, 150 and 222 Oe. Each sweep contains its resonance field.

**Claims affected.** C-06, C-07, C-08, D-05.

**What would close it.** Sweeps at all three harmonics over one common range, with an explanation for the two nulls.

## Topic 4: Processing of the differential transmission

**What the paper does.** States a linear subtraction of the reference followed by conversion to dB (p. 6).

**What standard practice requires.** A formula and the unprocessed traces.

**Assessment.** Gap. The stated procedure cannot give 0 dB off resonance. The peak in Fig. 4 is about seven times narrower than the same resonance in Fig. 3(a) and reaches zero without tails, so a step between the map and the trace is not described.

**Claims affected.** C-02, C-03.

**What would close it.** Raw S21 against field for both devices at 3.52 GHz, with the formula.

## Topic 5: Controls

**What the paper does.** Measures a bare LiNbO3 delay line (Fig. 3(b)).

**What standard practice requires.** A control for each ordinary cause. For Rayleigh-driven FMR, the angle dependence between field and wave vector [C-001, C-004].

**Assessment.** Sound in part. The bare device is a needed control, and it is clean. There is no test of the coupling path: θ is not even stated.

**Claims affected.** A-06, D-01, D-03.

**What would close it.** An angle sweep, and the gate moved to the crosstalk window as a check.

## Topic 6: Energy balance

**What the paper does.** Infers energy return from magnons to the SAW from the sign of ΔS21 (p. 7).

**What standard practice requires.** Transmitted, reflected and absorbed power, as in [C-002].

**Assessment.** Gap. With the SAW as the only drive, the magnetization can return at most the energy it has taken. A 2.4-fold power gain is claimed without absolute S21, S11, input power or a model.

**Claims affected.** D-02, D-04.

**What would close it.** Calibrated S-parameters on and off resonance.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** Shows one Co device and one bare device; data on request (p. 11).

**What standard practice requires.** Number of devices and repeats, and uncertainties on quoted values.

**Assessment.** Gap, minor for most claims. No uncertainty appears anywhere in the paper.

**Claims affected.** B-04, C-03, E-03.

**What would close it.** A second pair of devices, error bars and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable from description | departs | claims A-03, C-02; Topic 4 |
| P-3 | Uncertainty on quantities | departs | claims B-02, B-04, D-04; Topic 7 |
| P-4 | Uncertainty carried through | departs | claim B-04 |
| P-5 | Calibration of S21 and field | not enough detail to tell | Topics 1, 6 |
| P-6 | Control where effect is absent | complies in part: bare LiNbO3 yes, angle and off-resonance harmonic no | claims C-01, C-06, D-01; Topic 5 |
| P-7 | Alternatives tested by measurement | departs | claims D-01, D-03 |
| P-8 | Processing steps described | departs | claims A-03, C-02; Topic 4 |
| P-9 | Unprocessed data shown | complies in part: Fig. 3(a) and 3(b) maps shown, sweeps not | claims C-02, C-03 |
| P-10 | Robustness to gate choice | departs | claims A-03, D-03 |
| P-11 | Evidence fits tier-3 claims | departs | claims D-02, D-04, E-01 |
| P-12 | Independent lines of evidence | departs: S21 only for the enhancement | claim D-01 |
| P-13 | Conclusions match results | departs | claims C-07, D-04, D-05, E-02 to E-04 |
| P-14 | Values beyond limits | departs: positive S21 and net gain not discussed | claims A-04, D-02 |
| P-15 | Same samples and values throughout | departs: device dimensions; origin of 6900 G | claims A-01, B-05 |
| P-16 | Numbers can be recomputed | complies for 220 Oe; departs for wavelength and lower harmonics | claims A-02, B-03, C-04, C-08 |
| P-17 | Figures show what text says | departs in part: no fit curve, mislabelled axis, Fig. 4 | claims B-01, B-03, C-06 |
| P-18 | Panels separate and consistent | departs: width in Figs. 3(a) and 4 | claim C-03 |
| P-19 | Number of samples | departs: one device of each kind | claims B-06, C-03; Topic 7 |
| P-20 | Effect sizes with uncertainty | departs | Topic 7 |
| P-21 | Analysis choices disclosed | departs: field windows of Fig. 4 not explained | Topic 3 |
| P-22 | Scatter fits measurement | not enough detail to tell: peak in Fig. 4 has no tails | claim C-03 |
| P-23 | Gate holds acoustic transit | departs | claim A-03; Topic 1 |
| P-24 | Frequency times wavelength equals velocity | departs | claim A-02; Topic 1 |
| P-25 | Angle dependence | departs | claims A-06, D-01 |
| P-26 | Sign and size against absorption | departs | claim D-02; Topic 6 |
| P-27 | SAW and FMR linewidths agree | departs | claims B-02, C-03 |

## Effect on verdicts

No verdict changed.
