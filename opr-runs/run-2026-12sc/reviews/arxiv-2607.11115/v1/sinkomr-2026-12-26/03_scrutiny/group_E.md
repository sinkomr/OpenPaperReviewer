# Phase 3: Group E: Two-gap model analysis

### E-01: Ambient s + nodal, 9:1 (Ref. 19)

**Check.** Ref. [19]: Δs = 2.0 kBTc, ΔL = 0.63 kBTc, DOS ratio 0.9:0.1 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [19] reports this, with a line-nodal (not specifically d-wave) gap.

### E-02: Best fit 7.95, 2.81, w 0.26

**Claim (verbatim).** "the best-fit parameters are obtained as 2∆d(0)/kBTc1 = 7.95 and 2∆s(0)/kBTc2 = 2.81, with a d-wave volume fraction w ≈ 0.26" (p. 4)

**Internal evidence.** The printed curve against the plotted data gives χ² = 33 for 13 points, mostly from 2.6 K (3.4σ) and 2.8 K (3.9σ). With an assumed BCS gap form the reviewer comes within about 6% (rms, in 1/T1) of the curve; the printed parameters then give χ² from 18 to over 40, depending on the unstated broadening. In the fitting model of 05_methods the minimum is about 11 at w = 0.40–0.49, 2Δd/kBTc1 = 6.0–6.6, 2Δs/kBTc2 = 2.3–2.5; holding 2Δd/kBTc1 at 7.95 and refitting the rest gives 13.8, so the data do not exclude that ratio.

**Literature.** Same model family as Ref. [19] [C-001].

**Alternatives.** The fit objective or gap form of the authors may differ; neither is stated.

**Standard practice.** w is a density-of-states weight in the model, not a volume fraction. 2Δd/kBTc = 7.95 is well above the weak-coupling d-wave value of about 4.3, without comment.

**Strongest reading.** The model can describe the data for a range of parameters that includes a gap ratio near 7.95.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: End Matter
- **Would settle it:** Release of the fit code, gap temperature dependence and broadenings, with a χ² map.
- **Summary:** The printed curve misses the data at 2.6–2.8 K, and the parameters are weakly constrained and carry no uncertainties.

### E-03: d-wave ratio 1.26→7.95, weight 10→26%

**Claim (verbatim).** "tensile strain boosts the d-wave gap ratio 2∆d(0)/kBTc1 from 1.26 at zero strain to 7.95 at ε = +0.90%, and expands its volume fraction w from ∼10 % to 26 %" (p. 4)

**Internal evidence.** This paper does not fit its own zero-strain data. Ref. [19]'s nodal gap shows only below about 0.4 Tc; data here stop near 0.5 Tc.

**Literature.** Ref. [19] [C-001].

**Alternatives.** Different crystal, Tc definition and temperature range; fit degeneracy. In absolute terms Δd would rise about 7.6-fold (ratio 1.26 at 3.0 K, taken as this paper's zero-strain onset, to 7.95 at 3.6 K) while Tc rises 20%.

**Standard practice.** The control is the same analysis at zero strain.

**Strongest reading.** The numbers are two separate fits, not a measured evolution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: p. 4; C-001
- **Would settle it:** One crystal measured to the same low temperature at 0 and at strain, fitted the same way.
- **Summary:** The zero-strain values come from another study at much lower T and the strained values are poorly constrained.

### E-04: Pairing in d channel directly strengthened

**Claim (verbatim).** "Since the DOS remains unchanged, this result indicates a direct strengthening of the pairing interaction in the d-wave channel." (p. 4)

**Internal evidence.** Follows from E-03 and C-04.

**Literature.** None.

**Alternatives.** Fit degeneracy; DOS changes on V states that Sb sees weakly; CDW changes reported by others (C-05).

**Standard practice.** No independent probe.

**Strongest reading.** No conclusion about the pairing interaction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 4
- **Would settle it:** Establish E-03 and a momentum-resolved measure of the states involved.
- **Summary:** Rests on the gap-ratio change, which is not established, and on an Sb-site DOS proxy.

### E-05: Multi-gap with nodeless and nodal parts

**Claim (verbatim).** "We therefore conclude that CsV3Sb5 is a multi-gap superconductor with both nodeless (s-wave) and nodal (d-wave) components." (p. 4)

**Internal evidence.** The present data do not reach the temperatures where the ambient nodal part was seen.

**Literature.** Ref. [19] reports it [C-001]; the nodal or nodeless question stays debated.

**Alternatives.** See D-08.

**Standard practice.** Attribute rather than conclude.

**Strongest reading.** CsV3Sb5 is multi-gap on the literature; a small nodal part was reported by Ref. [19].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-007
- **Would settle it:** Low-temperature data of this work, or attribution of the nodal part to Ref. [19].
- **Summary:** Multi-gap behaviour has prior support; the nodal part is Ref. 19's result, not this paper's.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
