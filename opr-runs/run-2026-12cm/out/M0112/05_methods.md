# Phase 5: Methods deep-dive

## Topic 1: Spin model and independent recalculation

**What the paper does.** LSWT in Sunny, J1-J5 plus Ewald dipoles, S = 5/2 (pp. 2-3).

**What standard practice requires.** A Hamiltonian including every term of comparable effect on the observables, with any anisotropy tensor [C-002].

**Assessment.** Sound for exchange and dipoles. The reviewer rebuilt it from the paper alone:
- Lattice: a = 4.809 Å (the J1 distance), b = 8.07 Å (recalled, checked by J11 = 9.39 Å against the paper's 9.38 Å), monoclinic. Fe1 at the origin; Fe2 at u·a + b/2 + w·c. Solving the J2-J5 distances gives c = 6.913 Å, β = 109.43°, u = -0.561, w = -0.532 (exact solution; J4 is the bond to the cell translated along a).
- Hamiltonian: H = Σ_bonds J S·S + dipole (g = 2, Ewald with the G + q = 0 term omitted) - D(1 - 1/2S) Σ (S·n)², S = 5/2; two-sublattice k = 0 classical ground state; Holstein-Primakoff with a 4×4 Bogoliubov matrix.

| Quantity | Paper | Reviewer |
|---|---|---|
| Branches at (0 1/2 1/2), meV | calculated annotations 3.154-3.205; curves about 3.15, 3.21 | 3.158, 3.212 |
| Zone-centre branches, meV | curves about 0.4, 0.5 (Fig. 1) | 0.405, 0.527 |
| Exchange-only splitting at (0 1/2 1/2) | attributes to dipoles | 0 (dipoles: 0.055) |
| Spin-flop field, T | ≈ 3.5 | 3.50-3.55 |
| J11 = 0.025 meV splitting, meV | ≈ 0.25 | 0.250 |
| Max E(q) - E(-q), µeV | not given | 15 |

**Claims affected.** B-01, C-04, D-01, D-02, D-04, E-03.

**What would close it.** Release the Sunny input script.

## Topic 2: Anisotropy budget

**What the paper does.** Compares D (CASSCF) and a DMI estimate with the 0.1 meV discrepancy (p. 4; SM pp. 10-11).

**What standard practice requires.** Compare effects on the gap, which in an antiferromagnet scales as sqrt(2 H_E H_a) [C-001].

**Assessment.** Gap for single-ion anisotropy. Estimate: H_E = 2 × (5/2) × 0.630 meV = 3.15 meV; H_a = 2 × 2.5 × 0.8 × 4.34 µeV = 17.4 µeV; sqrt(2 H_E H_a) = 0.33 meV.

| Single-ion term (D = 4.34 µeV) | Zone-centre branches, meV | Spin-flop, T |
|---|---|---|
| none | 0.405, 0.527 | 3.50-3.55 |
| easy axis (0.09, 0.98, 0.19), paper's CASSCF axis | 0.400, 0.417 | 3.50 |
| easy axis along b | 0.405, 0.410 | not computed |
| easy axis along c* | 0.236, 0.527 | not computed |
| easy axis along a | 0.524, 0.623 | 4.52 |
| hard axis near b (D sign reversed) | 0.410, 0.618 | 3.54 |

The measured H_SF = 4.3 T corresponds to Δ = gµB H_SF = 0.498 meV for the lower mode, matching the quoted onset Δ ≈ 0.5 meV. The extra Δ² needed over the dipole model, 0.498² - 0.405² = 0.084 meV², equals 2 H_E H_a for an easy-axis D of about 3.3 µeV along a. This is not evidence that such an axis exists; it shows that a term of the computed size is large enough to matter.

**Claims affected.** C-05, C-06, C-07, C-08 (verdicts in the Group C blocks).

**What would close it.** D (axis and sign free) as a fit parameter against the zone-centre peaks and H_SF.

## Topic 3: Fit, uncertainties and degeneracy

**What the paper does.** χ² fit of 151 points, thresholds 1/(N-M), 4/(N-M), residual maps, twin solution resolved by intensities (SM).

**What standard practice requires.** Correlation-inclusive errors and tests of degenerate solutions with intensities.

**Assessment.** Sound. The twin test is a good control. The quoted error ratios agree with correlation-inclusive ones from a reviewer propagation (B-06); this used assumed evenly spaced points (19 per path, 152 points, mean of the two branches), so it is indicative. Not stated: how the 151 points and their weights were obtained, and whether scans re-fit other parameters. Reduced models were not compared (B-04).

**Claims affected.** B-04, B-05, B-06, B-08, B-09.

**What would close it.** Point list, residuals and correlation matrix.

## Topic 4: INS resolution and processing

**What the paper does.** Gaussian fits of energy profiles; model integrated along orthogonal directions as the data (Figs. 1-2).

**What standard practice requires.** A stated energy resolution, as in the comparison FeF2 study [C-005].

**Assessment.** Mixed. Matching the integration in model and data and annotating fit errors are sound. No resolution, integration widths for Fig. 1 cuts or systematic error are given.

**Claims affected.** A-03, A-04, A-05, E-02.

**What would close it.** Resolution function and integration ranges.

## Topic 5: Magnetometry

**What the paper does.** One M(H) loop at 1.7 K, field along a, Laue aligned (p. 3).

**Assessment.** Sound for locating the transition; no sample mass, alignment tolerance or uncertainty on H_SF, and no b-axis loop to check the domain state.

**Claims affected.** C-03, D-03.

## Topic 6: Data and supplementary availability

**What the paper does.** Cites an ILL DOI and an OPARA DOI (p. 5).

**Assessment.** Deposit intended; OPARA DOI not registered on the review date. Ref. [16] has a placeholder URL.

**Claims affected.** E-06.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data identifiers resolve | departs | E-06 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 3 |
| P-3 | Uncertainties on headline values | departs (Table I complete; H_SF, gap none) | A-02, C-03, B-06 |
| P-4 | Assumptions carried into statements | departs | C-05 |
| P-5 | Null comparison where effect absent | complies for splitting (exchange-only, J11) | D-01, E-02 |
| P-6 | Alternatives tested | departs | C-05, C-06, D-03 |
| P-7 | Processing described | not enough detail to tell | Topic 4 |
| P-8 | Conclusions matched to results | departs | D-04 |
| P-9 | Values agree throughout | departs | C-08, E-04, B-02 |
| P-10 | Derived numbers recomputable | complies mostly | C-09, E-03, Topic 1 |
| P-11 | Scatter against error bars | complies (Fig. 2d, S8 by eye) | A-04 |
| P-12 | Energy resolution quantified | departs | A-03 |
| P-13 | Anisotropy bounded by its effect | departs | C-06 |
| P-14 | Degeneracies resolved | complies | B-09 |
| P-15 | H_SF compared with gap | complies (qualitatively, p. 3) | C-04, Topic 2 |

## Effect on verdicts

No verdict changed.
