# Methods deep-dive

## Topic 1: Porosity from punch descent

**What the paper does.** Eqs. (3.1)-(3.8): porosity history from punch descent, anchored on the Archimedes porosity and final height; blank punch run subtracted (Sec. 3.3).
**What standard practice requires.** Blank correction and an anchor on an independent density, both done.
**Assessment.** Sound algebra and design. Gaps: the blank curve is not shown; one Archimedes value per run, no uncertainty.
**Claims affected.** B-02, B-03.
**What would close it.** Plot d0(t); give the uncertainty of the final porosity.

## Topic 2: Rate extraction and fitting

**What the paper does.** Numerical differentiation of d(t); cubic lines on log-log Fig. 6; w read per run.
**What standard practice requires.** Stated differentiation window, fit range, method and uncertainty.
**Assessment.** Gap. The punch record is visibly quantized (Fig. 5 steps) and none of these choices is stated. A check here on digitized points supports exponents near 3. The rate unit is wrong by a factor of 60 (C-03).
**Claims affected.** C-02, C-03.
**What would close it.** Describe the processing and release d(t).

## Topic 3: Stress exponent and activation energy

**What the paper does.** Two loads, three temperatures, one run each; two-point slopes (Figs. 13, 14).
**What standard practice requires.** Three or more stress levels or rate-jump tests; propagated uncertainty. Unverified judgement, no benchmark opened.
**Assessment.** Gap. Arithmetic is right; power-law form and reproducibility are untested; the 10 % uncertainty for Q is wrong (C-07).
**Claims affected.** C-04, C-06, C-07.
**What would close it.** Repeat runs, more loads, propagated errors.

## Topic 4: Temperature

**What the paper does.** Pyrometer in a hole in the top punch (Sec. 3.3).
**What standard practice requires.** A stated calibration and estimate of sample-to-pyrometer offset.
**Assessment.** Gap: neither is given. Affects absolute temperature and, through interval differences, Q.
**Claims affected.** B-05, C-06.
**What would close it.** A thermocouple or melting-point check in the same die.

## Topic 5: Microstructure analysis

**What the paper does.** Thermal etching 150 K below the pressing temperature for 2 h, manual tracing, chord distributions (Sec. 3.4).
**What standard practice requires.** Counts of grains and fields, and uncertainties; intercept-to-size conversion with a stated shape factor [C-002].
**Assessment.** The stereology and the tracing workflow (Fig. 9) are shown clearly. Gaps: no counts, one sample per condition, no start-point grain size, and possible change during etching of porous samples is not addressed. Tabulated chord lengths are hard to reconcile with several micrographs, and one entry disagrees with Figs. 11b, 12a (D-02).
**Claims affected.** D-01, D-02, D-03.
**What would close it.** Grain maps, counts, several fields, repeats.

## Topic 6: Models against data

**What the paper does.** Linear, power-law and viscoelastic-plastic models (Sec. 2, 5.5, 5.6).
**What standard practice requires.** Evaluate a model at the measured conditions before saying it explains them.
**Assessment.** The hollow-sphere algebra recomputes correctly. Gap: no model curve is compared with any data; with the quoted CRSS the plasticity model does not raise the exponent at the experimental loads for n = 1.5-3, and its activation-energy argument omits a term.
**Claims affected.** A-01, A-06, E-06, E-07, E-08.
**What would close it.** Numerical solution of Eqs. (5.13), (5.20) plotted on Figs. 6, 13 and 14.

## Topic 7: Consistency and availability

**What the paper does.** Data "on request".
**Assessment.** Gap. Inconsistencies: Table 1 against Table 3 and Fig. 7 (B-06); rate units (C-03); Table 5 against Figs. 11b, 12a (D-02); Fig. 6 caption (C-09); "X2c", "mm" for micrometres on pp. 22 and 26; duplicate panel letter g in Fig. 7.
**Claims affected.** B-06, C-03, C-09, D-02, F-05.
**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | uncertainty propagation | departs | C-07, Topic 3 |
| P-3 | temperature calibration | not enough detail to tell | Topic 4 |
| P-4 | blank runs shown | not enough detail to tell | B-03 |
| P-5 | alternatives tested | departs | E-01 to E-05 |
| P-6 | processing described | departs | Topic 2 |
| P-7 | conclusions match results | departs | A-01, E-06, E-07 |
| P-8 | values against limits | departs | E-04, E-09 |
| P-9 | consistency of samples, units | departs | Topic 7 |
| P-10 | derived numbers recompute | departs | C-03, C-07, A-06 |
| P-11 | independent samples | departs | Topic 3, D-01 |
| P-12 | grain-size statistics | departs | Topic 5 |
| P-13 | growth separated from porosity | departs | D-03 |
| P-14 | more than two stress levels | departs | C-04 |
| P-15 | model at experimental stresses | departs | E-06 to E-08 |

## Effect on verdicts

No verdict changed.
