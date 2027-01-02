# Phase 5: Methods

## Topic 1: Samples

**What the paper does.** MBE co-evaporated ~60 nm films on a 1 nm Ta seed, Ti cap; four compositions, two scratched Hall bars each (pp. 1–2).

**What standard practice requires.** Measured composition and structure for an alloy series.

**Assessment.** Gap: XRD is said to have been done but is not shown; composition determination is not stated. The two x = 0.20 bars differ 2.7-fold in ρxx, so film or device uniformity is an open issue. Ref. 23 reported island morphology in sputtered Bi [C-004].

**Claims affected.** A-01, B-02, C-01.

**What would close it.** XRD, composition analysis, AFM, and an explanation of the x = 0.20 pair.

## Topic 2: Magnetotransport and current density

**What the paper does.** Two-carrier fit with equal mobilities; parallel-circuit correction with ρTa = 200 µΩ cm [C-011] (pp. 2, 3, 6).

**What standard practice requires.** Raw field sweeps and fits; sensitivity to the assumed shunt.

**Assessment.** Sound in structure; my recomputation of Table III from Fig. 2a agrees within about 3%. Gap: no raw data; for Bi the seed takes about 25% of the current under the assumed ρTa; ρTa = 100 or 400 µΩ cm would change j for Bi by about −33% or +16% (estimate from the parallel model with mean ρ̄ = 3030 µΩ cm).

**Claims affected.** A-09, C-01, B-03.

**What would close it.** Hall curves; ρ of a seed-only reference.

## Topic 3: MOKE measurement and controls

**What the paper does.** 633 nm, ~45°, balanced lock-in detection; linear fits in j; line scan (pp. 2–3, 6).

**What standard practice requires.** Tests that separate accumulation from heating, Oersted and electro-optic terms, e.g. thickness dependence [C-001] and polarization data [C-008].

**Assessment.** Sound: balanced detection, linearity for Bi, flat line scan excluding an Oersted contribution. Gap: s/p data not shown, no thickness series, calibration of θK and ηK not described. |ηK/θK| is about 0.28 in Fig. 6 and 0.57 in Figs. 3 and 7 for Bi; the paper does not say whether Fig. 6 is a different device or run, and its current density is not given.

**Claims affected.** B-01, B-04, B-05, B-06.

**What would close it.** s/p data, thickness series, calibration description, j for Fig. 6.

## Topic 4: Scaling analysis

**What the paper does.** Straight-line fits in log-log of signal against ρxx, nc, µ, quoting ± values (pp. 3–5).

**What standard practice requires.** Stated uncertainty definition, sample unit, goodness of fit, sensitivity to single points.

**Assessment.** Gap for ρ: the exponent moves from 1.55 to 2.4 when one device is removed and from 1.55 to 1.74 with ρ̄ in place of ρxx; the text, Fig. 4b and Fig. 5 give different values. nc and µ exponents are robust. The exponents are not independent: signal, ρ, nc and µ are tied by ρ = 1/(e nc µ), and the separate regressions are mutually inconsistent because of scatter (for example ρ ∝ nc^-0.47 and signal ∝ nc^-1.2 imply signal ∝ ρ^2.5).

**Claims affected.** C-01, C-03, E-01.

**What would close it.** Orthogonal-distance or joint fit with uncertainties; one stated x-variable.

## Topic 5: Model calculation and band-model comparison

**What the paper does.** Tight binding, Kubo, optics; ls = lo = 18 nm; scaling table for Dirac and free electrons (pp. 3–7).

**What standard practice requires.** Sensitivity to the dominant unknowns, symmetry-consistent relaxation mechanism [C-009], and the same inputs for competing models.

**Assessment.** Sound: Table II algebra is correct on recomputation; lo varied from 1 to 100 nm; the paper states what it cannot distinguish. Gap: ls not varied; DP used without a symmetry argument; free-electron comparison fixes nc.

**Claims affected.** D-02, D-03, D-04, E-02, E-03.

**What would close it.** ls sweep; per-film evaluation of both band models.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis availability.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit raw MOKE sweeps, Hall data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topics 2, 4 |
| P-3 | consistent samples and values | departs | C-01; Topic 3 |
| P-4 | numbers recomputable | departs | A-08, C-01 |
| P-5 | figures match text | departs | D-02 |
| P-6 | separate data in panels | complies | Topic 3 |
| P-7 | control or null | complies | B-04 (line scan) |
| P-8 | blinding or fixed analysis | not enough detail to tell | Topic 4 |
| P-9 | alternatives tested | departs | B-06, E-02 |
| P-10 | evidence for exceptional claims | departs | E-02, E-03 |
| P-11 | independent lines | departs | E-03 |
| P-12 | conclusions match results | departs | E-02, E-03 |
| P-13 | values beyond limits | not enough detail to tell | Topic 1 (film ρ far above bulk Bi, not discussed) |
| P-14 | processing described | complies | Topic 2 |
| P-15 | unprocessed data | departs | Topic 3 |
| P-16 | robustness of fits | departs | Topic 4 |
| P-17 | sample size | departs | C-01 |
| P-18 | effect sizes with uncertainty | complies | C-01, C-02 |
| P-19 | analysis choices disclosed | not enough detail to tell | Topic 4 |
| P-20 | scatter plausible | complies | Topic 4 |
| P-21 | uncertainties defined | departs | C-01, C-02 |
| P-22 | uncertainty propagated | departs | D-02, A-07 |
| P-23 | optical calibration | departs | Topic 3 |
| P-24 | thickness dependence | departs | B-06 |
| P-25 | electro-optic separation shown | departs | B-05 |
| P-26 | relaxation mechanism vs symmetry | departs | D-04 |
| P-27 | raw Hall data | departs | A-09 |
| P-28 | structure and composition shown | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
