# Methods deep-dive

## Topic 1: Conversion from transferred fraction to spectral function

**What the paper does.** Peak-only drive scan, two-parameter saturation fit (Eq. 2) with an abscissa built from the FDA prediction, pointwise inversion, Eq. (3) assuming a narrow probe (Sec. III, App. B).

**What standard practice requires.** Linear response, where transfer follows Fermi's golden rule [C-012], or a validation of the nonlinear inversion across the line shape.

**Assessment.** Gap. The algebra of Eq. (3) is consistent (checked against the Fig. 4 axis). The collapse is approximate (Figs. 3, 8), the inversion diverges at alpha = C0 = 0.62 to 0.64 while data reach that level, and no weak-drive spectrum checks it.

**Claims affected.** B-03 to B-07, C-01, F-01.

**What would close it.** Weak-drive and strong-drive spectra at the same setting, overlaid after correction; C0 and C1 uncertainty propagated.

## Topic 2: Thermal equilibrium before ejection

**What the paper does.** One hold-time series at 1/(kF a) = 0.48 (Fig. 2).

**What standard practice requires.** The injection–ejection relation assumes an equilibrated initial state [C-006].

**Assessment.** Gap: no converged pair of long holds is shown, and holds at other interactions, atom loss and heating are not reported. The companion Letter lists holds of 3 to 15 ms [C-009].

**Claims affected.** B-01, B-02, D-01, E-04.

**What would close it.** Hold-time series with Cs number and temperature.

## Topic 3: Calibration and systematics of line positions

**What the paper does.** Resonance near 888.6 G; 1/(kF a) uncertainties in legends; EF band; skewed-Gaussian peak fits.

**What standard practice requires.** An error budget for field, bare frequency and light shifts [C-001].

**Assessment.** Partly sound: field, EF and resonance pole are characterised in the companion paper [C-001], and the final-state shift is negligible [C-010]. Gap: no bound on a Raman shift of the bare Cs transition while Ω0 is raised from 4.2 to 12.8 kHz, and no error budget on Eexp − EFDA.

**Claims affected.** D-01, D-02, D-03, E-04.

**What would close it.** Bare-transition frequency at each Raman intensity used; peak position against intensity.

## Topic 4: Comparison of theory with data

**What the paper does.** Overlaid curves and an EF band; no agreement statistic. The mass-gap residual is at T = 0 while the data residual is at T/TF = 0.2 (Fig. 10a).

**What standard practice requires.** Residuals with uncertainties and like-for-like conditions.

**Assessment.** Sound for the qualitative line shape; gap for the quantitative claims of agreement and of a sharp change.

**Claims affected.** C-03, C-09, D-03, D-04, E-02.

**What would close it.** Residual plots; finite-temperature mass-gap results through the same pipeline.

## Topic 5: Sample characterisation and temperature series

**What the paper does.** Density, EF, T and nCs/nLi (Sec. II, App. C, E).

**Assessment.** Sound: the numbers agree with each other and with the companion paper [C-001]; the wording "approximately constant" for the density ratio is wrong.

**Claims affected.** A-02, A-03, A-06, A-07.

**What would close it.** Correct the sentence.

## Topic 6: Data, code and replication

**What the paper does.** Single realizations plotted as points; no data or code availability statement; rolling means in Figs. 2, 6, 12.

**What standard practice requires.** Data and code available, or a stated reason.

**Assessment.** Gap. Unprocessed alpha is shown, which is good, but the number of realizations per setting, exclusion rules, rolling-mean width, fit windows and code are not given.

**Claims affected.** B-10, F-01.

**What would close it.** A data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6; F-01 |
| P-2 | Code and analysis detail | departs | Topic 6 |
| P-3 | Uncertainties stated | departs | Topic 4; D-01 |
| P-4 | Uncertainties propagated | departs | Topic 3; B-05 |
| P-5 | Calibrations described | not enough detail to tell | Topic 3 |
| P-6 | Control for deviation | departs | D-03 |
| P-7 | Protection against expectation | not enough detail to tell | D-01 |
| P-8 | Alternatives tested | departs | D-03 |
| P-9 | Processing described | departs | B-08; Topic 6 |
| P-10 | Unprocessed data shown | complies | Figs. 4, 7 |
| P-11 | Robust to processing | departs | B-10; Topic 1 |
| P-12 | Evidence for crossover | departs | D-03 |
| P-13 | Independent evidence | departs | D-03, D-07 |
| P-14 | Conclusions match results | departs | C-09 |
| P-15 | Values beyond limits | complies | A-05; transferred fractions below 1 |
| P-16 | Values agree across sections | departs | A-06, B-05, D-08 |
| P-17 | Numbers recomputable | complies | A-07, B-11; B-12 is a notation error |
| P-18 | Figures match text | departs | B-05, D-04, E-02 |
| P-19 | Separate data separate | complies | no repeated traces seen at the resolution viewed |
| P-20 | Sample size stated | departs | Topic 6 |
| P-21 | Agreement quantified | departs | Topic 4 |
| P-22 | Exclusions disclosed | not enough detail to tell | Topic 6 |
| P-23 | Scatter fits method | complies | Figs. 3–7 |
| P-24 | Conversion validated | departs | Topic 1 |
| P-25 | Light shifts bounded | not enough detail to tell | Topic 3 |
| P-26 | Equilibrium converged | departs | Topic 2 |
| P-27 | Final-state interaction | complies | A-05 |
| P-28 | 1/(kF a) uncertainty propagated | departs | Topic 3; D-02 |

## Effect on verdicts

No verdict changed.
