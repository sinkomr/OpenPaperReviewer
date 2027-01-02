# Phase 5: Methods deep-dive

## Topic 1: SPCM under transverse bias

**What the paper does.** Floating bias on side contacts, short-circuit current at C1, C2 while scanning (p. 6, Fig. 1).

**What standard practice requires.** A known or measured field in the channel and a reference in which deflection is expected.

**Assessment.** Sound in part: maps at many fields, a symmetric two-sided response and a clear collapse. Gap: the channel field is taken as Vt/d with no potential mapping; T1-T2 current and power are not given; no bias on the second side pair as control.

**Claims affected.** B-06, C-03, D-01.

**What would close it.** Four-probe or Kelvin-probe field measurement; bias the unused pair; report I-V and power.

## Topic 2: Samples and carrier density

**What the paper does.** CVD ribbons, x = 0.3 to 0.4; linear I-V (p. 4). Five devices, data for two.

**What standard practice requires.** Carrier type and density of the measured devices, since drift of a photoexcited population depends on them [C-003].

**Assessment.** Gap: no density, gate sweep or dark resistivity in the main text, although a gate source is drawn in Fig. 4a.

**Claims affected.** A-03, C-01, C-04, E-07, F-01.

**What would close it.** Gate-dependent Eth and D/mu with Hall or field-effect densities.

## Topic 3: Poole-Frenkel and threshold analysis

**What the paper does.** Inverts the photocurrent into sT and fits Eq. (4) (pp. 9-11); fits sqrt(Eth) against T (p. 13).

**What standard practice requires.** Quoted fit parameters checked against the material [C-005, C-006]; competing forms.

**Assessment.** Gap: beta and Eb not quoted; the implied beta is inconsistent with Eb = 3 meV; competing forms not compared.

**Claims affected.** D-05, D-07.

**What would close it.** Joint fit of sT(E, T) with stated parameters.

## Topic 4: Transient photovoltage analysis

**What the paper does.** Exponential fit on the pump-first side; 1/tau = 4D/r^2 + mu E/r (Eq. 5).

**What standard practice requires.** Propagated uncertainties, stated fit window, agreement with an imaging measurement of mu.

**Assessment.** Sound in part: fluence, temperature and field were all varied, and the high-fluence trend is clear. Gap: drift-length convention uncertain by a factor of about 2; recombination omitted; symmetric error on a ratio with a near-zero denominator; disagreement with TPVM mobility.

**Claims affected.** E-03, E-04, E-10.

**What would close it.** Spot-size and drift-length calibration; asymmetric intervals from the fit covariance.

## Topic 5: Replication and availability

**What the paper does.** Data for D1 and D2; three more devices summarized in Table S1. No data or code statement.

**What standard practice requires.** Values per device and available data.

**Assessment.** Gap: Supporting Information not available with the preprint; no data statement.

**Claims affected.** B-03, B-05, B-06, B-07, C-03.

**What would close it.** Post the Supporting Information and the traces behind Figs. 1-4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis described | not enough detail to tell | Topic 3 |
| P-3 | uncertainty on headlines | departs | C-03, E-04 |
| P-4 | uncertainty propagated | departs | E-04, D-03 |
| P-5 | calibrations | not enough detail to tell | Topic 4 |
| P-6 | free-carrier control | departs | F-01, F-03 |
| P-7 | alternatives tested | not enough detail to tell (SI) | B-06, F-01 |
| P-8 | processing described | not enough detail to tell | Topic 4 |
| P-9 | other fit forms | departs | D-05, D-07 |
| P-10 | tier-3 evidence | departs | F-01, F-02 |
| P-11 | independent support | departs | E-10, F-01 |
| P-12 | conclusions match | departs | E-09, B-10 |
| P-13 | values beyond limits | departs | D-05 |
| P-14 | same samples everywhere | complies | Phase 0 |
| P-15 | numbers recompute | departs | B-10; C-03 and E-04 agree |
| P-16 | figures match text | departs | B-10, E-09 |
| P-17 | number of devices | departs | E-04, C-03 |
| P-18 | selection disclosed | departs | C-03 |
| P-19 | scatter and error bars | departs | D-07 |
| P-20 | ambipolar analysis | departs | C-01, C-04 |
| P-21 | PF coefficient check | departs | D-05 |
| P-22 | channel field measured | departs | Topic 1 |
| P-23 | thermal contributions | not enough detail to tell (SI) | B-06 |

## Effect on verdicts

No verdict changed.
