# Phase 5: Methods deep-dive

## Topic 1: PUND hysteresis and charge integration

**What the paper does.** Four triangular pulses, shunt detection, P−U and N−D differences, loop centred (pp.8–11).

**What standard practice requires.** Reference pulses to remove non-switching currents, since these alone can produce loop-like artefacts [C-012].

**Assessment.** Sound at 4×10^4 and 1×10^5 kV/(mm s): raw traces shown, flat reference plateaus, charge near 2·P_S·A. Gap: integration window, offset and centring handling are only partly described, and no raw data are shown for the other ramp rates.

**Claims affected.** B-01, B-02, C-01, E-01.

**What would close it.** Raw traces for every ramp rate and the integration procedure.

## Topic 2: Limits of the measurement window (ramp rate and amplitude)

**What the paper does.** Four rates; peak voltages 1.6, 2.1 and 1.7 kV (p.16).

**What standard practice requires.** Amplitude high enough that switching completes on the rising flank; drift small against 2·P_S.

**Assessment.** Gap. At 4×10^5 kV/(mm s) switching is incomplete at the peak, so the zero crossing follows the amplitude; at 4×10^3 the polarization reaches 1.6–1.8 P_S. With a 99.2 kΩ shunt, any stray capacitance at the current input also adds a time constant that matters on a 0.1 ms flank; it is not characterised.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Amplitude series, a time-response calibration of the current channel, and a lower-noise slow measurement.

## Topic 3: Replication and history

**What the paper does.** Shows one loop per condition; no device count; 'other samples' mentioned once.

**What standard practice requires.** Stated number of devices and their scatter; controlled history and waiting time [C-001].

**Assessment.** Gap, and the largest one for the geometry claims: the differences interpreted are 1–4 kV/mm.

**Claims affected.** D-01, D-04, D-06, D-07, F-02.

**What would close it.** Several devices per geometry and rate, with fresh or identically prepared states.

## Topic 4: Field estimate and uncertainty

**What the paper does.** E = U/d; E_C uncertainty of ±0.3 kV/mm from 1 kV/mm resolution (p.11).

**What standard practice requires.** A combined uncertainty including systematic terms.

**Assessment.** The systematic is stated as excluded. It matters for comparisons with bulk (C-04, C-07), not for same-geometry ratios. The electrode capacitance estimate (a few fF) uses a wire formula without the film permittivity; the measured 4 pF shows stray capacitance dominates either way, so no claim is affected.

**Claims affected.** C-01, C-04, C-07.

**What would close it.** A field simulation of the actual geometry.

## Topic 5: SHM depth analysis

**What the paper does.** Ex-situ top views; depth inferred from intensity (p.14).

**What standard practice requires.** Normalised profiles and a model for the optics used; the intensity has a minimum near half depth [C-002].

**Assessment.** Imaging before, after forward and after reverse is a good control sequence. The quantitative step is not documented.

**Claims affected.** B-04, E-03.

**What would close it.** Line profiles, the calibration used, and one depth-resolved check.

## Topic 6: Power-law analysis and availability

**What the paper does.** Fits bulk data from ref. 107 with TFLN forward values, quasi-static term zero (p.17). No data or code statement.

**What standard practice requires.** Stated fit inputs, weighting and sensitivity; data availability.

**Assessment.** The exponent reproduces from digitised points (0.112). Sensitivity to subsets (0.095–0.132) is not reported.

**Claims affected.** C-04, C-05, C-07.

**What would close it.** Publish the fit table and the raw traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 5 |
| P-3 | Uncertainty carried through | departs | B-02, C-01; Topic 4 |
| P-4 | Calibration | not enough detail to tell | Topic 2 |
| P-5 | Null comparisons | departs | C-07, D-05 |
| P-6 | Alternatives measured | departs | D-07, E-03 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Conclusions match results | departs | D-05, F-01 |
| P-9 | Independent evidence | complies | B-02, E-03: charge and SHM |
| P-10 | Values beyond limits | departs | C-02: P above P_S |
| P-11 | Internal consistency | departs | A-01, C-08, C-09, D-02, D-03 |
| P-12 | Separate data | complies | Figs. 5–9 replots are consistent |
| P-13 | Devices and scatter | departs | Topic 3 |
| P-14 | Choices and scatter | not enough detail to tell | Topic 6 |
| P-15 | Raw beside processed | complies | Figs. 4, 7a for standard rate; not other rates |
| P-16 | Non-switching currents | complies | B-01, A-03 |
| P-17 | Switching complete in pulse | departs | C-02, C-03 |
| P-18 | History and waiting time | not enough detail to tell | Topic 3 |
| P-19 | SHM normalisation and ambiguity | departs | B-04, E-03 |

## Effect on verdicts

No verdict changed.
