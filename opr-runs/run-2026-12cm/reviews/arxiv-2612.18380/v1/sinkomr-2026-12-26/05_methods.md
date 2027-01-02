# Phase 5: Methods deep-dive

## Topic 1: High-pressure single-crystal diffraction

**What the paper does.** He-loaded DAC, two crystals measured, one reported, refinements at 18 pressures (Tables S1–S4), CIFs deposited (p. 7–9).

**What standard practice requires.** Refinement statistics per pressure, explanation of large residuals, plausible geometry [C-015].

**Assessment.** Sound for β, γ′, γ″ (R1 3.0–5.5 %, residual ≤1.4 e/Å³; bond lengths recompute; bond-valence sums, computed here with recalled parameters, are reasonable). Gap for β′: R1 5.7–7.3 %, residual to +3.7 e/Å³, not discussed; the text's statement about residual density does not match.

**Claims affected.** B-01, E-02.

**What would close it.** Residual-peak positions, twin and lower-symmetry tests for β′.

## Topic 2: Pressure determination

**What the paper does.** Ruby, IPPS-Ruby 2000; 0.05 GPa in Methods, 0.1 GPa in the SI.

**What standard practice requires.** One stated uncertainty, especially where ΔP is comparable to it.

**Assessment.** Gap: the β-phase modulus uses a 0.2 GPa interval.

**Claims affected.** A-02, C-07, C-08.

**What would close it.** Better low-pressure metrology and more points.

## Topic 3: Equation-of-state fitting

**What the paper does.** Third-order Birch–Murnaghan for HP phases; two-point modulus for β (p. 25–27, Table 3).

**What standard practice requires.** Stated weights and fixed parameters, covariance, data range [C-014].

**Assessment.** Gap. Refits of the SI volumes (σ_P = 0.1 GPa): β′ 103 ± 5 (B0′ 3.7) against 88(6); γ′ 84 ± 27 free, 80 ± 3 (B0′ 4); γ″ degenerate when free, 99 ± 4 (B0′ 4), and 104 ± 4 with V0 held at 122.7 Å³, which reproduces Table 3. Only 4–6 points per phase and no V0 measured for the HP phases, so B0 and B0′ are almost fully correlated.

**Claims affected.** C-07 to C-13, D-08.

**What would close it.** Publish inputs, constraints and covariance; refit.

## Topic 4: DFT

**What the paper does.** AM05+U, Ueff 6.5 eV, AFM; enthalpies, elastic constants, phonons (p. 8–9).

**What standard practice requires.** Stability tests [C-013]; enthalpies consistent with the P–V data.

**Assessment.** Stability tests sound (recomputed eigenvalues positive; no imaginary phonons). Gap: Fig. 4 slopes do not match the volumes in Fig. 7 and Table 3; magnetic energies and E(V) points are not given.

**Claims affected.** D-01, D-05, D-06.

**What would close it.** E(V) tables for each phase and recomputed H(P).

## Topic 5: Comparison with the previous experiment

**What the paper does.** Argues from medium, He uptake, kinetics and X-ray dose (p. 14–16).

**What standard practice requires.** Changing one variable at a time.

**Assessment.** Gap: no control run; several variables differ. The paper says the origin is not established.

**Claims affected.** C-08, E-01 to E-06.

**What would close it.** He and ME on the same beamline with a flux series.

## Topic 6: Availability

**What the paper does.** CCDC numbers for CIFs.

**What standard practice requires.** Deposited structures and the analysis inputs.

**Assessment.** Sound for structures; raw frames and fit inputs beyond cell volumes are not offered.

**Claims affected.** none

**What would close it.** Deposit frames.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | raw data and CIFs | departs | Topic 6 |
| P-2 | analysis choices described | departs | Topic 3; D-01 |
| P-3 | uncertainties carried through | departs | C-07; Topic 2 |
| P-4 | pressure calibration | departs | A-02 |
| P-5 | control for discrepancy | departs | Topic 5 |
| P-6 | alternatives measured | departs | E-02, E-04 |
| P-7 | robustness to fit choices | departs | Topic 3 |
| P-8 | independent lines of evidence | complies | D-07; D-08 |
| P-9 | conclusions match results | departs | C-08, C-12 |
| P-10 | same values everywhere | departs | A-02, C-01, B-04 |
| P-11 | numbers recompute | departs | C-06, C-09 |
| P-12 | figures match text | departs | C-01, C-04, D-05 |
| P-13 | number of points adequate | departs | C-07, C-11 |
| P-14 | scatter and residuals | departs | C-09 |
| P-15 | refinement statistics | departs | Topic 1 |
| P-16 | EoS fit conditions | departs | Topic 3 |
| P-17 | elastic stability | complies | D-09 |
| P-18 | dH/dP = V | departs | D-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed some; see the verification log.
