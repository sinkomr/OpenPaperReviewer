# Phase 5: Methods deep-dive

## Topic 1: Resonator measurement and calibration

**What the paper does.** Hanger resonators, VNA, notch-model fit (Eq. 1), 60 dB input attenuation (Supp. C).

**What standard practice requires.** A stated photon-number calibration and uncertainties on Qi [C-004].

**Assessment.** Sound in outline, with a gap: the photon-number formula, line losses and Qc are not given; Qc per resonator and state would show whether the fit or the package changed between cooldowns.

**Claims affected.** B-05, B-06, B-09.

**What would close it.** Tabulate fr, Qc and the photon-number formula for every state.

## Topic 2: Neon deposition

**What the paper does.** Capillary dosing into a cell at about 26 K (Supp. D).

**What standard practice requires.** Dose, thermal history and frequency shift for each film; a related study found the anneal history mattered [C-002].

**Assessment.** Gap.

**Claims affected.** A-01, A-02.

**What would close it.** A table of pulses, pressure, temperatures, anneal and frequency shift.

## Topic 3: Controls and sequence

**What the paper does.** Three cooldowns (Table I); cooldown 2 first measured without neon; sample removed from the cell between cooldowns (Supp. C).

**What standard practice requires.** A matched control for the treatment, given known cooldown-to-cooldown variation [C-004].

**Assessment.** Partly sound: the same resonators are followed, and the one-power comparison of cooldowns 1 and 2 shows little drift before any neon. Gap: no chip or cycle goes through the 26 K warm-up, the same intervals and repackaging without neon.

**Claims affected.** B-01, B-10, F-01.

**What would close it.** A sister chip run through the same sequence without gas.

## Topic 4: Loss-model fitting

**What the paper does.** Staged weighted least squares with lmfit; Qother fixed when degenerate; model picked by R² (Supp. E).

**What standard practice requires.** The same treatment of parameters across compared states and a view of fit quality [C-001], [C-004].

**Assessment.** Parameter tables and exclusion rules are disclosed, which lets the fitted curves be recomputed (Fig. 5 and Table V reproduce). Gap: Qother is fixed at 3e7 in every cooldown 1 and 2 fit of resonators 1, 2, 4, 5, 7 and 8 (10-24 points) and free later; high-temperature data are missed; several parameters are unconstrained.

**Claims affected.** C-04, D-01, D-03, D-04, D-05.

**What would close it.** A joint fit across states with shared nuisance parameters, with residuals and correlations.

## Topic 5: Statistics and reporting of gains

**What the paper does.** Means of per-resonator ratios and maxima.

**What standard practice requires.** Median and spread beside means and maxima, for a sample of eight.

**Assessment.** Gap.

**Claims affected.** B-05, B-09.

**What would close it.** Report both photon numbers, both neon states, median and range.

## Topic 6: AFM

**What the paper does.** One hBN flake imaged before and after a neon cycle (Supp. I).

**What standard practice requires.** Same marked area, quantification and a control (judgement, not verified against a source).

**Assessment.** Gap.

**Claims affected.** F-04, F-05.

**What would close it.** Fiducial-registered images, volume accounting and a no-neon cycle.

## Topic 7: Availability

**What the paper does.** Gives fit parameters in tables; no data or code statement.

**What standard practice requires.** Data and code or a statement about them.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the 1572 fitted sweeps and the fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | differences exceed scatter | departs | B-01, B-03; Topic 3 |
| P-2 | typical values and spread | departs | B-05, B-09; Topic 5 |
| P-3 | exclusions disclosed | complies | A-03 |
| P-4 | alternatives measured | departs | F-01, E-03; Topic 3 |
| P-5 | control without effect | departs | Topic 3 |
| P-6 | conclusions match results | departs | B-01, B-10, G-03 |
| P-7 | numbers recomputable | departs | B-06; Fig. 5 reproduces |
| P-8 | figures show what is said | departs | C-02, C-04 |
| P-9 | uncertainties on headline numbers | departs | B-05, B-09 |
| P-10 | same fit treatment across states | departs | D-01, D-03; Topic 4 |
| P-11 | fit quality shown | departs | C-04 |
| P-12 | deposition parameters reported | departs | A-01, A-02 |
| P-13 | film effects tested where they act | departs | E-02, E-03 |
| P-14 | same-area AFM and control | departs | F-04 |
| P-15 | redistribution quantified | departs | F-04, F-05 |
| P-16 | data and code available | departs | Topic 7 |
| P-17 | processing described, raw shown | complies | A-03, Fig. S4 |
| P-18 | calibration described | not enough detail to tell | Topic 1 |
| P-19 | same samples everywhere | departs | A-04 |

## Effect on verdicts

No verdict changed.
