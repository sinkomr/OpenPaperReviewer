# Methods deep-dive

## Topic 1: Selection-rule spectroscopy and its controls

**What the paper does.** Compares drive-line and gate-line excitation at half flux at two working points and versus power (Fig. 2), at VG* (Fig. 3c,f) and pulsed (Fig. 4).

**What standard practice requires.** A null in which the claimed mechanism is absent at matched conditions; the parity rule is established [C-008].

**Assessment.** Sound. This is the strongest part of the paper: the same sample, flux and frequency with only the line changed, and a second working point where the gate signal also vanishes.

**Claims affected.** A-05, A-06, B-01 to B-04, B-06, C-08, D-01, D-02.

**What would close it.** Nothing further is needed for the qualitative claim.

## Topic 2: Quantitative calibration of the coupling

**What the paper does.** Plots Rabi data against source amplitude in volts; fits r_n and eps to the gate data; reports no coupling rate.

**What standard practice requires.** A calibrated amplitude, or a comparison of fitted couplings with independent device values.

**Assessment.** Gap. eps/r_n = 0.067 versus 0.14 predicted from dEJ/dVG and beta_G; r_n = 1.3 versus |beta_G/beta_D| = 0.26, assuming equal line transmission. The fringe positions themselves are consistent with one linear scale (about 8 GHz/V).

**Claims affected.** D-03, D-04.

**What would close it.** Rabi rate versus calibrated voltage and a stated V-to-GHz scale.

## Topic 3: Device model and fits

**What the paper does.** Single cos phi fluxonium; EC, EL from a flux spectrum; EJ alone fitted against VG (Fig. 6).

**What standard practice requires.** For high-transparency junctions, a test of the current-phase relation, as in [C-003].

**Assessment.** Gap, partly acknowledged in the Fig. 6 caption. The model cannot reach the measured f02 minimum (3.555 versus 3.615 GHz) and underestimates the gate tuning of f02.

**Claims affected.** C-04, C-06, C-09.

**What would close it.** A joint fit with a transmission-dependent current-phase relation.

## Topic 4: Coherence and noise

**What the paper does.** One T1 and T2R at VG*, one T1 at zero flux (Fig. 7); no echo, no gate dependence.

**What standard practice requires.** Coherence versus bias across the stationary point, as in [C-004].

**Assessment.** Gap.

**Claims affected.** D-06, D-07, E-01.

**What would close it.** T2R and T2 echo versus VG.

## Topic 5: Statistics, data and availability

**What the paper does.** One device, single sweeps, no error bars; no data or code statement.

**What standard practice requires.** Uncertainties on derived values and accessible data.

**Assessment.** Gap for derived numbers; the qualitative contrasts are large compared with scatter.

**Claims affected.** C-04.

**What would close it.** Uncertainties, and a data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | devices, repeats, scatter | departs | Topic 5 |
| P-2 | uncertainties and method | departs | claim C-04 |
| P-3 | working point measured | departs | claim B-05 |
| P-4 | amplitude calibration | departs | Topic 2 |
| P-5 | coherence where benefit claimed | departs | claim E-01; Topic 4 |
| P-6 | null control | complies | Topic 1 |
| P-7 | current-phase relation checked | departs | Topic 3 |
| P-8 | one model fits both spectra | departs | claim C-09 |
| P-9 | drift and hysteresis quantified | not enough detail to tell | claim C-05 |
| P-10 | fitted versus independent values | departs | claim D-03 |
| P-11 | data and code | departs | Topic 5 |
| P-12 | conclusions match results | departs | claims E-01 to E-03 |

## Effect on verdicts

No verdict changed.
