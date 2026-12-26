# Methods deep-dive

## Topic 1: Phase model of the locked standard

**What the paper does.** Takes the junction voltage as fixed by the drive and attributes the bias dependence of the pump phase to the series inductance alone (p. 4).

**What standard practice requires.** Inside a Shapiro step the junction phase relative to the drive depends on the current drawn (Adler-type locking) [C-004].

**Assessment.** Gap. The junction term is not discussed, and at low drive the measured slopes (Figs. 3(a), 5) exceed the 10 nH inductive one by 2.5–3 times; Fig. 4(c) is close to it and Fig. 4(d) about twice it (see C-06).

**Claims affected.** C-06, C-07.

**What would close it.** A model with both terms overlaid on Figs. 3–5, with the step width taken from a dc measurement of the integrated JVS.

## Topic 2: Gain and noise calibration

**What the paper does.** Y-factor with loads at two fridge stages, input attenuation by VNA with the switch open, unity-gain device reflection as reference (S3 B).

**What standard practice requires.** The same chain, plus an uncertainty budget (reviewer judgement, unverified).

**Assessment.** Sound procedure; off-resonance noise near 0.6 photons matches the expected 1 − 1/G, which supports the calibration. Gap: no uncertainty on any gain or photon number; load-to-switch attenuation neglected without a bound; the gain used to refer noise at degeneracy is not stated.

**Claims affected.** B-01, B-04, B-06, B-07, B-08.

**What would close it.** A stated budget, and quadrature-resolved noise at degeneracy.

## Topic 3: Squeezing statistics

**What the paper does.** 25,600 points per histogram, Gaussian fits, off and on acquired separately (p. 5).

**What standard practice requires.** Interleaved on/off cycles, repeats, error from their scatter (reviewer judgement, unverified).

**Assessment.** Gap. Quoted error is below the sampling floor; no drift control. The point scatter in Fig. 5(f,g) is consistent with the stated sample number.

**Claims affected.** D-02, D-03.

**What would close it.** Repeated interleaved acquisitions.

## Topic 4: Controls

**What the paper does.** JVS tone off (Figs. 2, 3, 5); locked window against outside it (Figs. 2–4).

**What standard practice requires.** A control where the claimed effect is absent (C-CONTROLS 1).

**Assessment.** Sound for phase sensitivity: the effect vanishes off lock and with the tone off. Gap: no control for pump leakage with the dc path broken; the bias dependence of the angle partly substitutes.

**Claims affected.** C-04, C-09.

**What would close it.** A chip without the dc link but with the same RF coupling.

## Topic 5: Consistency of stated values with figures and tables

**What the paper does.** Quotes values in text and captions.

**What standard practice requires.** One value per quantity (C-CONSISTENCY 1).

**Assessment.** Gap. Bandwidth (< 5 MHz vs ≈ 10–18), off-lock gain (7 vs ≈ 4 dB), isolation at 12 GHz (65 vs ≈ 46 dB), plasma frequency (1.5 vs 2.4 GHz). Also: series resistor 1 MΩ (S3 A) against 500 kΩ (Fig. S4 caption); input attenuation "approximately 100 dB" (S3 A) against "approximately 90 dB" (S3 B); JVS line attenuation 20 + 30 dB (S3 A) against "about 40 dB inside the fridge" (Fig. S4 caption); HEMT LNC0.3 14A (S3 A) against LNC4_8A (Fig. S4 legend).

**Claims affected.** A-01, A-04, B-05, C-02.

**What would close it.** A corrected table of values.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis available (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit of the gain maps, spectra and IQ data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis described | not enough detail to tell | Topic 6 |
| P-3 | Uncertainties on headline values | departs | Topic 2; D-03 |
| P-4 | Uncertainty carried through | departs | Topic 2; D-04 |
| P-5 | Calibrations described | complies | Topic 2 |
| P-6 | Control with effect absent | complies | Topic 4 |
| P-7 | Alternatives tested | departs | Topic 4; D-05 |
| P-8 | Processing described | not enough detail to tell | B-04, B-07 |
| P-9 | Robust to processing | departs | B-08 |
| P-10 | One value per quantity | departs | Topic 5 |
| P-11 | Numbers recompute | departs | A-01, C-06 |
| P-12 | Figures match text | departs | Topic 5 |
| P-13 | Evidence for tier-3 claims | departs | D-02 |
| P-14 | Conclusions within results | departs | E-04 |
| P-15 | Replicates stated | departs | Topic 3 |
| P-16 | Scatter fits sample size | complies | Topic 3 |
| P-17 | Junction phase within the step | departs | Topic 1 |
| P-18 | Quadrature-referred noise | departs | B-08 |
| P-19 | Vacuum reference, drift, error | departs | Topic 3 |
| P-20 | Y-factor plane and temperatures | complies | Topic 2 |

## Effect on verdicts

No verdict changed.
