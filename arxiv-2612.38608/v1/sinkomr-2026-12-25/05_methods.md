# Phase 5: Methods deep-dive

## Topic 1: Device design and fabrication
**What the paper does.** One two-junction interferometer on a Ta2Pd3Te5 flake with Ti/Al contacts, unequal arm widths, a wider loop and extended annealing (pp. 1-2, Fig. 1).
**What standard practice requires.** Dimensions stated, and junction asymmetry tied to them by single-junction references, a symmetric control or a width series; unequal CPRs are the condition for the effect [C-002].
**Assessment.** Gap. The micrograph does show unequal arms (a point in the paper's favour), but no dimension, annealing parameter or single-junction current is given.
**Claims affected.** A-02, A-03, A-04, E-02.
**What would close it.** Dimensions, process parameters, reference junctions and a second device with data shown.

## Topic 2: Switching-current measurement
**What the paper does.** Zero-to-positive and zero-to-negative sweeps (Fig. 1c), dV/dI maps (Figs. 1e, 2a); threshold 20 % of normal resistance in Fig. 2, "start of the resistance increase" in Fig. 4c.
**What standard practice requires.** One extraction rule, uncertainties and some measure of switching spread.
**Assessment.** Sound for the dc effect: it appears in line traces, in maps and with a periodic sign change, which self-heating on the return branch cannot produce. Gap: two thresholds, no switching statistics, no quoted uncertainty on the efficiency.
**Claims affected.** B-01, B-06, B-08, D-04.
**What would close it.** Tabulated switching currents under both rules.

## Topic 3: Microwave measurements and data processing
**What the paper does.** 7.86 GHz maps against power and flux; voltage presumably obtained by integrating dV/dI (not stated); critical currents extracted from the zero-voltage branch.
**What standard practice requires.** A stated conversion and extraction, raw curves where extraction is ambiguous, and tests for heating.
**Assessment.** Gap. Fig. 4c disagrees with Fig. 4b at two fields; jumps are called non-intrinsic without a test; the polarity reversal between Figs. 5f and 5i is not reported; minima called asymmetric are nearly equal.
**Claims affected.** D-03, D-04, D-07, D-08, D-10, D-11.
**What would close it.** One extraction rule, raw I-V curves and a heating test.

## Topic 4: Identification of higher harmonics
**What the paper does.** Half-integer Shapiro features at one temperature, and a two-harmonic fit.
**What standard practice requires.** Exclusion of drive-induced and non-equilibrium origins [C-004, C-011] and of fluxoid switching [C-009], or a direct CPR measurement.
**Assessment.** Partly sound: the features are visible and follow flux, and the small loop inductance argues against fluxoid switching. Gap: no temperature dependence, no CPR measurement, and fitted harmonic ratios of 0.97 and 0.1.
**Claims affected.** B-05, B-10, C-03, C-04, D-11. The dc diode effect at negligible inductance shows that higher harmonics are present (C-04, B-05 Supported); the gaps concern the Shapiro identification and the size per junction.
**What would close it.** Step widths against temperature; CPR of each junction.

## Topic 5: Calibration and uncertainty
**What the paper does.** Flux axes in units of the flux quantum; no statement of field offset or microwave power reference.
**What standard practice requires.** Stated offset and axis calibration.
**Assessment.** Gap, mainly of disclosure. The dc data cross zero close to zero field, but the axis of Fig. 5 is not explained, and it matters for the sign comparison between powers.
**Claims affected.** D-07, D-09.
**What would close it.** Field offset procedure and the applied field for each flux axis.

## Topic 6: Replication, data and supplement
**What the paper does.** A second device is mentioned in supplementary material; data on request.
**What standard practice requires.** Supplement supplied with the preprint and replication shown.
**Assessment.** Gap: the supplement is a placeholder ("at [URL]").
**Claims affected.** A-06, B-12, E-02.
**What would close it.** Post the supplement and the data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 (on request only) |
| P-2 | Uncertainties and extraction rule | departs | Topic 2 |
| P-3 | Field and flux calibration | not enough detail to tell | Topic 5 |
| P-4 | Control without the effect | departs | claim A-02; Topic 1 (only the half-flux null) |
| P-5 | Alternatives tested by measurement | departs | claims C-03, D-03 |
| P-6 | Processing steps described | departs | Topic 3 |
| P-7 | Device and event numbers | departs | claim B-12; Topic 6 |
| P-8 | Agreement between figures | departs | claims D-04, D-10 |
| P-9 | Derived numbers recompute | departs | claims B-03, B-06, B-09 agree; C-02 and B-10 do not fully |
| P-10 | Conclusions match results | departs | claims A-03, E-02 |
| P-11 | Values beyond limits | departs | claim B-10 (alpha2) |
| P-12 | Non-equilibrium origin excluded | departs | claim C-03; Topic 4 |
| P-13 | Fluxoid mechanism excluded | complies | claim C-03 (inductance estimate) |
| P-14 | Asymmetry tied to geometry | departs | claim A-02 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changed C-04 and B-05 to Supported (see 07_verification.md).
