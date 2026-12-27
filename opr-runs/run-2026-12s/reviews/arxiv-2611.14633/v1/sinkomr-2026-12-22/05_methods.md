# Methods deep-dive

## Topic 1: QPC characterisation and interferometer conductance

**What the paper does.** Reads T_N, T_S from single-QPC traces (Fig 1F, S3).
**What standard practice requires.** Transmissions that reproduce the two-scatterer conductance in the interferometry configuration [C-005].
**Assessment.** Gap: G = 0.14–0.24 e²/h against an allowed 0.43–0.87.
**Claims affected.** A-05, D-05, D-06.
**What would close it.** In-situ calibration of each QPC at the working plunger and partner-QPC voltages.

## Topic 2: Field and gate periods, and the loop area

**What the paper does.** Areas from ΔB only, 2.5–3.5 periods per map.
**What standard practice requires.** Gate period and field period treated together, with area change from fringe counting consistent with ΔB [C-001].
**Assessment.** Sound: the sign of the slope identifies AB-type behaviour. Gap: 147 fringes counted against 40 predicted.
**Claims affected.** B-07, B-09, D-02, E-05, E-06.
**What would close it.** A(V_PG, B) from periods at several fields.

## Topic 3: Fourier visibility

**What the paper does.** FFT amplitude over mean G (p.6, S5); normalisation and window not stated.
**What standard practice requires.** A stated normalisation so that V can be compared with a model.
**Assessment.** Gap. Window visibilities (6.3, 6.0, 8.2 %) differ from per-fringe values (≈3.5, 5.2, 4.6 %) and the FFT values (≈3.0, 3.5, 5.8 %). Small cavity: 5.8 % (Fig 3D, 50 mK) against 3.1 % (Fig 4F, zero bias).
**Claims affected.** B-04, D-06, D-07.
**What would close it.** Definition, code, and repeated traces.

## Topic 4: Temperature fits

**What the paper does.** x/sinh x fits with one velocity.
**What standard practice requires.** Per-size fits and a test of T0 ∝ 1/L [C-001].
**Assessment.** Sound: the functional form is standard and the joint v reproduces (4.9×10⁴ m/s; refit in this run of points read from Fig 3D, ± 0.15 %). Gap: separate fits 5.5, 5.9, 4.3×10⁴ m/s; small-cavity residuals are systematic.
**Claims affected.** D-02, E-06.
**What would close it.** Per-cavity values with uncertainties and repeated sweeps.

## Topic 5: Finite bias

**What the paper does.** Divider f = 0.44 from zero-bias resistances; lobe envelope times exponential or Gaussian.
**What standard practice requires.** Resolved nodes and phase behaviour [C-003].
**Assessment.** Sound: a tilted checkerboard is seen. Gap: minima resolved mainly on the positive side, phase plotted modulo π, constant f although G depends on bias, a.c. excitation (50 µV applied; 22 µV rms across the device if f applies) not discussed as broadening.
**Claims affected.** E-02 to E-07, E-10.
**What would close it.** Unwrapped phase, V-dependent divider, excitation dependence.

## Topic 6: Electrostatic coupling estimate

**What the paper does.** Δ from two analytic capacitances (S3).
**What standard practice requires.** The same form, including nearby gates [C-001].
**Assessment.** Sound to order of magnitude; arithmetic reproduces. The 10 nm bottom gates are omitted and the area is uncertain; both leave Δ small.
**Claims affected.** C-01, C-02.
**What would close it.** Electrostatic simulation of the real geometry.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** One device; data and code on request.
**What standard practice requires.** Uncertainties on derived values and accessible data.
**Assessment.** Gap: no uncertainties on ΔB, L, L_φ, Δ, ΔV; no repeats; no control with one QPC open.
**Claims affected.** B-01, F-01.
**What would close it.** Public data, a second device or cool-down, one-QPC control.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code access | departs | Topic 7 |
| P-2 | Uncertainties on derived values | departs | Topic 7 |
| P-3 | Control without interference | departs | B-01; Topic 7 |
| P-4 | Processing steps stated | not enough detail to tell | Topic 3 |
| P-5 | Independent lines of evidence | complies | B-02 (slope, plunger, bias) |
| P-6 | Internal consistency of values | departs | A-04, B-09, E-06 |
| P-7 | Replication and scatter | departs | Topic 7; D-02 |
| P-8 | Conductance matches transmissions | departs | Topic 1; A-05 |
| P-9 | Slope, periods, area consistent | departs | Topic 2; B-09 |
| P-10 | Per-cavity temperature scaling | departs | Topic 4 |
| P-11 | Nodes and phase slips | departs | Topic 5 |
| P-12 | Capacitances match geometry | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
