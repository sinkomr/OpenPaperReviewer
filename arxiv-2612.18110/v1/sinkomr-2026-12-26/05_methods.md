# Phase 5: Methods deep-dive

## Topic 1: Powder neutron diffraction and the two-site test

**What the paper does.** Simultaneous refinement of two HRPT patterns at 20 K (1.15 and 1.89 Å); 1.8 K data compared by difference (Sec. III, Fig. 1, Table I).

**What standard practice requires.** Parameters, correlations and fit statistics for every model that is accepted or rejected, including displacement parameters (McCusker et al. [C-013], not opened; unverified judgement).

**Assessment.** The single-site fit is sound (Rwp 6.5 %, RB 2.1 %) and neutron contrast resolves Al/Mg. Gap: the rejected two-site model is not documented, displacement parameters are missing, no detection limit is given, and the trial position (1.59 Å from Al) is not the published one (2.62 Å) [C-002].

**Claims affected.** A-04, A-05, A-06.

**What would close it.** Refinement at the Ref. 15 coordinates with the occupancy free, a simulated detection limit, or a pair-distribution-function analysis.

## Topic 2: Heat capacity and the level scheme

**What the paper does.** PPMS with dilution insert; LaMgAl11O19 baseline from Ref. 13; power-law fit below 2 K; one-gap estimate of the peak position.

**What standard practice requires.** A proposed level scheme is compared with magnitude, temperature dependence and entropy, not the peak position alone [C-003].

**Assessment.** The measurement reaches 0.2 K and the single-hump and near-T^2 behaviour are clear. Gap: the split-singlet comparison uses Tmax only. My estimates: two-level height 0.74 against 0.32 J/mol K^2; a Gaussian splitting distribution with the INS centre and quoted 2 meV width gives Cm ∝ T^1.3 and 16 times the measured Cm at 0.2 K (T^1.9 and 3 times for 1.1 meV, so this depends on the width); its peak height stays too large (0.50 to 0.63); entropy to 15 K is 3.2 J/mol K (56 % of R ln 2). The field dependence below 3 K is not analysed. Exchange is neglected in these estimates.

**Claims affected.** C-07, C-10, F-05.

**What would close it.** Cm(T,H) and S(T) fitted with a stated distribution and exchange.

## Topic 3: muSR modelling

**What the paper does.** ZF spectra fitted with a Kubo-Toyabe or Gaussian-broadened Gaussian times exponential; LF spectra shown, not fitted.

**What standard practice requires.** ZF and LF described by one model so that static and dynamic parts are separated.

**Assessment.** Data quality and temperature coverage are good; absence of long-range order is secure. Gap: the model is ambiguous, its width parameter unreported and LF unfitted. The missing tail recovery is not by itself a test of freezing, and 'small' quasi-static part holds for field strength only. Check of my own: a Monte Carlo of muon spins precessing in Gaussian static fields (width 30 G per component, plus longitudinal field, 1e5 samples), multiplied by exp(−0.19 t), gives asymmetry at 1 µs of 0.040, 0.059, 0.121, 0.172 and 0.204 for 0, 20, 50, 100 and 400 G (A0 = 0.25). Fig. 6a at 1 µs reads about 0.055, 0.085, 0.14, 0.19 and 0.235. Holding λ fixed in field understates the high-field levels, as expected.

**Claims affected.** D-02, D-03, D-07, D-10, F-07.

**What would close it.** A global ZF+LF fit with a dynamical Kubo-Toyabe or two-component model.

## Topic 4: INS background, polarization analysis and line shape

**What the paper does.** DNS commissioning data; Q-integrated cuts 0.8 to 2.3 meV; four Gaussian analyses.

**What standard practice requires.** A background-free XYZ combination [C-012]; fit windows wider than the fitted width or a free background; Q dependence for a single-ion assignment [C-004].

**Assessment.** Sound: polarization analysis and temperature dependence show a magnetic signal; the centre is stable. Gaps: the estimator keeps half of any polarization-independent background; three fits have no background term (the detailed-balance one removes temperature-independent background by construction); FWHM 2 meV exceeds the 1.5 meV window (my refit: 0.9 to 2.1 meV for flat backgrounds 5 to 0 units; background-free reading of Figs. 7e to 7g about 1.1 meV); no Q analysis; no empty-can measurement is described.

**Claims affected.** E-06, E-08, E-09.

**What would close it.** 2SFx − SFy − SFz, free-background and damped-oscillator fits, I(Q) against the form factor.

## Topic 5: Susceptibility analysis and internal consistency

**What the paper does.** CW fits at high and low temperature; a "two-level CEF" fit; text on ZFC/FC.

**Assessment.** The low-T fit reproduces. The high-T moment (4.42 µB) disagrees with the plotted line (3.81 µB); ZFC/FC curves are not shown; the CEF model is not specified; the Arrhenius sign is wrong; the 30 kOe data do not reach 0.2 K.

**Claims affected.** B-01, B-02, B-05, C-03, D-04.

**What would close it.** Corrected text and formulas; plotted ZFC/FC; model parameters.

## Topic 6: Sample, reproducibility and data availability

**What the paper does.** One powder batch for all techniques; no data or code statement; XRD pattern not shown.

**Assessment.** Using one batch for all probes is a strength for comparing them. Gap: no data availability, no sample-to-sample check, no chemical analysis, although the literature suggests sample dependence (single humps against a double hump).

**Claims affected.** A-01, C-02.

**What would close it.** Deposited raw data and reduction scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | D-02, B-05 |
| P-3 | uncertainties and origin | departs | C-05; Topic 4 |
| P-4 | assumptions propagated | departs | E-08 |
| P-5 | controls (La analogue, high T) | complies | C-01, E-01 |
| P-6 | alternatives tested | departs | E-09, A-05 |
| P-7 | robustness to processing | departs | Topic 4 |
| P-8 | processed data shown | departs | A-01, B-01, E-03 |
| P-9 | conclusions match results | departs | D-07, F-07 |
| P-10 | independent evidence | complies | A-10, C-01, D-06 for order |
| P-11 | values within limits | departs | B-02 |
| P-12 | internal consistency | departs | B-02, C-03, D-04 |
| P-13 | separate panels, separate data | complies | no repeated panel seen |
| P-14 | samples and scatter | not enough detail to tell | one batch; Topic 6 |
| P-15 | choices disclosed | departs | A-04, C-09 |
| P-16 | two-site Rietveld test | departs | Topic 1 |
| P-17 | XYZ separation | departs | E-06 |
| P-18 | muSR static/dynamic | departs | Topic 3 |
| P-19 | full heat-capacity test | departs | C-07 |
| P-20 | Q dependence | departs | E-09 |

## Effect on verdicts

Phase 5 changed no verdict.
