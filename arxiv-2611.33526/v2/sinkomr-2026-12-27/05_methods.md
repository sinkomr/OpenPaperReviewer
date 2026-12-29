# Phase 5: Methods deep-dive

## Topic 1: pressure-imposed rheometry

**What the paper does.** Imposes Π through a membrane and reservoir, ramps γ̇ down, or steps Π at low J (Methods, Fig. 1).

**What standard practice requires.** Stated geometry, steady-state check, an up-down ramp (a judgement; [C-003] reports compression-decompression cycles in its static characterization), repeats.

**Assessment.** Sound in principle and it gives direct µ and ϕ against J; gap: no plate radius or gap, no strain per point, no up-down comparison, no repeat count, three pressures (25-75 Pa). ηf, which sets J, is not stated; the drawn predictions imply a value of order 1 mPa s.

**Claims affected.** B-02, C-01, D-02.

**What would close it.** A table of runs with ηf, geometry, strain per point and repeats.

## Topic 2: sample characterization and volume fraction

**What the paper does.** Size histogram, pendant-drop γ, ϕ calibrated from a polydispersity formula.

**What standard practice requires.** A stated size weighting [C-001] and an independent ϕ with its error [C-003].

**Assessment.** Gap: ϵ and ϕJ arithmetic do not reproduce, the formula is extrapolated, ϕ is not independent, and γ of the soybean oil is assumed.

**Claims affected.** A-03, A-04, C-03, E-01.

**What would close it.** Size data, weighting, and an independent ϕ determination.

## Topic 3: processing and fitting

**What the paper does.** Fits Eqs. 1, 2, 4; converts yield stress to Π; reconstructs Π and Δϕ for ϕ-imposed runs; adjusts parameters within uncertainties.

**What standard practice requires.** Stated fit procedure and fixed parameters for predictions (P-2, P-5).

**Assessment.** The derivations in SI.5 are written out, which is what allows the checks in this review. Gaps: fit method and uncertainty origin not stated; parameters adjusted before the comparison; reconstructed variables used in the collapse; plotted Π/E inconsistent with stated E and µc; the K quoted for the static law does not fit the plotted points.

**Claims affected.** C-01, C-02, C-04, D-02, D-04, D-05.

**What would close it.** Code or a table of (ϕ, γ̇, τ) with the parameters for every panel.

## Topic 4: consistency between sections

**What the paper does.** Quotes the same quantities in several places.

**What standard practice requires.** One value each (P-10).

**Assessment.** Gaps: ϕJ 0.73 ± 0.005 (p. 4) and 0.74 ± 0.01 (table); µc 0.060 and 0.053 (SI.4); ϕ range 0.40-0.90 (p. 5) and 0.40-0.93 (Fig. 4); Fig. 4C legend says "HB Eq. (5)" for Eq. 7; table cites "SI Fig. 4" for soybean data shown in Fig. S3.

**Claims affected.** C-03, E-02.

**What would close it.** Correction of the listed values.

## Topic 5: availability

**What the paper does.** States a Zenodo deposit.

**What standard practice requires.** The data behind the figures.

**Assessment.** Gap: the record holds only Fig1.pdf [C-002]. No code.

**Claims affected.** E-04.

**What would close it.** Deposit of raw and derived data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | E-04 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainty origin | not enough detail to tell | Topic 3 |
| P-4 | Uncertainty propagation | departs | C-01 |
| P-5 | Independent test | departs | D-02, D-04 |
| P-6 | Alternatives measured | departs | D-05 |
| P-7 | Processing stated | complies | SI.5; Topic 3 |
| P-8 | Conclusion scope | departs | D-02; E-03 complies |
| P-9 | Independent support | departs | C-02 |
| P-10 | Same values everywhere | departs | Topic 4 |
| P-11 | Numbers recompute | departs | A-03, A-04 |
| P-12 | Figures match text | departs | D-03 |
| P-13 | Repeats | not enough detail to tell | Topic 1 |
| P-14 | Scatter | not enough detail to tell | D-03 |
| P-15 | Hysteresis, steady state | not enough detail to tell | Topic 1 |
| P-16 | Accuracy of ϕ | departs | Topic 2 |
| P-17 | Wall slip | not enough detail to tell (mesh roughness used; no gap test) | Topic 1 |
| P-18 | Size measure | departs | A-03, A-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are listed in 07_verification.md.
