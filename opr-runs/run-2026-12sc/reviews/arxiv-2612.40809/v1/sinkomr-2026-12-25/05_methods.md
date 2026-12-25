# Methods deep-dive

## Topic 1: TF-µSR measurement and fitting

**What the paper does.** Field-cools one powder to 30 mK at 500 Oe and 4 kOe; fits a Gaussian-damped sample signal plus an undamped silver signal (Eq. (1), Fig. 1).

**What standard practice requires.** Single-Gaussian analysis of a powder vortex lattice is a common approximation (reviewer's field knowledge, no source checked); fitted parameters and fit quality are normally reported.

**Assessment.** Sound in outline: two fields, dense temperature coverage, a silver reference and quadrature subtraction that reproduces from Fig. 1c. Gap: As, Ash, internal fields, σn, χ² and magnetic volume fraction are not given; the time axis of Fig. 1a,b is labelled µs⁻¹ instead of µs.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** A table of fit parameters and χ².

## Topic 2: Sample preparation and characterization

**What the paper does.** Cites the synthesis of [8], protects the powder from air (p. 2), and infers quality from the σ onset.

**What standard practice requires.** Phase and bulk-superconductivity checks on the measured batch; this compound is air sensitive and low-temperature behaviour depends on sample condition [C-006].

**Assessment.** Gap. No characterization is shown. σs(0) ≈ 0.35 µs⁻¹ is about a third below the earlier field-cooled value of about 0.53 µs⁻¹ at 400 G [C-001]. Using σ = 0.0609 γµ Φ0/λ² (a triangular-lattice powder relation recalled by the reviewer, not checked against a source in this run: σ²/γµ² = 0.00371 Φ0²/λ⁴), 0.35 µs⁻¹ gives λ ≈ 555 nm, against 432 nm published [C-001]. The paper reports no λ and does not discuss this.

**Claims affected.** B-07, C-06, C-07.

**What would close it.** XRD, susceptibility and shielding fraction of the batch, and λ(0) compared with earlier work.

## Topic 3: Gap-structure analysis

**What the paper does.** Overlays three computed curves (one quasi-1D model, zz component, one Δ(T) with Δ(0) ≈ 2.25 Tc) on σs/σs(0) (Fig. 2, SM).

**What standard practice requires.** Fits of competing models with free parameters and goodness of fit [C-001]; direction dependence of the penetration depth and its powder average [C-018].

**Assessment.** Gap. The low-temperature plateau does separate the data from the drawn nodal curves: read-off points give a t² coefficient of 0.08 ± 0.16 (500 G) and 0.36 ± 0.20 (4 kG) against about 2 for the point-node curve, and a linear coefficient near zero against about 1.2 for the line-node curve. A t⁴ law is not constrained (0.8 ± 1.2 and 2.9 ± 1.8). Δ was tuned for the nodeless curve only.

**Claims affected.** C-01, C-03, C-04, C-06.

**What would close it.** Powder-averaged, free-parameter fits of each model with χ².

## Topic 4: Symmetry analysis and model calculations

**What the paper does.** Classifies spin-triplet d-vectors in D3h with and without ASOC on a single-orbital lattice model (Table 1, Figs. 3-6).

**What standard practice requires.** Every Hamiltonian term invariant under the point group; parameter values stated.

**Assessment.** Largely sound and clearly laid out, with the simplification stated. Gap: the printed in-plane ASOC term (Eq. (3), (S2)) is not C3 invariant (numerical check of both k·p and (S4) forms); Table 1 should be recomputed. The kz ẑ results do not depend on the error. Δ in hopping units and λ2 estimates are not given.

**Claims affected.** D-03, D-05, D-06, D-11, D-13.

**What would close it.** Corrected term, recomputed table, stated parameters.

## Topic 5: Consistency with other probes

**What the paper does.** Lists NMR, specific heat, penetration depth and the earlier µSR; states the discrepancy is unexplained (p. 5).

**What standard practice requires.** Discussion of the strongest contrary results, including Pauli-limited Hc2 [C-003] when proposing a triplet state.

**Assessment.** Gap: the Pauli limiting along the chains and the low-temperature downturn in single-crystal penetration depth are not discussed; the one-day-earlier STM preprint [C-002] is not mentioned.

**Claims affected.** C-07, D-13, D-14.

**What would close it.** A discussion of these results and measurements on shared crystals.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and code accessible or their absence explained.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the muon spectra, fit files and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | B-05, C-05; Topic 1 |
| P-3 | control comparison | complies | B-03; Topic 1 |
| P-4 | alternatives to full gap | departs | C-06; Topic 3 |
| P-5 | processing described and robust | not enough detail to tell | Topic 1 |
| P-6 | evidence proportionate | departs | C-06, C-07, D-13 |
| P-7 | conclusions match results | departs | D-14, C-07 |
| P-8 | internal consistency | departs | D-03, D-09; Fig. 1 axis |
| P-9 | sample number, scatter | complies for scatter; one sample | B-05; Topic 2 |
| P-10 | competing fits with χ² | departs | C-01; Topic 3 |
| P-11 | powder averaging of anisotropy | departs | C-04; Topic 3 |
| P-12 | λ(0) reported and compared | departs | B-07; Topic 2 |
| P-13 | sample quality shown | departs | B-07; Topic 2 |
| P-14 | terms obey point group | departs | D-03; Topic 4 |

## Effect on verdicts

No verdict changed.
