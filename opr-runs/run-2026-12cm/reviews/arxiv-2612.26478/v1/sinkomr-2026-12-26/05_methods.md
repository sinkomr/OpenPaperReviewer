# Phase 5: Methods deep-dive

## Topic 1: X-ray diffraction and the orthorhombicity

**What the paper does.** Bragg–Brentano diffraction on single crystals, 2.6–300 K, peak fits for a, b, c (§5.3, Fig. 2 caption).

**What standard practice requires.** The reflections used, representative peak profiles across Ts, and the smallest resolvable splitting.

**Assessment.** Sound in part: the split at x = 0, 0.127, 0.152 is far larger than the plotted errors, and temperature steps are dense near Ts. Gap: no reflection indices, profiles, widths, Kα₂ treatment or twin-fit description; δ = 0 assignment above Ts not defined; the minority-phase signals mentioned on p. 3 are not shown.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** Show peak profiles for one ordered and one disordered crystal and state the resolution.

## Topic 2: Resistivity, derivative and Tmin

**What the paper does.** dρ/dT of a.c. transport; Tmin from the intersection of two linear fits (§2).

**What standard practice requires.** Derivative window, fit ranges, and thermometry shared or cross-calibrated with the second probe (reviewer judgement).

**Assessment.** Gap: the derivative window is not stated; the intersection of fits is not the minimum itself; no cross-calibration. Re-differentiating Fig. 7 gives x = 0.127 a minimum at 47–50.5 K against the quoted 52 K and Ts = 56.1 K.

**Claims affected.** B-03, B-04.

**What would close it.** Quote derivative minima with window dependence and a calibrated temperature comparison.

## Topic 3: Fitting and order-parameter analysis

**What the paper does.** Closed-form fit (Eq. 2), fixed-exponent lines near Ts, quadratic Ts(δ0) line.

**What standard practice requires.** Weighted fits, residuals, and a free exponent where the exponent is the claim.

**Assessment.** Table 2 values are reproduced from the plotted points (x = 0 and 0.152). The α line is an unweighted fit that misses x = 0.152 by 10 K; the exponent is imposed.

**Claims affected.** A-05, A-06, A-07, A-08.

**What would close it.** Exponent fit and residuals.

## Topic 4: Tight-binding volume to carrier density

**What the paper does.** Rhodes model [C-003, C-004]; µ at three temperatures; nematic terms scaled by δ; V_FS to n; 5 K Gaussian smoothing.

**What standard practice requires.** Stated cell convention, charge bookkeeping, comparison with measured densities [C-002], sensitivity to parameters.

**Assessment.** Gap: the XRD cell is a four-Fe cell treated as two-Fe [C-016], so n is low by 2 against the stated occupancy; no sensitivity analysis; the sum ne + nh is used although Luttinger's theorem fixes the difference; 100 and 300 K surfaces are not charge-constrained. Sound: the T dependence below Ts follows the measured δ(T), and relative changes are internally consistent (my recomputation).

**Claims affected.** C-03, C-04, C-05, D-01, D-03.

**What would close it.** Recompute with the right cell, give a parameter sweep, compare with quantum oscillations.

## Topic 5: Drude analysis

**What the paper does.** Eq. 3 with m* = 6 mₑ, isotropic single band, twinned crystals.

**Assessment.** Reproduced to 1 % from Fig. 5(a), Fig. 7 and m* = 6 mₑ. The paper states the model is insufficient for full transport. The mass source is not as described [C-005]. No uncertainty on τ⁻¹.

**Claims affected.** D-01, D-02, D-05.

## Topic 6: Samples, replication and availability

**What the paper does.** One crystal per composition; x from five EDX spectra; x = 0 XRD from the literature; no data statement.

**Assessment.** Gap: one crystal per composition, one S-doped crystal with x < 0.15; no data or code availability; "0.12(7)" style labels read as uncertainties. Sound: the S-doped crystals are measured by both probes.

**Claims affected.** B-04, A-06.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 2, 4 |
| P-3 | Uncertainties stated | departs | B-03, Topic 5 |
| P-4 | Uncertainties propagated | departs | C-03, Topic 4 |
| P-5 | Calibration | not enough detail to tell | B-03, Topic 2 |
| P-6 | Null case | complies | B-01, x ≥ 0.16 crystals |
| P-7 | Alternatives measured | departs | B-05, D-01 |
| P-8 | Processing described | departs | Topics 1, 2 |
| P-9 | Raw data shown | departs | Topic 1 |
| P-10 | Independent lines | departs | A-06, D-03 |
| P-11 | Conclusions match results | departs | E-01, D-03 |
| P-12 | Same values everywhere | departs | A-04, C-05, D-04 |
| P-13 | Numbers recomputable | departs | A-07, C-05 |
| P-14 | Figures match text | complies | A-01; exception A-04 |
| P-15 | Replication | departs | Topic 6 |
| P-16 | Scatter suits measurement | complies | Fig. 2(b) points scatter as expected |
| P-17 | Exponent fitted | departs | A-05 |
| P-18 | Detection limit | departs | A-02 |
| P-19 | Model against measured n | departs | C-03 |
| P-20 | Charge conservation | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
