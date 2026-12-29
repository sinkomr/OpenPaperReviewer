# Group C: Disorder

Asymmetry A (Eq. 8) recomputed by the reviewer from the site colours (vector graphics) of the six bare-device LSM maps:

| Map | Fig. 2c | Fig. 2d | Fig. 2e | Fig. 6b | Fig. 6c | Fig. 6d |
|---|---|---|---|---|---|---|
| A | 0.011 | 0.022 | 0.018 | 0.011 | 0.012 | 0.0055 |

Mean 0.013; the measurement line in Fig. 3 is 0.0054. Fill colour and marker size give the same values to within 0.0005 per map; simulated symmetric panels give 0.

### C-01: σ ≈ 10 MHz

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 3 places 0.0054 on curves that cross it near σ = 7–12 MHz, depending on η. But the plotted maps do not give 0.0054. The three maps of Fig. 2 average 0.017; for the 14-mode mean to be 0.0054, the other 11 would have to average 0.0022. With the three Fig. 6 maps included, the six sum to 0.079, more than 14 × 0.0054 = 0.076, so a 14-mode mean is at least 0.0057 even with zero asymmetry in every other mode (assuming the Fig. 6 profiles are among the 14, which the paper does not say). If the other modes resemble the six, the mean is about 0.013, which at η ≈ 0.25 is the top of Fig. 3 (the curve reaches 0.0129 at 34 MHz): σ of about 30 MHz (≈1% of 3.405 GHz) or more; about 22 MHz even at η = 0. Readings tried that might reconcile the numbers: |ψ| in place of |ψ|² gives 0.0082; halving the normalized difference gives 0.0066; the with-diamond maps of Fig. 7 give 0.05–0.30; averaging the signed (left − right) difference gives 0.0059, the closest, which is a hypothesis only.

**Alternatives.** The six shown maps could be unusual; the figures do not say how they were chosen. The colour scale could be processed differently from the values used; the PR from the same colours matches Fig. 3, which speaks against this.

**Standard practice.** Compare disorder from a likelihood over σ with an interval, as in [C-001] (P-16). Here one device, no per-mode values, no interval.

**Strongest reading.** The comparison method is sensible; the input value needs to be shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 6; C-001
- **Would settle it:** The table of per-mode A for all 14 modes and the code that averages them.
- **Summary:** The plotted maps give a mean asymmetry about 2.4 times the value used to infer σ.

### C-02: A probes disorder, PR probes non-locality

**Check.** In Fig. 3 A rises from zero with σ and depends weakly on η, while PR spans about 22–28 with η and falls by 1–2 units over the σ range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The simulated curves show the stated sensitivities.

### C-03: Upper bound of 0.3% on frequency disorder

**Claim (verbatim).** See registry.

**Internal evidence.** Sec. III gives σ ≈ 10 MHz as the value consistent with the data, a central estimate; the Abstract and Sec. V call ≈0.3% an upper bound. No confidence level or exclusion procedure is given. In Fig. 3 the lower edges of the simulated bands reach 0.0054 only well above 10 MHz, so even with that input, one device realization does not exclude σ somewhat above 10 MHz (read by eye; the bands are not defined). The input itself is in question (C-01). Port asymmetry or noise would add to A and make a disorder value inferred from it too high, so the larger A of the printed maps does not by itself show larger disorder.

**Literature.** 0.22% was obtained for 1D NbN arrays from many devices with a likelihood analysis [C-001]; a value near 0.3% is plausible, which is not the same as measured.

**Alternatives.** Larger disorder, up to the level that the six maps suggest (about 1%).

**Standard practice.** A bound needs a stated probability and a procedure that yields it (P-2, P-16).

**Strongest reading.** Disorder is weak compared with J = 83 MHz (2.4% of f0): the maps stay mode specific and close to the disorder-free simulation (B-01). No bound as tight as 0.3% is established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Sec. III; paper: Figs. 2, 3, 6; C-001
- **Would settle it:** Per-mode A for all 14 modes, then P(A_sim ≤ A_measured | σ) and the σ excluded at a stated confidence.
- **Summary:** Only weak disorder relative to the coupling is shown; 0.3% is neither a constructed bound nor consistent with plotted maps.

### C-04: Comparable to NbN on Si

**Check.** The cited paper reports 0.22 +0.04/−0.03% for NbN arrays on silicon [C-001], so the source value is right; the comparison inherits the uncertainty of C-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** C-001
- **Would settle it:** A secure σ for this device.
- **Summary:** Reference value is correct; this device's value is not secure.

### C-05: Coupling disorder has smaller influence

**Claim (verbatim).** See registry.

**Internal evidence.** PR is nearly flat in σJ (Fig. 8). For A at η ≈ 0.25, going from σJ = 0 to 8 MHz raises it from about 0.0055 to about 0.009, roughly 4×10⁻⁴ per MHz, against roughly 5×10⁻⁴ per MHz of on-site disorder in Fig. 3. Per MHz the two are comparable.

**Alternatives.** Coupling disorder could be smaller in absolute terms than on-site disorder; this is not argued.

**Strongest reading.** PR is insensitive to σJ; adding σJ can only raise A, so ignoring it does not lower an upper limit on σ, but it can lower a central estimate of σ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 8
- **Would settle it:** A joint fit in (σ, σJ).
- **Summary:** True for PR, not clearly for A.

### C-06: Coupling-disorder bound of 2.5 MHz

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 8 is computed with σ fixed at 0.3%. A plateau below 2.5 MHz means the data cannot separate small values; it does not exclude larger ones. At σJ = 5 MHz the η ≈ 0.25 band still reaches down to about the measured line, and if σ is smaller than assumed, larger σJ fits.

**Alternatives.** Trade-off between σ and σJ.

**Strongest reading.** Large coupling disorder (tens of percent of J) is disfavoured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: App. G
- **Would settle it:** A joint likelihood in (σ, σJ) with a stated confidence level.
- **Summary:** A plateau is not an exclusion, and the result is conditional on σ.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
