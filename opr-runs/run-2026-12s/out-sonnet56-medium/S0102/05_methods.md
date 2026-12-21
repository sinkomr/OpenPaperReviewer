# Methods deep-dive

## Topic 1: Zero-field fitting and background

**What the paper does.** Two exponentials for Ho (Eq. 2), exponential plus Gaussian for Gd (Eq. 3), fixed backgrounds (pp. 3-7).

**What standard practice requires.** Amplitudes accounted against the full asymmetry and the 1/3 tail of a static powder [C-009]; correlated parameters constrained or tested [C-005].

**Assessment.** The asymmetry loss is shown clearly for both compounds (sound). Gap: the Ho background takes three values (0.907, 1.5, about 2.4 %) without explanation; no fit-quality figures; no constrained refits; the Gaussian is a short-time form that does not represent a static powder distribution.

**Claims affected.** B-02, B-07, C-04, C-06, D-11.

**What would close it.** A global fit with fixed background and fractions, with residuals.

## Topic 2: Longitudinal-field analysis

**What the paper does.** Field scans at five temperatures, Redfield fits to λ2 only, and a temperature scan at 2000 G (Figs. 5-8, Table I).

**What standard practice requires.** LF well above static fields to separate static from dynamic [C-009]; tabulated parameters that reproduce the plotted curve.

**Assessment.** The persistence of relaxation under 3000 G is sound evidence of dynamics. Gap: Table I does not reproduce Fig. 7 through Eq. (4) (λ(0) off by 170 to 1100 times); γµHlocτc exceeds 1 at 5 and 10 K; no uncertainties; λ2 at 2000 G disagrees with the field scans; under 2000 G at 2 K only about 30 % of the asymmetry is present, less than static fields of the calculated size would leave.

**Claims affected.** D-03, D-04, D-05, D-06, D-08, D-10, E-05.

**What would close it.** A global LF analysis with stated function, parameters and uncertainties.

## Topic 3: Muon sites and dipolar fields

**What the paper does.** MEOWN sites and point-dipole fields for Ho (K1, K2) and Gd (Sec. III, Fig. 9).

**What standard practice requires.** Validated sites and input structures, and a simulated signal compared with data [C-003, C-007].

**Assessment.** Coordinates and fields are stated (sound). Gap: Ho moments are 8.1 K values, below the 1.5 K ones; Gd uses a paramagnetic effective moment and an unstated structure; no energies; no simulated spectra; the code paper cites this work as its experimental comparison.

**Claims affected.** E-01 to E-07.

**What would close it.** DFT+µ for the sites; fields with stated structures; simulated A(t).

## Topic 4: Consistency between techniques

**What the paper does.** Compares muSR with neutron structures and calculated fields.

**What standard practice requires.** Static order seen by one probe is reconciled with the other.

**Assessment.** The 10 K scale agrees with neutron work [C-001]. Gap: neutron long-range order between 10 and 50 K has no static counterpart in the muSR amplitudes, and the paper does not address it.

**Claims affected.** A-03, B-06.

**What would close it.** Volume-fraction measurement through 46 K.

## Topic 5: Comparison design between Ho and Gd

**What the paper does.** Ho on EMU with ZF and LF; Gd on HIFI with ZF only and 11 % background.

**Assessment.** Gap: unequal protocols and different fit functions for a claim of contrast.

**Claims affected.** C-05, F-02.

**What would close it.** LF on Gd and a common analysis.

## Topic 6: Availability

**What the paper does.** No data statement. Code is copyright-protected (Ref. 35). Beam-time proposals are cited.

**Assessment.** Gap: fit parameters and data are not given.

**Claims affected.** none directly.

**What would close it.** Deposit reduced spectra, fit files and magnetic CIF inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 6 |
| P-3 | uncertainties stated | departs | A-03, D-05 |
| P-4 | uncertainties propagated | departs | Table I, D-03 |
| P-5 | calibration described | not enough detail to tell | Topic 1 |
| P-6 | comparison case | departs | Topic 5 |
| P-7 | alternatives tested | departs | B-02, F-03 |
| P-8 | processing described | not enough detail to tell | Topic 1 |
| P-9 | raw data shown | complies | spectra in Figs. 2, 5, 8 |
| P-10 | robust to fit choices | departs | D-11 |
| P-11 | strength against claim size | not applicable | no tier-3 claim |
| P-12 | independent evidence | departs | C-05, F-01 |
| P-13 | conclusions match results | departs | F-02, F-04 |
| P-14 | values beyond limits | departs | E-07 (Gd moment above gJ) |
| P-15 | same values everywhere | departs | D-10, A-03 |
| P-16 | numbers recompute | departs | D-03, D-05 |
| P-17 | figures match text | departs | C-03, D-02 |
| P-18 | separate data | complies | no duplicated panel seen |
| P-19 | sample number | not enough detail to tell | one powder per compound assumed from the text |
| P-20 | effect sizes | complies | rates with error bars |
| P-21 | analysis choices disclosed | departs | Topic 1 |
| P-22 | scatter against error bars | not enough detail to tell | Fig. 6 amplitudes scatter beyond some bars |
| P-23 | volume fraction accounting | departs | B-06, C-05 |
| P-24 | LF above internal field | departs | D-08 |
| P-25 | width against field | departs | C-04, E-03 |
| P-26 | Redfield self-consistency | departs | D-03 |
| P-27 | constrained amplitude fits | departs | B-07, D-11 |
| P-28 | site validation | departs | E-01, E-06 |
| P-29 | inputs match source | departs | E-02, E-07 |

## Effect on verdicts

No verdict changed.
