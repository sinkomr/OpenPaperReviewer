# Phase 5: Methods deep-dive

## Topic 1: Superconducting-state EPI reconstruction

**What the paper does.** Takes d²V/dI² of one ab contact, draws a background from 8 meV and the whole curve from 0 to 8 mV, imposes a zero total integral, and integrates (Figs. 2, 3).

**What standard practice requires.** The regime of the contact checked, and structure of non-spectral origin separated from phonon structure, for example by temperature and field dependence [C-003, C-009].

**Assessment.** Gap. The sharp peaks above about 12 meV are visible in the raw trace, which is sound. The background has a maximum at 11 meV although the paper requires a structureless one; the low-energy part is drawn; no normal-state trace is shown.

**Claims affected.** A-05, A-06, B-01, B-02.

**What would close it.** Normal-state or high-field spectra, alternative backgrounds, and a masked 0-8 meV region.

## Topic 2: Two-phonon assignment

**What the paper does.** Plots a convolution of a model phonon density of states (Fig. 3).

**What standard practice requires.** A quantitative prediction of shape and weight [C-001 shows the question was open].

**Assessment.** Gap. No weight, matrix element or residual; the shape misses the 49 meV minimum and the 59 meV peak.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** A second-order calculation and measured dependences of the high-energy peaks.

## Topic 3: Contact characterization and selection

**What the paper does.** Estimates d from Wexler's formula; shows one contact per orientation; says the best of several reproducible spectra is presented (p. 6).

**What standard practice requires.** Contact numbers, resistances and selection rule (P-17).

**Assessment.** Gap. Eq. 2 as printed gives 3.7 nm, not 6.33 nm. Numbers of contacts and exclusion rules are not given. [C-001] shows one contact at two resistances, and [21] a second, NbSe2-NbSe2 contact [C-012], which is some support for reproducibility of the features.

**Claims affected.** A-03, A-04, B-10, C-05, E-01.

**What would close it.** A table of all contacts measured, with resistances and what each shows.

## Topic 4: BTK fitting

**What the paper does.** Multi-term BTK with Dynes broadening; scaling factor and normal resistance inferred from the fit (pp. 4, 9).

**What standard practice requires.** A measured normal-state resistance, amplitude within the model bound, parameter uncertainties [C-010, C-003].

**Assessment.** Gap. The fits are reproducible from the printed parameters (ab: SF 1.02; c: SF 1.95, recomputed here), which is a strength of the reporting. No uncertainties or uniqueness tests; SF 1.9 is kept for c while 1.39 is used to reject a two-gap ab fit.

**Claims affected.** C-01, C-04, C-05, C-08, E-02, E-04.

**What would close it.** Measured normal-state dV/dI, error maps and temperature series.

## Topic 5: Assignment of fitted terms to directions and mechanisms

**What the paper does.** Reassigns the c contact's third term to the ab plane, merges others, and invokes proximity and pressure effects (pp. 12-14).

**What standard practice requires.** Each mechanism tested by a measurement whose outcome differs from the alternative (P-9).

**Assessment.** Gap. None of the mechanisms is tested; the earlier explanation of the same curve by CDW phonons [C-002] is not addressed.

**Claims affected.** D-03, D-04, D-05, D-06, E-02, E-03.

**What would close it.** Temperature dependence, other counter-electrodes, matched contacts in both orientations.

## Topic 6: Availability and consistency

**What the paper does.** No data or code statement. Parameters are printed in captions and Table 1.

**What standard practice requires.** Data for the main results or a reason why not (P-1).

**Assessment.** Gap for data; sound for fit parameters. Z3 is 0.985 in Fig. 8 and 0.99 in Table 1, and T is 1.65 K here against 1.7 K in [C-002]; neither matters.

**Claims affected.** none.

**What would close it.** Deposit of the d²V/dI² traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Processing repeatable | departs | Topic 1 |
| P-3 | Same samples and values | complies | A-01; Topic 6 |
| P-4 | Numbers recompute | departs | A-03 |
| P-5 | Figures match text | departs | B-02, B-06 |
| P-6 | Separate data are separate | complies | Figs. 2-10 show one ab and one c contact; reuse of the c data from [5] is disclosed |
| P-7 | Null comparison | departs | B-10 |
| P-8 | Protection against expectation | departs | A-05 |
| P-9 | Alternatives tested | departs | Topics 2, 5 |
| P-10 | Tier-3 evidence | departs | B-05, C-05 |
| P-11 | Independent evidence | departs | B-09, E-01 |
| P-12 | Conclusions match results | departs | E-03, E-04 |
| P-13 | Values beyond limits | departs | E-04 |
| P-14 | Processing parameters | departs | Topic 1 |
| P-15 | Raw data shown | complies | Fig. 2a |
| P-16 | Robustness to processing | departs | A-06 |
| P-17 | Number and selection of contacts | departs | Topic 3 |
| P-18 | Uncertainties | departs | Topic 4 |
| P-19 | Regime checked by EPI spectrum | not enough detail to tell | B-01 |
| P-20 | Critical current and heating excluded | departs | E-04 |
| P-21 | Amplitude within BTK bound | departs | E-04 |
| P-22 | Fit uniqueness | departs | C-05 |
| P-23 | Temperature or field dependence | departs | Topics 1, 2 |

## Effect on verdicts

No verdict changed.
