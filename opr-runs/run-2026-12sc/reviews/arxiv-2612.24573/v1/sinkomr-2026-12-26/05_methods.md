# Phase 5: Methods deep-dive

## Topic 1: System timing jitter and instrument subtraction

**What the paper does.** FW50%M of coincidence histograms; ~30 ps laser and ~27 ps TDC removed, reproducing as subtraction in quadrature (Figs. 3b, 3c, 4c).

**What standard practice requires.** Measured widths beside any corrected value, a characterised instrument response, and tail widths for non-Gaussian shapes; a 32-nanowire study reports FWHM and FW1%M and marks estimates [C-002].

**Assessment.** Sound in giving measured and subtracted values side by side. Gap: the instrument widths are approximate, the shapes are not Gaussian, and only the half-maximum width is given. With the laser anywhere in 25–35 ps the 62 ps result maps to about 50–44 ps.

**Claims affected.** D-01, D-05, E-03.

**What would close it.** Measure the instrument response; report FW10%M and FW1%M.

## Topic 2: Time-walk correction and offline combination

**What the paper does.** First-order curve per channel; a pile-up-free reference (50 ns exclusion); per-channel records taken in turn with all channels live, then corrected and combined offline (Sec. 2.3, App. C).

**What standard practice requires.** A calibration applied to further data [C-002, C-009].

**Assessment.** Sound: the pile-up-free reference is a good internal check, and every channel approaches it (Fig. 4b). Gap: the calibration/evaluation split is not stated; the combined histogram is not a real-time measurement; Channels 7 and 30 stay near 140 ps without explanation.

**Claims affected.** D-04, D-05, E-03.

**What would close it.** Held-out evaluation and a real-time combined measurement.

## Topic 3: Detection efficiency and count rate

**What the paper does.** SDE against bias for TE and TM, normalized roll-off with an event divider above 80 Mtags/s per unit (Figs. 2c–g, App. B, C).

**What standard practice requires.** SDE defined at a stated port with calibration and uncertainty, e.g. 78% ± 4% at the cryostat input fibre [C-002].

**Assessment.** The divider procedure is described and sound for average rates. Gap: no SDE calibration description, uncertainty or bias condition; the absolute value at 1 Gcps is a product.

**Claims affected.** B-04, C-05.

**What would close it.** Calibration chain, uncertainty budget, SDE at the parallel operating bias.

## Topic 4: Controls for the readout architecture

**What the paper does.** Component values and waveform; reference to the preprint [39].

**What standard practice requires.** A comparison in which the claimed ingredient is absent; [39] does this for single detectors [C-001].

**Assessment.** Gap: no control on this array; no recovery constant; no baseline, latching or bias-scan data.

**Claims affected.** A-02 to A-05, E-01, E-02, E-09.

**What would close it.** Same array with a conventional readout: jitter and bias limit against rate.

## Topic 5: Crosstalk and operating point

**What the paper does.** Coincidence histograms with neighbours biased; bias chosen at 0.77 Isw (App. A).

**What standard practice requires.** Crosstalk measured and limited at the bias used [C-010].

**Assessment.** Sound for thermal crosstalk: the delayed peak and its suppression are shown. Gaps: definition of the probability not given; electrical crosstalk asserted without data; delay text does not match the plotted peaks.

**Claims affected.** D-03, D-07, D-08.

**What would close it.** A definition and an electrical cross-correlation.

## Topic 6: Consistency, sample accounting, availability

**What the paper does.** 32 channels characterised; 31 run together (Channel 25 excluded, with the reason); data on request.

**What standard practice requires.** Stated exclusions and accessible data.

**Assessment.** Exclusion is disclosed. Derived numbers (means, 4.36 Gcps, 0.03%, 54.8%, subtracted widths) recompute. Gap: headline sentences do not say which conditions (31 channels, offline, subtracted) apply; no uncertainties on any headline value; data on request only, no code.

**Claims affected.** B-03, E-03.

**What would close it.** Deposit timestamps and the time-walk code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (on request only) | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 2 |
| P-3 | Uncertainties stated | departs | B-04; Topic 6 |
| P-4 | Uncertainties propagated | departs | D-01; Topic 1 |
| P-5 | Calibration described | departs | B-04; Topic 3 |
| P-6 | Control without MCR | departs | A-03; Topic 4 |
| P-7 | Alternatives tested | departs | C-04, D-02; Topic 4 |
| P-8 | Processing described | not enough detail to tell | Topic 2 |
| P-9 | Raw and robustness | complies for raw versus corrected | Topic 2 |
| P-10 | Conclusions match results | departs | E-01, D-05 |
| P-11 | Same values and samples | departs in headline wording (32 against 31) | E-03 |
| P-12 | Numbers recompute | complies | B-02, C-03, C-05, D-01 |
| P-13 | Figures match text | departs (crosstalk delay) | D-08 |
| P-14 | Replication stated | departs (one system, no repeats) | Topic 6 |
| P-15 | Exclusions disclosed | complies | Topic 6 |
| P-16 | Instrument response and tails | departs | Topic 1 |
| P-17 | Full-array measurement, estimates marked | complies in part (offline sequential; estimates in Fig. 5 marked) | D-05, E-08 |
| P-18 | SDE definition, uncertainty, bias | departs | Topic 3 |
| P-19 | Crosstalk at operating bias | complies (thermal) | Topic 5 |
| P-20 | Calibration on separate data | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed in this phase.
