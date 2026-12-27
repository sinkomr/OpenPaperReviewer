# Phase 3: Group C, Branch-resolved magnetotransport

### C-01: Where β is hysteretic

**Claim (verbatim).** "The coefficient β exhibits pronounced gate-voltage dependence and hysteretic behavior in all devices, particularly within the gate-voltage range of the zero-field FE hysteresis." (Results, p. 3)

**Internal evidence.** Fig. 3 (vector data): D1 β branches differ only between about 0 and 4 V, not from −5 to −1 V where the zero-field loop is also open. D2 differs clearly only at 6 and 8 V; at 2–4 V, where its zero-field loop is widest, β agrees (7.10 and 7.13 at 2 V). D3 differs by about 0.2 in 3 between 0 and 4 V. D4 differs at −4 to 2 V.

**Literature.** Not a literature question.

**Alternatives.** Fit correlation between β and m moves weight from one parameter to the other; no covariance is given.

**Standard practice.** Report ∆R at fixed B with uncertainties for both branches (P-16).

**Strongest reading.** β depends on gate voltage and differs between branches over part of the hysteretic range in each device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** ∆R(12 T) against Vg for both branches.
- **Summary:** β hysteresis is partial and in D2 lies away from the widest part of the loop.

### C-02: Distinct responses of the two states

**Claim (verbatim).** "Analysis of the individual hysteresis branches reveals distinct magnetotransport responses of the two ferroelectric states" (Abstract)

**Internal evidence.** Evaluating β·12^m from Fig. 3 for each branch: D1 differs by up to 74 Ω (2 V) and −21 Ω (−2 V), in line with the loops of Fig. 2a; D2 by 40–90 Ω between −2 and 8 V; D4 by 94 and 198 Ω at 0 and 2 V, −35 Ω at −4 V. D3 differs by at most 4 Ω on 161–234 Ω at every gate voltage: its β separation is offset by m, so the fits do not resolve distinct responses there.

**Literature.** Not a literature question.

**Alternatives.** A difference in ∆R at the same Vg also follows from a horizontal shift of a gate-dependent MR curve by the polarisation charge; that is itself a difference between the states.

**Standard practice.** Branch ∆R with uncertainties from repeated loops (P-3).

**Strongest reading.** The two branches have measurably different field-induced resistance changes over part of the gate range in D1, D2 and D4; in D3 the branch fits do not show it, although its loop area grows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Measured ∆R(12 T) per branch with scatter for D3.
- **Summary:** Shown for D1, D2, D4; not resolved by the fits for D3.

### C-03: Amplitude versus exponent

**Claim (verbatim).** "In contrast, the exponent m shows comparatively weaker and less consistent hysteresis, suggesting that the amplitude of the magnetic-field-induced resistance change is more sensitive to the hysteresis branch than its field scaling." (Results, p. 3)

**Internal evidence.** β has units Ω T^-m, so values with different m are not comparable amplitudes, and a small change in m is a large change in ∆R: 12^0.1 = 1.28. D2 at 2 V: β 7.10 against 7.13, m 1.41 against 1.52, ∆R(12 T) 239 against 310 Ω; the whole difference is in m. D2 at 6 V: β of one branch is twice the other (12.85 against 6.34) while its ∆R is smaller (245 against 316 Ω). D1 at −2 V: β differs by 2%, ∆R by 21 Ω, mostly from m.

**Literature.** Not a literature question.

**Alternatives.** Comparing coefficients at a common reference field would remove the unit problem; not done.

**Standard practice.** Compare ∆R itself, or fit with a shared exponent (P-16).

**Strongest reading.** Both fitted parameters differ between branches in places; which is 'more sensitive' cannot be read from them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, a
- **Would settle it:** A shared-exponent fit, or ∆R at fixed field per branch.
- **Summary:** In D1 and D2 much of the branch difference sits in m, not β.

### C-04: Higher-resistance branch gains more

**Claim (verbatim).** "Therefore, at a given Vg , the higher-resistance branch exhibits a larger field-induced resistance increment." (Results, p. 3)

**Internal evidence.** From β·12^m: true at all resolved gate voltages of D1 (including the negative side, where the branches have swapped) and of D2 between −2 and 8 V; true in D4 at −4, 0 and 2 V but not at −2 V (+21 Ω for the lower branch); not resolvable in D3 (differences within ±4 Ω, of either sign). The sentence is presented as following from β, which it does not.

**Literature.** Not a literature question.

**Alternatives.** None beyond fit uncertainty.

**Standard practice.** Direct branch ∆R with uncertainties.

**Strongest reading.** It holds in D1 and D2 and at most gate voltages of D4; it is not shown for D3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Branch-resolved ∆R(B) data for all devices with uncertainties.
- **Summary:** True in D1, D2, mostly D4; not shown in D3; does not follow from β.

### C-05: Branch analysis as explanation

**Claim (verbatim).** "Consequently, the resistance difference between the two branches increases with magnetic field, providing a direct explanation for the enhancement of the hysteresis area." (Results, p. 3)

**Internal evidence.** At fixed Vg, R_FS(B) − R_BS(B) = [R_FS(0) − R_BS(0)] + [∆R_FS − ∆R_BS], an identity. The branch fits re-express the loops whose area is being explained. For D3 they do not reproduce a resolvable increase, and D3's area exponent (0.94) is far below its branch exponents (1.6–1.8).

**Literature.** Not a literature question.

**Alternatives.** A physical explanation (different carrier densities or mobilities in the two states) would need Hall data; none is given.

**Standard practice.** Two-band analysis of Hall and longitudinal resistance in both states (P-6).

**Strongest reading.** The area grows because the branch separation grows with field; this restates the observation and does not explain why.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 3; Fig. 2d
- **Would settle it:** Hall resistance per branch.
- **Summary:** A decomposition of the same data, not an independent explanation.

### C-06: Branch separation grows

**Claim (verbatim).** "which increase their resistance separation under magnetic field." (Abstract)

**Internal evidence.** D1 at 2 V: about 11 Ω at 0 T and 86 Ω at 12 T; at −2 V about 11 and 39 Ω. For D2–D4 the growth of the loop area (B-01) means the integrated separation grows.

**Literature.** Not a literature question.

**Alternatives.** Growth in ohms follows partly from the overall MR (see B-01).

**Standard practice.** Loops in field for D2–D4 are in S2.

**Strongest reading.** The absolute separation, integrated over gate voltage, grows with B ∥ c.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2d
- **Summary:** Separation in ohms grows in field.

### C-07: Loop shape preserved

**Claim (verbatim).** "increasing the resistance contrast between the branches while largely preserving the overall hysteresis-loop shape." (Discussion, p. 4)

**Internal evidence.** Switching steps stay at the same gate voltages (about −2.7 and 2.5 V). The lobes do not scale together: separation at −2 V grows about 3.5 times, at 2 V about 8 times; the crossing moves from about 0 to −0.8 V; the background R(Vg) changes from rising to falling at positive Vg.

**Literature.** Not a literature question.

**Alternatives.** The changed background reflects gate-dependent MR.

**Standard practice.** Overlay of loops normalised by R.

**Strongest reading.** Switching voltages are preserved; relative lobe sizes and the background are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Normalised loops ∆R/R against Vg at each field.
- **Summary:** Switching voltages unchanged, lobe asymmetry changes.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
