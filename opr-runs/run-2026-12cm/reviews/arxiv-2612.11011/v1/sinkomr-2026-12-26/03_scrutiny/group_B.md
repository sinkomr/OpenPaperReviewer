# Phase 3: Group B, Model and simulation

### B-01: Transmission-phase universality

**Check.** Theory predicts π/2 [C-004] and a two-path experiment observed it up to TK [C-002]. The qualifier 'local-moment regime' matters; see B-02 for the experimental citations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-004
- **Summary:** Holds as qualified to the local-moment regime below TK.

### B-02: Experimental citations for the locking

**Claim (verbatim).** "in Aharonov–Bohm loop geometries, where it exhibits a characteristic locking near π/2 at low temperature in the Kondo regime, consistent with the Friedel sum rule [7–9]" (p. 1)

**Internal evidence.** Background statement; no data of the paper bear on it.

**Literature.** Takada et al. observed π/2 [C-002]. Ji et al. report a phase range twice the predicted one [C-003]. [8] (1997) was not opened.

**Alternatives.** Takada et al. describe the earlier results, including those of [7], as unexpected and say explanations are still lacking [C-002].

**Standard practice.** Contrary results are normally noted.

**Strongest reading.** π/2 locking has been observed in a two-path geometry [9].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Cite [9] for the π/2 observation and state that [7] disagreed with the prediction.
- **Summary:** [9] supports it; [7] reports a different phase evolution.

### B-03: Reflection phase of the scattering model

**Check.** From r ∝ VL² + VR² e^{2iδ}, the phase equals δ + atan[(ΓR−ΓL)/(ΓR+ΓL) tan δ] modulo the branch. The S matrix in terms of phase shifts is standard [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S2, S6; C-005
- **Summary:** Eq. 1 follows from the S matrix of Eq. S2.

### B-04: Only 0 or 2π in the model

**Check.** As δ runs from 0 to π, VL² + VR² e^{2iδ} circles the origin once if VR > VL and not at all if VR < VL. Numerical check: totals of 0.00 and 1.99π for wide gate ranges at U/Γ = 1 to 7. It assumes fixed ΓR/ΓL across the sweep; the paper notes that ΓR varies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S6, Fig. 2a
- **Summary:** A winding-number result, confirmed numerically.

### B-05: Fringes displace with the dot phase

**Check.** The resonance condition follows from the denominator of Eq. 2 for fixed |rdot|. It omits the Vcav modulation of ΓR, treated under A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2
- **Summary:** Standard resonance condition.

### B-06: Code validation on simulated maps

**Claim (verbatim).** "This perfect correspondence validates the code used in the data analysis shown in Fig. 3" (SM S3, Fig. S4)

**Internal evidence.** Fig. S4 recovers Fig. 2a from noise-free maps.

**Literature.** No outside source needed.

**Alternatives.** The steps that decide the result on real data (drift fit, unwrapping, end points) are not exercised.

**Standard practice.** A pipeline test normally includes noise and the nuisance terms (P-4).

**Strongest reading.** The FFT argument returns the reflection phase for ideal maps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4; C-008
- **Would settle it:** Run the full pipeline, with drift subtraction and unwrapping, on noisy simulations with a gate-dependent drift and a Vcav-modulated ΓR.
- **Summary:** It tests the FFT step only, on clean data without drift or coupling modulation.

### B-07: Finite gate range

**Check.** With Eqs. S3 and S6 at U/Γ = 1.17 over ±34 mV the totals are about −0.15 to −0.04π (ratio < 1) and 1.76 to 1.82π (ratio 1.2 and 3). The discussion cited as [25] is not in the supplement, and the black line in Fig. 4a is drawn at exactly 0 and 2π.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. S3, S6
- **Summary:** Recomputed: the model falls slightly short over ±34 mV.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
