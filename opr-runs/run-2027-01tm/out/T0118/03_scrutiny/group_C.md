# Phase 3: Group C, Zero-field transport

### C-01: ν = −1 insulator in D1 and D2

**Check.** Fig. 3b and d show resistive pockets at ν = −1 at both signs of D, and at the n expected from θ (n_s = 1.49e12 cm^-2 for 0.80°, ν = −1 at 0.37e12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 3a-d
- **Summary:** Visible in both devices.

### C-02: Gapped behaviour on cooling

**Claim (verbatim).** "These resistive features strengthen markedly upon cooling, displaying insulating temperature dependence consistent with gapped correlated phases" (p. 8)

**Internal evidence.** Fig. 3f (D2, D = 0.6 V/nm) gives about 38 kΩ at 1.5 K; Fig. 3e gives about 60 kΩ at the same D at 20 mK. A 75-fold drop in temperature raises R by about 1.6 times. With Δ = 0.78 meV (9 K), exp(Δ/2kT) at 20 mK is about e^226.

**Literature.** No outside source bears on it.

**Alternatives.** Saturation from parallel conduction, disorder, contacts or electron heating; none is tested.

**Standard practice.** R(T) down to base temperature. (P-9)

**Strongest reading.** R rises on cooling below about 3 K and saturates at tens of kΩ; a hard gap is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f
- **Would settle it:** R(T) from 20 mK to 10 K with excitation-current dependence.
- **Summary:** Resistance rises on cooling but is only about 60 kΩ at 20 mK, unlike a fully gapped state.

### C-03: Non-monotonic D dependence

**Check.** Fig. 3e peaks: about 22, 45, 60, 70, 27, 8 kΩ at D = 0.4 to 0.9 V/nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 3e
- **Summary:** Plain in the line cuts.

### C-04: Activation gap

**Claim (verbatim).** "An Arrhenius fit to the activated regime below T* yields a thermal activation gap Δ = 0.78 ± 0.04 meV" (p. 9)

**Internal evidence.** Fig. 3f has only 1.5 and 2.0 K clearly below T*. Those two give ln(38/17)/(1/1.5 − 1/2.0) = 4.8 K, so Δ/k = 9.7 K (0.83 meV) if R ~ exp(Δ/2kT). The text does not state the convention.

**Literature.** [C-011] states its convention, R ~ exp(Δ/2kT).

**Alternatives.** Saturation at lower T (C-02) limits the activated range.

**Standard practice.** State the range, number of points and convention. (P-2, P-9)

**Strongest reading.** An energy scale of order 0.4-0.8 meV over a narrow range.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 3f
- **Would settle it:** Supplementary Fig. 6.
- **Summary:** The fit is in the missing supplement; the two-point estimate agrees only if the Δ/2kT convention was used.

### C-05: SOC flattens the valence band

**Claim (verbatim).** "The emergence of robust valence-band correlations here suggests that SOC-induced band flattening and enhanced Berry curvature qualitatively modify the energetic landscape" (p. 8)

**Internal evidence.** Figs. 2j and 2m show nearly the same valence-band width with and without WSe2. In the rebuilt model the first valence pair is 10.9 meV wide without SOC and 11.4 meV with it.

**Literature.** [C-006] links correlations in TDBG to bandwidth and field.

**Alternatives.** Twist angle, D and disorder differences between devices and studies.

**Standard practice.** Compare with bare devices shown in full.

**Strongest reading.** Valence-side insulators are seen; SOC flattening is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j, 2m
- **Would settle it:** Data from D6 and D7, and computed bandwidths with and without SOC.
- **Summary:** Neither the paper's bands nor a rebuild show SOC flattening the band.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
