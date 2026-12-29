# Methods deep-dive

## Topic 1: Harmonic optical detection and conversion to φ

**What the paper does.** Crossed polarisers, photodiode, dc meter and lock-in (p. 5); conversion formulas on p. 5-6; no noise floor, calibration or uncertainty.

**What standard practice requires.** A stated, correct transfer function with Ic, I0 and noise floor.

**Assessment.** The idea is sound: simultaneous ω and 2ω phase-sensitive detection over three decades with smooth data. Gap: the printed formulas are wrong (B-01); no floor (C-01, C-06, D-04).

**Claims affected.** B-01, C-01, C-06, D-04.

**What would close it.** Formula used, Ic/I0, noise floor with drive off.

## Topic 2: Amplitude and phase spectra in NF (processing consistency)

**What the paper does.** Fig. 4 amplitude and phase; Fig. 5 voltage scans.

**What standard practice requires.** Amplitude, phase and voltage scans of one cell must describe one transfer function (P-12).

**Assessment.** Gap. f·φω constant (0.38 rad·Hz) with lag ≤ 20°, against Fig. 5 ratios 1 : 0.88 : 0.46 at 0.1, 2.5, 15 kHz (D-05). Hypothesis (not established): Fig. 4 amplitude carries an extra factor ∝ 1/f. It would be falsified if raw lock-in voltages at fixed V show the same 1/f slope and repeat Fig. 5 measurements give it too.

**Claims affected.** D-03, D-05, D-06, D-07, F-01.

**What would close it.** Raw X, Y, Idc; voltage and temperature of Fig. 4.

## Topic 3: Model: optics, tilt, field and magnitude

**What the paper does.** Linear single-mode director model, uniform V/d, Eq. 8.

**Assessment.** Gap. (a) Eq. 8 is even in θ, so ω needs static tilt (D-09, E-06). (b) Field screening (B-02) [C-001]. (c) Small-angle premise: with a uniform field, Eq. 6 for ωτd ≫ 1 gives A = (π/√2) E0 P/(γ1 ω). Assumed d = 10 µm, P = 0.04 C/m², f = 100 Hz (inputs not given by the paper):

| V (Vrms) | γ1 = 0.1 Pa·s | γ1 = 1 Pa·s | γ1 = 10 Pa·s |
|---|---|---|---|
| 0.03 | 4.2 rad | 0.42 rad | 0.042 rad |
| 0.14 | 20 rad | 2.0 rad | 0.20 rad |
| 0.3 | 42 rad | 4.2 rad | 0.42 rad |
| 1 | 141 rad | 14 rad | 1.4 rad |
| 3 | 424 rad | 42 rad | 4.2 rad |

A = 0.0141 × V / γ1 × (100 Hz/f) × 1000 rad with V in volts. A ≪ 1 fails over much of this range, while no distortion is seen optically. Result scales as P/(d γ1 f); changing d or γ1 tenfold changes A tenfold. (d) τd = d²γ1/(π²K) is about 1 s for d = 10 µm, γ1 = 1, K = 10 pN, predicting 90° lag at all f, against 0-20° observed below 1 kHz. Matching a 6 kHz corner with d = 5 µm needs γ1 ≈ 1e-4 Pa·s, implausibly low.

**Claims affected.** B-02, D-03, D-07, D-09, E-06, F-01, F-03, F-05.

**What would close it.** Pretilt measurement; series-capacitance model; independent d, γ1, K.

## Topic 4: Controls and alternatives

**What the paper does.** 5CB and DIO nematic as apolar references (good practice); POM check for texture change.

**Assessment.** Sound in using apolar controls, which give the clearest result of the paper (harmonic contrast). Gap: no dc-bias, ion, alignment or gap variation.

**Claims affected.** C-04, F-03, F-04, F-05.

**What would close it.** Controlled dc bias; two gaps; antiparallel and parallel rubbing.

## Topic 5: SmZA geometry and replication

**What the paper does.** Same sample, two thermal histories (a sound comparison design).

**Assessment.** Gap: geometry inferred from protocol (E-02); one run each.

**Claims affected.** E-02, E-04, E-05.

**What would close it.** Orientation measurement and repeated cycles.

## Topic 6: Availability and uncertainty

**What the paper does.** No data statement, no uncertainties, no cell gap or cell count.

**Assessment.** Gap.

**Claims affected.** All quantitative claims, especially F-02.

**What would close it.** Data deposit and a methods table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | B-01; Topic 1 |
| P-3 | Uncertainties and calibration | departs | Topic 6 |
| P-4 | Control without the effect | complies | D-02; Topic 4 |
| P-5 | Alternatives tested by measurement | departs | C-04, F-04; Topic 4 |
| P-6 | Evidence matches claims | departs | F-01, F-02 |
| P-7 | Values beyond limits | departs | D-07; Topic 3 |
| P-8 | Ratios recompute | departs | C-01, C-06, D-04, E-07 |
| P-9 | Figures match text | departs | C-01, C-06, D-05 |
| P-10 | Cells and repeats stated | departs | E-04; Topic 6 |
| P-11 | Field inside NF layer | departs | B-02; Topic 3 |
| P-12 | Amplitude-phase consistency | departs | D-05, D-07; Topic 2 |
| P-13 | Harmonic predicted by optics | departs | D-09, E-06; Topic 3 |
| P-14 | SmZA geometry determined | departs | E-02, E-05; Topic 5 |

## Effect on verdicts

No verdict changed.
