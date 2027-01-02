# Methods

## Topic 1: a.c. elastocaloric measurement and frequency regime

**What the paper does.** 10 Hz and 613 Hz sweeps every 0.1 K (Secs. II B, III); a lumped model (Fig. 3, Appendix A).

**What standard practice requires.** A frequency sweep showing the regime used, at representative temperatures and strains [C-003] [C-004].

**Assessment.** Sound in design; gap in disclosure. The ratio A ≈ 0.054 implies f1 ≈ 190 Hz, so 10 Hz is safely below the corner. No measured frequency sweep is shown.

**Claims affected.** A-02, A-03, A-05.

**What would close it.** Measured amplitude and phase against frequency at a few (T, ε).

## Topic 2: absolute calibration

**What the paper does.** k = Q/ΔT; n and γ1 from a Fermi-liquid fit; zero-strain entropy from separate calorimetry (Secs. II C-D).

**What standard practice requires.** Every constant entering the scale, its source and an error budget [C-007].

**Assessment.** Gap. ∂s11^-1/∂T, γ, β, c(0,T), thermometer gains and the amplitude convention are absent. Strength: the fit window has a known answer, and using one thermocouple for both k and the oscillation makes its sensitivity cancel in the product Ts·k, provided the gains are calibrated (a derivation of this review: Ts = V_ac/S and k = Q S/V_dc).

**Claims affected.** A-01, B-01, B-02, B-03, E-01.

**What would close it.** A table of constants with uncertainties and one worked point from voltage to entropy derivative.

## Topic 3: consistency of scale between figures

**What the paper does.** Figs. 4 and 5a show raw signal; Figs. 6, 8, 9 show calibrated quantities.

**What standard practice requires.** That the calibrated values follow from the raw ones by the stated equation.

**Assessment.** Gap. With the stated n, k and f, Figs. 4 and 9 differ by a factor of about 1.8 to 2.0 (2 and 4 K). Figs. 8 and 9 agree when Fig. 8 is read per 0.1 % strain. Fig. 9 agrees with Ref. [12] at 4 to 4.5 K [C-001], and the jump in Fig. 10b at -0.19 % stays close to the zero-strain input (assuming it barely changes there), so the unreconciled factor more likely sits in the plotted raw signal convention or the printed n than in Figs. 9-10. That is an inference, not a demonstration.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** State conventions; correct whichever number is wrong.

## Topic 4: processing: mapping, filtering, integration, differentiation

**What the paper does.** Linear map per isotherm plus Savitzky-Golay filtered residual (Eq. 5), integration in strain, derivative in T; dashed guides in Fig. 10.

**What standard practice requires.** Filter parameters, the discarded residual, and stability of the results under parameter changes [C-007].

**Assessment.** Mapping idea sound and the residual B is shown. Gap: no filter parameters, B - BF not shown, no robustness test, derivative scatter not turned into error bars.

**Claims affected.** C-02, D-04, E-01, E-04, E-05.

**What would close it.** Parameters, B - BF, and Fig. 10 for several windows.

## Topic 5: uncertainty, samples and replication

**What the paper does.** Uncertainties on n and γ1 only; one crystal for the elastocaloric data.

**What standard practice requires.** Uncertainty on headline quantities, carried through [C-007].

**Assessment.** Gap: no band on Figs. 6 to 10 and no number with the 0.01 % offset or the magnetic jump.

**Claims affected.** B-02, D-04, D-07, E-05, E-06.

**What would close it.** Propagated errors; a second crystal for the jump comparison.

## Topic 6: phase-transition inferences

**What the paper does.** Uses Eq. 14 for the Tc maximum and reads the absence of features as absence of transitions.

**What standard practice requires.** A stated detection limit and attention to what the derivative cannot see.

**Assessment.** Gap: a strain-independent second-order transition gives no step in ∂s/∂ε.

**Claims affected.** D-06, D-09.

**What would close it.** Injection test giving the smallest recoverable anomaly.

## Topic 7: availability

**What the paper does.** Points to a data deposit (Ref. [27]); no code.

**What standard practice requires.** A working identifier and the analysis code or full description.

**Assessment.** Gap: the DOI returned 404 on 2026-12-26.

**Claims affected.** F-01.

**What would close it.** Release data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | F-01; Topic 7 |
| P-2 | uncertainties on headlines | departs | Topic 5 |
| P-3 | errors propagated | departs | A-01; Topic 2 |
| P-4 | calibration described | departs | Topic 2 |
| P-5 | control or null | complies | Fermi-liquid window, B-01 |
| P-6 | alternatives measured | departs | E-07, D-05 |
| P-7 | processing parameters | departs | C-02 |
| P-8 | raw data shown | complies | Figs. 4, 5a |
| P-9 | robust to processing | not enough detail to tell | Topic 4 |
| P-10 | tier-3 evidence | departs | D-06 |
| P-11 | independent lines | not enough detail to tell | A-01, E-06 |
| P-12 | conclusions match results | departs | D-06, D-07, E-06 |
| P-13 | values recomputable | departs | B-01; Topic 3 |
| P-14 | figures labelled with units | departs | B-03, C-02 |
| P-15 | number of samples | complies | Sec. II A |
| P-16 | scatter and guides marked | complies | Fig. 10 caption; E-05 |
| P-17 | frequency regime shown | not enough detail to tell | Topic 1 |
| P-18 | k conditions and amplitude convention | departs | B-01 |
| P-19 | independent constant stated | departs | A-01; Topic 2 |
| P-20 | strain-independent transition case | departs | D-06 |

## Effect on verdicts

No verdict changed.
