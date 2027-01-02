# Phase 5: methods deep-dive

## Topic 1: Hanger-resonator loss measurement

**What the paper does.** S21 fits after Probst et al.; Qi against photon number for five resonators (Sec. II, Fig. 2a).

**What standard practice requires.** Power sweeps to single-photon occupation, fit uncertainties, measured Qc, attention to resonator-to-resonator variation and TLS extraction [C-012].

**Assessment.** Gap. Sweeps exist and are a strength. No traces, fits, measured Qc, error bars or photon-number calibration are shown; R3 and R1 stop at about 5 and 2 photons; no TLS fit.

**Claims affected.** B-01, B-03, B-05.

**What would close it.** Example fits, a table of Qi and Qc with uncertainties, the attenuation budget, a TLS-model fit.

## Topic 2: Attribution of microwave loss

**What the paper does.** Infers bulk and surface contributions from three CPW widths, one or two resonators each (Sec. II).

**What standard practice requires.** Computed participation ratios and enough devices to beat scatter [C-001].

**Assessment.** Gap. Same-geometry resonators differ by about 2 to 3 times. Substrate participation barely changes with width.

**Claims affected.** B-04, B-06, B-07.

**What would close it.** A participation-ratio series with replicates on several chips.

## Topic 3: Surface-treatment comparison

**What the paper does.** Three chips: full etch process, bare SiC, TMAH-only (Sec. II, Fig. 2b, 2c).

**What standard practice requires.** Controls that differ in one step at a time, replicate chips, labelled devices.

**Assessment.** Partly sound: the two controls are a real strength and Fig. 2b shows a large difference. Gap: one chip each; the HF dip, PECVD oxide and plasma are not controlled; Fig. 2c points are unlabelled.

**Claims affected.** B-11, B-12, B-13.

**What would close it.** An HF-only chip, replicates, resonator labels.

## Topic 4: Delay-line loss extraction

**What the paper does.** Several lengths, echo trains, time gating, a three-parameter plane fit (Eqs. 1-2, Fig. 4).

**What standard practice requires.** The same plane fit is established [C-008]; residuals, gate settings and device-to-device variation should accompany it.

**Assessment.** The design (length series and echoes, separating reflection from propagation) is sound. Gap: lengths and count of devices, gates, filters and residuals are not given; for Sezawa the signal (about 4.6 dB over 4.5 cm) is comparable to the spread between devices.

**Claims affected.** C-02, C-03, C-09.

**What would close it.** Tabulated peak data, residual plot, replicate dies.

## Topic 5: Drive level and temperature

**What the paper does.** One temperature (7 mK) and one drive per mode (p. 6).

**What standard practice requires.** Power dependence where two-level systems may contribute [C-012].

**Assessment.** Gap for any single-phonon use: of order 1e2 to 1e5 phonons are in flight, depending on transducer efficiency (estimate, C-03). Stating the on-chip power is good practice; how it was derived from the line budget is not fully explained.

**Claims affected.** C-03.

**What would close it.** Loss against power down to the noise floor.

## Topic 6: Integration and sample accounting

**What the paper does.** Resonators on one etched chip; delay lines on a separate chip (Figs. 1b, 3a).

**What standard practice requires.** A co-integration statement rests on one die processed once.

**Assessment.** Gap.

**Claims affected.** A-02, A-04, C-01.

**What would close it.** One die with both, measured after all steps.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results, or a reason it cannot be shared.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit S21 data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | B-01, C-02 |
| P-3 | Uncertainties propagated | departs | C-03 |
| P-4 | Power and photon calibration | not enough detail to tell | Topic 1, Topic 5 |
| P-5 | Controls | departs | Topic 3 |
| P-6 | Alternatives tested | departs | B-04, B-05 |
| P-7 | Processing described | departs | Topic 4 |
| P-8 | Robustness to processing | not enough detail to tell | C-02 |
| P-9 | Conclusions proportionate | departs | A-02, A-04, D-06 |
| P-10 | Same samples everywhere | departs | A-04, C-01, C-10 |
| P-11 | Numbers recomputable | departs | B-11, C-09 (others reproduce) |
| P-12 | Figures match text | departs | B-12, C-10 |
| P-13 | Independent chips and devices | departs | B-13 |
| P-14 | Scatter against trends | departs | B-04, B-07, C-02 |
| P-15 | TLS power-sweep analysis | departs | B-05 |
| P-16 | Participation ratios | departs | Topic 2 |
| P-17 | Fits and measured Qc | departs | Topic 1 |
| P-18 | Device variation in delay lines | departs | Topic 4 |
| P-19 | Phonon power dependence | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
