# Group A: signal, reference and reconstruction

### A-01: dichroism measures N²

**Check.** Ref. [31] states that the linear dichroism of FePSe3 is proportional to quadratic terms of the zigzag order parameter [C-001]; the paper's qualification "for fixed populations" is the right one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard symmetry relation, consistent with the FePSe3 dichroism study read.

### A-02: sharpness of the onset in unstrained flakes

**Claim (verbatim).** "in unstrained flakes the dichroism sets in sharply at TN [31], so that a rounding of a fraction of a kelvin can be resolved." (p. 2)

**Internal evidence.** The paper's own static curve is rounded over roughly a kelvin (Fig. 1(d)) and its derivative edge is ≈0.36 K wide.

**Literature.** Ref. [31] reports that at zero applied strain the tail above TN "nearly vanishes" and the curve resembles a first-order transition, and that the signal rises to 60 % of saturation within 2 K below the transition [C-001] (preprint arXiv:2308.08734v2 read). It does not show sub-kelvin sharpness, and its flakes are strain-tunable exfoliated films, not the crystal used here.

**Alternatives.** The resolution of a fraction of a kelvin can rest on the present data (−2 ps and derivative widths) without ref. [31].

**Standard practice.** Orientation populations and strain matter for this signal (P-16).

**Strongest reading.** Zero-strain FePSe3 has a much sharper onset than strained flakes; the sub-kelvin resolution here follows from this paper's own data, not from [31].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 1(d)
- **Would settle it:** a statement of the onset width in [31] or its removal as support for sub-kelvin resolution.
- **Summary:** The cited work shows a sharp onset on a ~2 K scale, not sub-kelvin.

### A-03: negative-delay width matches the static derivative

**Check.** Fig. 2(e) shows the static square at ≈0.36 K and the −2 ps point at 0.34 ± 0.04 K; they agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two widths agree within the quoted uncertainty.

### A-04: sharp again by the next pulse

**Claim (verbatim).** "it is sharp again by the next pulse, microseconds later." (Abstract)

**Internal evidence.** The −2 ps difference signal has W = 0.34 ± 0.04 K, against 0.59 ± 0.02 K on average at positive delays and ≈0.36 K for the static derivative (Fig. 2(e)). Its points are much noisier than the others (Fig. 2(b)).

**Literature.** Using a negative delay to reach 1/f_rep is established practice (ref. [9], read) [C-003].

**Alternatives.** The −2 ps signal is a pump-on minus pump-off difference set by a small temperature offset (Methods), so its width is that of the equilibrium edge unless the state at 6.67 µs is rounded differently. No alternative found that would make a broad state look this narrow, apart from noise in the fit, which is covered by the ±0.04 K.

**Standard practice.** A second repetition rate would test the timescale; optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,e); Methods p. 9; C-003
- **Summary:** Pre-pulse edge width agrees with the static derivative.

### A-05: accumulated heating cannot affect the width

**Claim (verbatim).** "is the same in every sweep of the delay series, so it can shift the series rigidly but does not change the width under this assumption and cannot produce a dependence on delay" (p. 4)

**Internal evidence.** The signal is Su(T) − Sd(T, τ) (Eq. 2). Methods state that at −2 ps it is the difference of two equilibrium profiles "separated by a small temperature difference between the pump-on and pump-off half-cycles", and it is nonzero, with its edge 0.16 K below the static edge (Fig. 2(c)). Writing Sd(pre) for the pump-on state just before the pulse,

Su − Sd(τ) = [Su − Sd(pre)] + [Sd(pre) − Sd(τ)].

The first bracket is the −2 ps signal. It is added, unchanged, to every positive-delay profile. The part of the accumulated heating common to pump-on and pump-off shifts everything rigidly; the differential part does not. Its weight relative to the second bracket changes with delay, because the second bracket's amplitude falls about fourfold from 30 ps to 1 ns (Fig. 2(d)).

**Calculation (this review).** Two erf steps of width 0.34 K, the pre-pulse one a fraction a of the transient one and d higher in temperature: a = 0.15–0.25 with d = 0.7–0.9 K gives a composite W = 0.43–0.64 K; with d = 0.3–0.5 K (the separation at 1 ns) 0.38–0.47 K, short of the measured 0.68 K. The paper does not give a.

**The paper's answer.** Under uniform heating the differential offset is part of the temperature rise δT in Eq. (4). The paper fixes δT from the measured displacement (p. 4), so W = g(Δedge) still holds with the offset included, and the heating comparison is unaffected. The −2 ps edge is narrow (Fig. 2(e)) and close to the static one (Fig. 2(c); dashed curve of Fig. 1(d)).

**Standard practice.** Show W with and without the −2 ps profile (P-14).

**Strongest reading.** The offset common to both half-cycles shifts the series rigidly; the differential part does not, but it is covered by the displacement-matched comparison and cannot by this estimate explain the width at 1 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Eq. (4); p. 4; Methods p. 9; Fig. 2(c,e)
- **Would settle it:** widths recomputed after subtracting the −2 ps profile at every delay, with its relative amplitude stated.
- **Summary:** Only the common offset is rigid; the differential pre-pulse part is absorbed by matching displacement and cannot explain the late width.

### A-06: deep order recovered, near-TN order still suppressed

**Check.** Demagnetization at 1 ns is a quarter of 16 %, i.e. 4 %; Fig. 3(e) gives relative suppression 4.6 ± ~1 at 105.5 K, so roughly 18 % there. The reconstruction rests on Supplementary Figs. S6 and S11, not available. The absolute scale (4 %, 18 %) is not fixed by the Methods as written (Methods Topic 2); the contrast between deep and near-TN suppression does not depend on it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(e) and Fig. 2(d) agree with the statement.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
