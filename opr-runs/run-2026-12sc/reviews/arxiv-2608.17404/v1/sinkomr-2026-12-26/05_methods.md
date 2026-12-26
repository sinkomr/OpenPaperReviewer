# Phase 5: Methods deep-dive

## Topic 1: Flux-periodic critical current and diode effect

**What the paper does.** Switching current for both bias directions versus Bx, ramping from zero (Figs. 1e, 3a, S2a, S4); Bz compensated (SM S1.B).

**What standard practice requires.** Alignment, both polarities from zero, and a test that separates the claimed mechanism from a trivial interferometer [C-001].

**Assessment.** Sound as measurement: alignment and hysteresis are handled, and the periods are clear. Gap: no switching statistics, effective areas not stated, and no test that discriminates topology.

**Claims affected.** B-01 to B-05, E-01.

**What would close it.** State effective areas and switching uncertainties; add a discriminating measurement.

## Topic 2: Local tunnel spectroscopy

**What the paper does.** Two-terminal lock-in through each Au contact; offset corrected (p.6-7).

**What standard practice requires.** Contacts well in the tunnelling limit (unverified judgement, basic transport theory), stated gate voltages, and resolved gap.

**Assessment.** Gap: four of five junctions are 16 to 65 kΩ against a stated "exceeding 100 kΩ"; VG is not given for Fig. 3; no hard gap; no lock-in amplitude or electron temperature.

**Claims affected.** A-05, A-06, C-01, C-03, D-01.

**What would close it.** A junction table with resistances and transparency estimates.

## Topic 3: Nonlocal conductance

**What the paper does.** Two-frequency lock-in with line-impedance correction after Martinez et al. (SM S1.C).

**What standard practice requires.** The correction described with line values.

**Assessment.** Largely sound in method; line resistances and code not given.

**Claims affected.** C-04, C-06.

**What would close it.** Line values and the correction script.

## Topic 4: End-to-end correlation analysis

**What the paper does.** Sign of the zero-bias second derivative of G at both ends, over a gate sweep (Figs. 4, S3).

**What standard practice requires.** A stated feature criterion, a chance level, and allowance for correlated gate points (unverified judgement, basic probability).

**Assessment.** Gap. No peak criterion, window, threshold or baseline. Recomputation from the deposited maps [C-003]: quadratic fit within ±20 µV of zero bias at 500 gate voltages per map gives coincidence fractions equal to the product of single-end fractions within 0.03; correlation coefficient -0.14 to +0.05. Windows of ±10 to ±50 µV give -0.18 to +0.27, the largest value in device C at 0 T, where the curvature signs stay correlated over about 40 gate points, so few points are independent. This supports the paper's "no correlation" reading and shows that the large coincidence counts carry no end-to-end information.

**Claims affected.** D-03 to D-06, D-08.

**What would close it.** Plot the chance expectation and a correlation coefficient with a block-resampled uncertainty.

## Topic 5: Device model and numerics

**What the paper does.** Kwant lattice model, 18 × 18 nm² cross-section, 150 nm long (p.7-8).

**What standard practice requires.** A statement of how size and disorder differ from the devices.

**Assessment.** Adequate as illustration; no disorder, and dimensions are far from the devices. Code is deposited, not run in this review.

**Claims affected.** E-02.

**What would close it.** A disordered finite wire at device proportions, with end-resolved spectra.

## Topic 6: Data availability and internal consistency

**What the paper does.** Zenodo record with figure data and simulation code [C-003].

**What standard practice requires.** Data for the main results with an identifier.

**Assessment.** Sound, and it allowed several checks here. Inconsistencies: device C RN unit or offset; curvature units; µV against mV in Fig. S5.

**Claims affected.** A-07, B-08, C-06, D-09.

**What would close it.** Corrected labels; raw sweeps in both directions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposit | complies | A-07; Topic 6 |
| P-2 | Uncertainties on quantities | departs | B-01, B-02, A-06 |
| P-3 | Control without the effect | complies | D-01 (trivial lobes) |
| P-4 | Alternatives tested by measurement | departs | E-01, A-03 |
| P-5 | Processing described and robust | departs | D-04; Topics 3, 4 |
| P-6 | Evidence matches tier-3 claims | departs | E-01 |
| P-7 | Consistency of values and units | departs | A-05, B-08, D-03, D-09 |
| P-8 | Independent units stated | departs | B-04, D-05 |
| P-9 | Tunnelling condition | departs | A-05 |
| P-10 | Signatures discriminate trivial SQUID | departs | E-01, B-05 |
| P-11 | Correlation against chance | departs | D-04 |
| P-12 | Peaks identified, trivial origins | not enough detail to tell | C-01, D-04 |

## Effect on verdicts

No verdict changed.
