# Phase 3: Group B, Coherence limits and nuclear spins

### B-01: Saturation near 850 ns

**Check.** Supplement Fig. 1 shows L2 and L3 near 800–950 ns for τ0 = 8–14 ns; Table I gives 840±30 and 870±50 ns. M2 peaks near 14 ns and falls on both sides, a detail that does not affect this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplement Fig. 1
- **Summary:** L2 and L3 sit near 840–870 ns.

### B-02: No DROID enhancement in dilute samples

**Check.** Supplement Fig. 2c–e: DROID and XY-8 decays overlap for L3, L2 and M2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplement Fig. 2
- **Summary:** L2 and L3 DROID and XY-8 curves coincide.

### B-03: Saturation alone is not diagnostic

**Claim (verbatim).** "strong hyperfine coupling in VB− ensembles invalidates this diagnostic: electron-spin-mediated nuclear dynamics can also limit coherence" (p.2)

**Internal evidence.** Density independence (L2, L3, M2) argues against irradiation-induced dark spins. The nuclear mechanism rests on an order-of-magnitude estimate and on exact diagonalization that includes pulse errors and static offsets, with no run where nuclear flip-flops are switched off. Fig. 8c predicts M2 T2 = 0.61 µs, β = 0.94; measured 0.83±0.04 µs, β = 1.04, a gap of about 5 standard errors. The 850 ns term is subtracted in every density and dimensionality analysis.

**Literature.** Gong et al. attributed XY-8 decay in natural-isotope samples to dipolar coupling [C-002]; isotope-purified samples reach about 500 ns there [C-003], in a different sample and pulse setting.

**Alternatives.** Static finite-pulse errors (the paper's Fig. 4b) and a sequence-dependent background; neither is separated from nuclear dynamics by a measurement.

**Standard practice.** A control that changes the nuclear mechanism alone, such as field or isotope dependence (P-5, P-6). Checklist: P-5, P-6.

**Strongest reading.** Dilute samples are limited by a density-independent mechanism, so saturation alone does not show an interaction limit. The paper words the mechanism as "can also limit" and "a possible explanation" (p.2–3), and the DROID data carry the diagnostic point without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplement Secs. II, III.C; Fig. 8c
- **Would settle it:** XY-8 of dilute samples versus magnetic field or isotope, and exact diagonalization with nuclear exchange removed.
- **Summary:** Saturation without an interaction limit is shown; nuclear dynamics as its cause is modelled, not isolated, and the additive model misses M2.

### B-04: Model agrees with 850 ns

**Claim (verbatim).** "Both approaches predict a hyperfine-induced limit of T2XY8 ∼ 1 µs [42], consistent with the experimentally observed saturation at approximately 850 ns." (p.3)

**Internal evidence.** The analytic estimate is 0.5 µs; diagonalization gives 0.6 µs (τ = 15 ns) and 0.9 µs (τ = 20 ns), while experiment reports no spacing dependence over τ0 = 8–14 ns. The text says τ = 18 ns, the figure shows 15 and 20 ns.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-11.

**Strongest reading.** Simulated nuclear-limited decay is of order 0.5–1 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplement Sec. III.C
- **Would settle it:** Simulation at the experimental spacings.
- **Summary:** Order of magnitude only: estimates are 0.5, 0.6 and 0.9 µs and depend on pulse spacing.

### B-05: Electron gyromagnetic ratio

**Claim (verbatim).** "γe /(2π) ≈ 176 GHz T−1" (Supplement Sec. III.C.1, p.17)

**Internal evidence.** 176 GHz/T is γe in units of 10^9 rad s^-1 T^-1. With 28 GHz/T, D − γB = 3.48 − 28×0.037 = 2.44 GHz, matching Fig. 1b; with 176 GHz/T it would be −3.0 GHz. Whether λ and η in Eq. (14) used the wrong value cannot be told.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-11.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; p.2
- **Would settle it:** The simulation's numerical constant.
- **Summary:** The value is the angular ratio; γe/2π is 28 GHz/T.

### B-06: Both processes matter in 2D

**Check.** Fig. 8b: interaction-only T2 = 1.31 µs against a nuclear 0.85 µs; combined 0.41 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Summary:** The paper's own simulation shows comparable nuclear and interaction terms.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
