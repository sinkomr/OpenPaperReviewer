# Phase 3: Group A, Framing and statements taken from the literature

### A-01: Subgap absorption is widely observed

**Check.** Opened sources report it: excess weight below the tunnelling gap in NbN (C-008) and a Dynes-type absorption in ALD NbN whose microscopic origin its authors call unclear (C-006). Two examples in the list, refs [15] and [16], are iron-pnictide compounds rather than conventional s-wave superconductors; this is a wording point and does not change the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006, C-008
- **Summary:** Independent THz work reports excess subgap weight and leaves its origin open.

### A-02: Mattis-Bardeen threshold

**Check.** Standard Mattis-Bardeen result for a homogeneous gap with preserved time-reversal symmetry. Ref. [1] and [2] were not opened; the introduction of C-008 states the same prediction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** Textbook result; an opened source states the same.

### A-03: What strong-disorder BCS theory predicts

**Claim (verbatim).** "conventional microscopic BCS theory in the presence of strong disorder [20] predicts the MB threshold even when the superconducting state is inhomogeneous, with the only modification being that the threshold is set by the spatially averaged pairing amplitude ∆" (Introduction, p. 1)

**Internal evidence.** Fig. 2(a) itself shows E_G and mean Δ separating (E_G/Δ0 = 0.94 against 0.99 at ξ_V = 1.5ξ0), and p. 2 quotes E_G > mean Δ at stronger uncorrelated disorder [24]. A BdG quasiparticle response switches on at 2E_G, so it cannot in general be set by the mean pairing amplitude.

**Literature.** C-001 supports the first half: the bare BCS response of an inhomogeneous state keeps a hard threshold. It places it at "twice the quasiparticle excitation gap Egap", a gap read from the density of states, which it distinguishes from the average order parameter. Adding collective modes removes the sharp onset at strong disorder.

**Alternatives.** The authors may mean weak disorder, where E_G and mean Δ nearly coincide (Fig. 2(a) at ξ_V = 0). The sentence says "strong disorder" and "the only modification".

**Standard practice.** P-11: the threshold should be stated against the spectral gap of the same calculation.

**Strongest reading.** At the bare-bubble level a sharp threshold survives inhomogeneity; its position is 2E_G. The paper says itself that E_G and mean Δ differ (p. 2) and coincide in the weak uncorrelated limit, so correcting the sentence changes no result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001, paper: Fig. 2(a)
- **Would settle it:** Restate the threshold as 2E_G and mark 2E_G in Figs. 2(c) and 4.
- **Summary:** The cited work puts the BCS threshold at the hard spectral gap, not the mean pairing amplitude.

### A-04: Collective modes dismissed

**Claim (verbatim).** "Their contribution, however, is relatively weak and largely confined to frequencies ω ≪ 2∆ (with ℏ = 1), and thus cannot account for the large absorption immediately below the MB threshold." (Introduction, p. 1)

**Internal evidence.** Asserted, with no citation: refs [4, 21-23] are attached to the preceding sentence, which says collective modes may produce subgap absorption. No calculation in the paper includes or bounds them.

**Literature.** Sources the paper cites one sentence earlier do not bear it out in general. C-002 (ref. [21], abstract) reports that with increasing disorder the sub-gap collective excitation goes "from peaked close to the spectral gap to a broader distribution reaching much smaller frequencies". C-001 (ref. [20]) finds that at intermediate disorder the extra weight smears the BCS threshold at 2E_gap. C-003 (ref. [4], abstract) attributes excess absorption below 2Δ near the superconductor-insulator transition to the Higgs mode. C-004 (ref. [23], abstract) finds localized collective modes dominating dissipation at ħω ≪ Δ.

**Alternatives.** At weak disorder the weight may be negligible: C-002 sees none there. That covers the V = 0.25 runs but is not shown for the fitted potential (V_u = 0.5, V_c = 1), and the paper calls its films strongly disordered.

**Standard practice.** P-10: a gauge-invariant response, or a bound on the vertex correction, for the fitted parameters.

**Strongest reading.** In weakly disordered films collective modes add little absorption below the gap; this has to be shown for the disorder used here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002, C-001, C-003
- **Would settle it:** Recompute Fig. 4 with RPA vertex corrections for the fitted V_u, V_c, ξ_V.
- **Summary:** Unreferenced; in strongly disordered systems, sources the paper cites find collective-mode weight at or near the gap edge.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: none
- Registry changes made in this phase: none
