# Methods deep-dive

## Topic 1: Spin-polarized STM and tip calibration
**What the paper does.** Etched Ni and Cr tips, checked on Fe1+xTe stripes (ED Fig. 4); clean-surface gaps compared (ED Fig. 3).
**What standard practice requires.** Verification of spin sensitivity and field response on a reference magnetic surface (reviewer's judgement of field practice; C-020 is a review of SP-STM principles and methods).
**Assessment.** Sound for sign and switching behaviour. Gap: the apex polarization is not measured, so the absolute polarization cannot be normalized, and calibration after the voltage pulse is not reported.
**Claims affected.** C-04, D-05.
**What would close it.** A polarization measurement on a reference surface before and after each data set.

## Topic 2: Setpoint, contrast and uncertainties
**What the paper does.** Stabilizes at -10 mV and compares ±20 mT spectra; checks at 15 K that no contrast remains (Fig. 2f).
**What standard practice requires.** Setpoint compensation of the normal-state polarization [C-001].
**Assessment.** Sound control. Gap: no uncertainties, and different data sets give 36%, 31% and 16-26% against a quoted 38%.
**Claims affected.** B-06, C-02.
**What would close it.** Repeated pairs with mean and spread.

## Topic 3: Field sweeps and hysteresis
**What the paper does.** Maps at each field, intensity averaged in a circle, one forward and backward cycle shown per tip state.
**What standard practice requires.** Repeated cycles and a control for hysteresis of the applied-field response itself; pinned vortices give hysteresis [C-003], and vortices can stay trapped in this material after field training [C-009, which found its own Kerr remanence not dominated by them].
**Assessment.** Mapping at every field is a sound guard against drift. Gap: no nonmagnetic-tip sweep, no repeated cycle, no variation of sweep range, rate or tip height.
**Claims affected.** D-01, D-04, D-08, D-09, E-05, F-04.
**What would close it.** The sweeps listed in section 8 of the synthesis.

## Topic 4: Discrimination from trivial states
**What the paper does.** Relies on the spin contrast and on cited field robustness; one finite-energy YSR control (ED Fig. 5).
**What standard practice requires.** A test whose outcome differs between the candidates, under its stated assumptions [C-001, C-002].
**Assessment.** Gap: no trivial zero-energy state is measured; the premise is a result of a spin-conserving impurity model, not tested with spin-orbit coupling.
**Claims affected.** E-01, F-01, F-03.
**What would close it.** The same protocol on a trivial zero-energy state, plus an independent Majorana signature.

## Topic 5: Sample numbers and selection
**What the paper does.** Studies C4-symmetric interstitials that show a peak; one with Ni, another with Cr.
**What standard practice requires.** Number examined, number selected, number reproducing the effect (unverified judgement).
**Assessment.** Gap: counts are not given.
**Claims affected.** B-03, F-01, F-04.
**What would close it.** A table of impurities, tips and outcomes.

## Topic 6: Processing and calculations
**What the paper does.** Branch-exchange symmetrization and a tanh product (Fig. 3c); raw loop shown; lattice model (ED Fig. 10); DFT anisotropy.
**What standard practice requires.** Stated normalization and formulas; for anisotropy, spin-orbit coupling and a switching model [C-021, unverified].
**Assessment.** Raw data shown (sound). Gaps: normalization of Fig. 3c, model size and coherence length, spin-orbit coupling in DFT, and the 1.3 T arithmetic.
**Claims affected.** D-02, E-04, E-07.
**What would close it.** Formulas, parameters and code.

## Topic 7: Availability
**What the paper does.** "Data available upon request"; source data said to be provided, not on arXiv; no code.
**What standard practice requires.** Deposited data and code.
**Assessment.** Gap for this version.
**Claims affected.** None changed.
**What would close it.** A repository with maps, spectra and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | consistent values | departs | C-02, D-07, E-07 |
| P-3 | figures show the text | complies | C-01, D-01; B-05 |
| P-4 | control without effect | departs | B-06, F-03; Topic 3 |
| P-5 | alternatives measured | departs | F-02, E-05 |
| P-6 | evidence for tier 3 | departs | F-01, F-04 |
| P-7 | processing described | not enough detail to tell | D-02; Topic 6 |
| P-8 | sample numbers and repeats | departs | B-03; Topic 5 |
| P-9 | scatter and effect sizes | complies | D-01, D-04 |
| P-10 | uncertainties and calibration | departs | Topic 2 |
| P-11 | tip calibration | complies | A-05, A-06; Topic 1 |
| P-12 | setpoint and tip polarization | departs | B-06, C-04 |
| P-13 | zero-energy YSR excluded | departs | E-01, F-02 |
| P-14 | trapped-flux control | departs | E-05; Topic 3 |
| P-15 | coupling dependence of bias | departs | D-08, D-09 |

## Effect on verdicts

No verdict changed.
