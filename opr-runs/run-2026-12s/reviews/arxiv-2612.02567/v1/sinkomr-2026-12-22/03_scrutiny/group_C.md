# Phase 3: Group C, Dimensionality and interaction regime

### C-01: Stretch exponent equals D/3

**Claim (verbatim).** "the dimensionality determines the stretch exponent β = D/3" (p.3, Eq. (1))

**Internal evidence.** Eq. (1) is stated without its time regime.

**Literature.** The cited work gives Ramsey-like β = D/α before the correlation time and D/2α after it, with spin echo 3D/2α for Gaussian noise [C-001].

**Alternatives.** Other filter functions or correlation times change β.

**Standard practice.** State the regime and show it applies (P-15). Checklist: P-15.

**Strongest reading.** β = D/3 for static dipolar Ising disorder under a Ramsey-like filter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A measured correlation time or a time window argument.
- **Summary:** Holds in the quasi-static window; at times beyond the correlation time β is D/6.

### C-02: H3 decays as 3D

**Claim (verbatim).** "sample H3 (70 nm thickness) exhibits three-dimensional spin dynamics with nearly exponential decay (β = 1.01 ± 0.06)" (p.3, Fig. 2e)

**Internal evidence.** Table I gives β = 0.90–1.04 for L3, L2 and M2, which are nuclear-limited. For H3 the nuclear term is about a quarter of the rate (210/850). Geometry (70 nm against ~5 nm spacing) makes 3D expected.

**Literature.** No outside source is needed.

**Alternatives.** Nuclear exponential decay.

**Standard practice.** Background-corrected exponent (P-15). Checklist: P-15.

**Strongest reading.** H3 decays nearly exponentially, as expected for a thick flake.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2e
- **Would settle it:** Fit after removing the measured background.
- **Summary:** β ≈ 1 is measured, but nuclear-limited samples give β ≈ 1 too, so it does not itself show 3D interactions.

### C-03: H2 stretch exponent

**Claim (verbatim).** "we observe a qualitatively different decoherence profile with a stretch exponent β = 0.69 ± 0.06" (p.3–4, Fig. 2e)

**Internal evidence.** Fig. 2e shows a shallower slope than H3; the quoted error is from the fit, on one flake with early points excluded. Fig. 2e scatter at late times is large.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** Fit-window robustness and repeat flakes would strengthen it (P-13).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; Table I
- **Summary:** H2 decays with a clearly lower exponent than the other samples.

### C-04: H2 identified as interacting 2D

**Claim (verbatim).** "This provides direct evidence that the dynamics are governed by inter-defect dipolar interactions and identifies sample H2 as a strongly-interacting, two-dimensional ensemble." (p.4)

**Internal evidence.** Fig. 8b: interaction-only β = 0.53, T2 = 1.31 µs; with the nuclear term β = 0.83, T2 = 0.41 µs (measured 0.69±0.06, 0.47±0.03 µs). Recomputed: at t = 470 ns an 850 ns exponential supplies 470/850 = 0.55 of −ln C = 1. Subtracting t/870 ns (L2) from (t/470)^0.69 gives 0.33 at 200 ns and 0.53 at 1000 ns, an effective exponent ln(0.53/0.33)/ln 5 ≈ 0.3 (≈ 0.45 over 100–500 ns), not 2/3. So the raw exponent does not measure D/3, though H2 and H3 do differ.

**Literature.** β = D/α holds only for the interaction term alone in the quasi-static window [C-001].

**Alternatives.** A sum of a slow interaction term and an exponential background; thickness-dependent correlation time; surface-induced noise in a 3 nm flake.

**Standard practice.** Background-divided exponent, DROID on H2 and τ0 dependence (P-15, P-16, P-17). Checklist: P-6, P-15, P-16, P-17.

**Strongest reading.** H2 decays differently from H3 and interactions contribute a sizeable share of its XY-8 decay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; Table I; Supplement Eq. (11)
- **Would settle it:** DROID on H2, and β of the H2 decay divided by the measured 3 nm background.
- **Summary:** The match to 2/3 ignores the nuclear background the paper itself includes; its own simulation predicts β = 0.83 with it.

