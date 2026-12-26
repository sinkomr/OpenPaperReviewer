# Phase 3: Group D, Disorder-winding method

### D-01: Disorder winding isolates local terms

**Check.** Eqs. (35)–(40) follow for independent uniform phases; finite-winding and pulse errors are treated separately. The protocol is established in [C-006] and [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplement Sec. V; C-006; C-007
- **Summary:** Derivation is standard and matches the published protocol.

### D-02: Echo revival

**Check.** Fig. 3b peaks at τ_unwind = 35 ns, with side values near zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** A clear peak at 35 ns.

### D-03: Winding time optimum

**Claim (verbatim).** "The plateau behavior saturates for τwind ≳ 35 ns, indicating the random-state preparation." (Supplement Sec. VI.A, p.27)

**Internal evidence.** The sentence refers to measurements over a range of winding times that no figure shows. T2* ~10 ns and T2 ~70 ns do bracket 35 ns.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-7.

**Strongest reading.** 35 ns lies in the estimated 20–70 ns window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplement Sec. VI.A
- **Would settle it:** Plot the winding-time scan.
- **Summary:** No winding-time scan of C^XZ is shown.

### D-04: Dynamic disorder is minor

**Claim (verbatim).** "This observation indicates that dynamic fluctuations induce only minor additional decay, supporting the assumption that the disorder is predominantly quasi-static on the timescale of the experiment." (Supplement Sec. VI.B, p.29)

**Internal evidence.** Fig. 11b falls from 1 to ~0.5 by 4 µs; Fig. 16 shows H3 near 0.2 from ~1 µs. The paper's model does multiply by this factor for H3, so the consequence is carried in E-02.

**Literature.** No outside source is needed.

**Alternatives.** None needed: the data show the loss.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-18.

**Strongest reading.** Dynamic disorder is measurable and is included in the H3 model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11b; Fig. 16
- **Would settle it:** Drop 'minor' and report the factor per sample.
- **Summary:** The normalized signal loses about half (L3) and about 80% (H3).

### D-05: Extraction of C^XX and C^ZZ

**Claim (verbatim).** "These coefficients are used to extract C XX and C ZZ from the measured C XZ and C XY signals." (Supplement Sec. VI.C.1, p.31)

**Internal evidence.** H2 is extracted with the H3 coefficients, Eqs. (66) and (68) (Supp. Sec. VI.C.3), without showing that H2's linewidth gives the same values. The neglected cross-term coefficients reach 0.12, against retained coefficients of 0.19–0.47, and are called negligible.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-19.

**Strongest reading.** The inversion is defined for L3 and H3, and H2 has the same fluence as H3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (65)–(68)
- **Would settle it:** Show the effect of the neglected terms, and coefficients computed from H2's own spectrum.
- **Summary:** Cross terms of up to 0.12 are dropped without a shown effect; H2 borrows H3's coefficients.

### D-06: XXZ Hamiltonian

**Claim (verbatim).** "the dipolar interactions reduce to an XXZ model" (p.4, Eq. (2))

**Internal evidence.** Eq. (2), with A = 1 − 3cos²θ and a leading minus, equals J0(3cos²θ − 1)/r³ (ZZ − XX − YY); Eq. (7) is J0(3cos²θ − 1)/r³ (XX + YY − ZZ). Infinite-temperature autocorrelations are unchanged by H → −H.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged.

**Strongest reading.** The model is XXZ with the stated anisotropy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (2); Supplement Eq. (7)
- **Would settle it:** Fix the sign.
- **Summary:** Eq. (2) has the opposite overall sign to supplement Eq. (7).

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
