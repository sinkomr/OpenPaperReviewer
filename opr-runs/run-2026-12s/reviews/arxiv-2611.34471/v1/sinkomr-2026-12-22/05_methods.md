# Phase 5: Methods deep-dive

## Topic 1: Mean-field calculation

**What the paper does.** Unrestricted Hartree-Fock with orbital-diagonal collinear fields; free energy, gradient and chemical potential are derived in Appendix A.

**What standard practice requires.** Stated parameters and shown momentum-grid convergence, as the earlier calculation does [C-005].

**Assessment.** Sound in formulation; gap in disclosure: tight-binding values, tz in eV, filling, k mesh, Δxz(P) and the values of Mz2 and Mx2 are not given.

**Claims affected.** B-06, C-07, C-08, D-07.

**What would close it.** A parameter table and Mz2, Mx2 for every curve.

## Topic 2: Raman vertex

**What the paper does.** Second derivatives of the hopping matrix (Eq. 6); channels from polarization combinations (App. C).

**What standard practice requires.** Contraction with incident and scattered polarization vectors, commonly normalized [C-009].

**Assessment.** The momentum-derivative construction from the multiorbital matrix is sound and better than single-band form factors. Gaps: printed vectors have unequal lengths; Appendix D keeps orbital-diagonal elements only.

**Claims affected.** A-02, C-09.

**What would close it.** Print the two coded vertex matrices.

## Topic 3: Response function

**What the paper does.** One-loop bubble with mean-field propagators (D23-D37).

**What standard practice requires.** Treatment or explicit neglect of final-state interactions and screening [C-009].

**Assessment.** A1g screening is flagged and excluded, which is sound. Vertex corrections are absent although the text says ladders are included.

**Claims affected.** A-03, D-01, D-04.

**What would close it.** An RPA calculation in the ordered state.

## Topic 4: Peak-to-order-parameter relations

**What the paper does.** Draws vertical lines at two combinations of Mz2 and Mx2.

**What standard practice requires.** A derivation, or a test across independently varied order parameters (unverified judgement).

**Assessment.** Showing the lines on every spectrum is useful and makes the test possible. The test fails in the ΔCO sweep and near TSDW; Mx/Mz never varies (≈0.61 in all sweeps).

**Claims affected.** B-07, C-07, C-08, D-06, D-07, D-11.

**What would close it.** Vary Mz2 and Mx2 independently in a non-self-consistent calculation.

## Topic 5: Text against figures

**What the paper does.** Describes trends with ΔCO, P and T.

**Assessment.** Gap: pressure (B2g, B1g, A1g), the peak ratio and B2g/TSDW are described opposite to the figures; the ΔCO enhancement and the change in charge disproportionation below TSDW are smaller or less direct than the wording suggests. The figures are mutually consistent (Fig. 3b,f against d,h), so the fault appears to be in the text.

**Claims affected.** B-03, C-01, C-02, C-03, C-12, C-15, D-01, D-02, D-09.

**What would close it.** Rewrite these passages from the plotted data.

## Topic 6: Availability and numerics

**What the paper does.** Says the code is openly available, without a link. States 0+/tz as "≈ .006 meV".

**Assessment.** Gap: no code location, data or k mesh; the broadening has inconsistent units.

**Claims affected.** C-10.

**What would close it.** Repository identifier; broadening and mesh with a convergence test.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and reproducibility | departs | Topics 1, 6 |
| P-3 | consistent statements | departs | Topic 5 |
| P-4 | derived numbers recompute | departs | C-12, D-02, D-07 |
| P-5 | figures match text | departs | Topic 5 |
| P-6 | null comparisons | complies in part | B-01, C-05 |
| P-7 | ordinary alternatives tested | departs | B-04, D-04 |
| P-8 | evidence matches claim size | departs | D-01, D-06 |
| P-9 | conclusions traceable to results | departs | D-01, D-02, D-09 |
| P-10 | numerical settings stated | departs | Topic 6 |
| P-11 | robustness to settings | not enough detail to tell | C-10 |
| P-12 | ratio uncertainties | departs | D-07 |
| P-13 | vertex normalization | not enough detail to tell | Topic 2, C-09 |
| P-14 | vertex corrections | departs | Topic 3, A-03 |
| P-15 | relations hold across sweeps | departs | Topic 4 |
| P-16 | mesh convergence | departs | Topic 1 |
| P-17 | common-unit experiment comparison | departs | C-13, D-04 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