### C-05: Dipolar-dominated 2D dynamics

**Claim (verbatim).** "we demonstrate dipolar-interaction dominated two-dimensional spin dynamics in ensembles of negatively charged boron vacancy" (Abstract)

**Internal evidence.** H2 T2 = 470 ns against the L2 background of 870 ns: the background supplies about 54% of −ln C at the 1/e time and more later. In Fig. 8b (interaction T2 = 1.31 µs, β = 0.53) the interaction share at the simulated 1/e time (410 ns) is (410/1310)^0.53 = 0.54, and it falls below half after about 0.5 µs. No DROID data exist for H2. 'Dominated' is therefore not established; a 2D geometry with appreciable interactions is.

**Literature.** Sizeable dipolar effects in dense VB− ensembles are reported in [C-002].

**Alternatives.** Background-limited decay with an interaction correction.

**Standard practice.** DROID extension on H2 (P-16). Checklist: P-9, P-10, P-16.

**Strongest reading.** A 3 nm ensemble in which dipolar interactions are a substantial, roughly equal, part of the decoherence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; Table I
- **Would settle it:** DROID-12 versus XY-8 on H2.
- **Summary:** Interactions and the nuclear background each supply about half of H2's XY-8 decay; dominance is not shown.

### C-06: Saturated times below nuclear limit

**Claim (verbatim).** "For our highest-density samples (H2, H3 in Table I), we observe XY8-saturated coherence times well below the nuclear-spin limit of ∼ 1 µs" (p.3)

**Internal evidence.** Supplement Fig. 1 plots T2 versus τ0 for L3, L2, M3, M2 only. Table I supports 210 and 470 ns. No τ0 data for H2 or H3 appear anywhere.

**Literature.** No outside source is needed.

**Alternatives.** A τ0 that does not reach saturation in H samples.

**Standard practice.** τ0 sweep on the samples that carry the claim (P-17). Checklist: P-17.

**Strongest reading.** H2 and H3 T2 are well below the background limit at the chosen spacing. The paper does not rest the interaction regime on saturation but on the decay profile (p.3), and the four samples swept all saturate within τ0 = 8–16 ns (Supp. Sec. II.A).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplement Fig. 1
- **Would settle it:** T2 versus τ0 for H2 and H3.
- **Summary:** Times are below 1 µs; saturation is not shown for H2 or H3.

### C-07: Noise spectroscopy probes dimensionality

**Check.** XY-8 profiles are fitted by stretched exponentials for all six samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c–e
- **Summary:** The measurement is made as described; its reading is judged in C-04.

### C-08: M3 versus M2

**Claim (verbatim).** "T2XY8 saturates below the nuclear-spin-induced limit in sample M3 (30 nm thickness), but not in sample M2 (3 nm thickness). This reflects the reduced number of nearby interacting defects in thinner ensembles." (p.4)

**Internal evidence.** M3 390 ns, M2 830 ns (measured). Fig. 8c predicts 0.61 µs for M2, so the additive model over-predicts M2 decay. Different charge-state density in the thin flake is not excluded.

**Literature.** No outside source is needed.

**Alternatives.** Lower VB− density in 3 nm flakes.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-6.

**Strongest reading.** M2 is background-limited while M3 is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 8c
- **Would settle it:** M2 density measurement.
- **Summary:** The observation holds; the model that explains it predicts M2 at 0.61 µs against 0.83 µs measured.

### C-09: M3 is interaction-limited

**Claim (verbatim).** "This result supports the conclusion from XY8 noise spectroscopy that the XY8 coherence is limited by dipolar interactions." (Supplement Sec. II.B, p.13)

**Internal evidence.** The 1.8-fold DROID extension shows a large dipolar share in M3 (thick sample), consistent with the model (708 ns interaction term).

**Literature.** The DROID test is the one used in [C-002].

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplement Fig. 2b; C-002
- **Summary:** DROID extends M3 from 388 to 683 ns.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
