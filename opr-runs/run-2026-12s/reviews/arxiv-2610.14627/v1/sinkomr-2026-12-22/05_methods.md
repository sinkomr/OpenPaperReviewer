# Phase 5: Methods deep-dive

## Topic 1: energy resolution and NbSe2 reference

**What the paper does.** 40 mK STM; Dynes fit to NbSe2 with an anisotropic gap (p. 3, Fig. 1c).

**What standard practice requires.** A stated modulation amplitude and effective electron temperature (unverified judgement).

**Assessment.** Gap. kB Teff equals the base temperature and resolution is not quantified. The NbSe2 reference itself is a sound step.

**Claims affected.** A-02, A-03, B-02.

**What would close it.** Resolution measured on a reference superconductor; fit uncertainties.

## Topic 2: chemical-potential determination

**What the paper does.** Marks E_C on wide-range spectra (Figs. 2d,e; 3d,e).

**What standard practice requires.** A stated criterion, uncertainty, and a check that other features move with it (unverified judgement).

**Assessment.** The sign of the change is well shown by line cuts. The 7QL values are not: sharp features move 15-19 meV against 51 meV between the E_C marks. Wide-range and gap spectra in Fig. 2 are on different lines.

**Claims affected.** C-04, E-01.

**What would close it.** A stated E_C rule and co-located spectra at many points.

## Topic 3: sampling and controls

**What the paper does.** One film of each special type; two representative spectra each, plus line cuts.

**What standard practice requires.** Numbers of films, tips and positions, and how examples were chosen (unverified judgement).

**Assessment.** Gap for the dependence claim; the line cuts are a strength.

**Claims affected.** C-06, E-02, F-03.

**What would close it.** Statistics of peak weight against band position.

## Topic 4: the slab BdG simulation

**What the paper does.** Eqs. (1)-(14), pp. 4-5.

**What standard practice requires.** Particle-hole symmetric BdG, all parameters stated, measured inputs fixed [C-007].

**Assessment.** The normal-state model is fully parameterised and reproducible. Gaps: Eq. (11) misprinted; pairing amplitude, η and k-sampling not stated; Ld changes with thickness without a rule.

**Reviewer's reproduction (calculation).** Slab Hamiltonian of Eqs. (1)-(10) with Nz = 25 or 35, corrected BdG form, pairing Δ(z) of Eq. (12) with unit amplitude, top-layer particle weight, Gaussian η = 0.07-0.09 (chosen here), states within 60 model units of E_F projected at each k, 16 angles (8 for the Ld refit) over 120°. Checks: the Dirac point falls 304 below E_C = -728 as in Fig. 4(a), and at Ld = 26/34 the peaks fall at 0.64-0.66 and 0.34-0.38 as in Figs. 4-5. Outer and inner feature energies (negative side, units of the axis):

| Film, μ-E_C | single gap | Eq. 15 with 1.47, 0.53 | Eq. 15 with 0.945, 0.341 | data |
|---|---|---|---|---|
| 5QL, 38 (measured) | 0.66, 0.38 | 1.24, 0.62 | 0.82, 0.44 | 0.63, 0.35 |
| 5QL, 60 (measured) | 0.66, 0.38 (weak) | 1.26, 0.62 | 0.84, 0.44 | 0.60, none |
| 7QL, 29 (measured) | 0.60, 0.34 | 1.18, 0.56 | 0.78, 0.40 | 0.65, 0.27 |
| 7QL, 80 (measured) | 0.64, kink only | 1.20, 0.56 | 0.80, 0.40 | 0.65, 0.27 |

Eq. 15 columns use f evaluated with π k·e equal to the lattice phase k·e, the convention that reproduces Fig. 6 (1.2, 0.6); reading k in radians inside cos(πk) gives 1.16-1.22 and 0.44-0.50 for the first and 0.78-0.82 and 0.32-0.36 for the second. With 0.945, 0.341 and Ld = 20 (5QL) or 26 (7QL), the outer peak is 0.66-0.72 and the inner 0.28-0.32 (7QL at 29 meV: 0.66 and 0.28, against 0.65 and 0.27 measured).

These numbers depend on the reviewer's choices of η and sampling; differences of about 0.04 are not meaningful. This is a reimplementation, not the authors' code.

**Claims affected.** D-01, D-02, D-03, E-01, E-03, E-04.

**What would close it.** Code release, corrected Eq. (11), stated parameters.

## Topic 5: the test of inherited anisotropy

**What the paper does.** Eq. (15) and Fig. 6.

**What standard practice requires.** Test the alternative as stated, with amplitudes from the fit and free parameters refitted (unverified judgement).

**Assessment.** Gap, decisive: amplitudes 1.55 times the formula values; f isotropic through fourth order in k; Ld not refitted.

**Claims affected.** E-03, E-04, E-06.

**What would close it.** Rerun with consistent amplitudes and a true angular term.

## Topic 6: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and code, or a reason.

**Assessment.** Gap.

**Claims affected.** E-01, E-03.

**What would close it.** Deposit spectra, line cuts and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code or full description | departs | Topic 4 |
| P-3 | Uncertainties on quantities | departs | A-03, C-04 |
| P-4 | Uncertainty propagation | departs | C-04 |
| P-5 | Energy calibration | not enough detail to tell | Topic 1 |
| P-6 | Null comparison | departs | C-06 |
| P-7 | Blinding or fixed analysis | not applicable | exploratory spectroscopy |
| P-8 | Alternatives tested | departs | E-02 |
| P-9 | Processing described | departs | overlay scaling unstated; Topic 4 |
| P-10 | Raw data shown | complies | Figs. 2-3 |
| P-11 | Features robust to processing | complies | B-01 |
| P-12 | Evidence proportional | departs | E-03 |
| P-13 | Independent evidence | departs | E-02 |
| P-14 | Conclusions match results | departs | F-01, F-03 |
| P-15 | Within established limits | departs | Fig. 6 outer peaks near 1.2 meV approach NbSe2's own; E-03 |
| P-16 | Consistent values | departs | E-03, F-02 |
| P-17 | Recomputable numbers | departs | E-03 |
| P-18 | Figures match text | departs | C-01, A-03 |
| P-19 | Separate data and sampling | not enough detail to tell | Topic 3; panels show distinct data |
| P-20 | Resolution measured | departs | A-02 |
| P-21 | Rigid shift check | departs | C-04 |
| P-22 | Co-located spectra | departs | C-03 |
| P-23 | Tip and setpoint | departs | B-01 |
| P-24 | BdG symmetry as written | departs | D-01 |
| P-25 | Measured inputs used | departs | E-01 |
| P-26 | Free parameters justified | departs | D-02 |
| P-27 | Alternative implemented | departs | E-03 |

## Effect on verdicts

No verdict changed.
