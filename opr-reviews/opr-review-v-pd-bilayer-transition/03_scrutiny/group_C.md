# Group C: Field-temperature equivalence test

Re-read before this group: Sec. III B (pp. 3–4), Fig. 1(d), Fig. 2(a), (b), Fig. 3, S4.

### C-01: Lower halves of the 122 Å film coincide after the shift

**Claim (verbatim).** "In the 122 Å film, the lower halves of all curves approximately coincide, from the 3 mΩ resolution floor, R/Rn ≈ 2 × 10−3, to Rn/2 [Fig. 3(a)]. Up to 0.27 T their width increases by about 20 mK or less." (Sec. III B, p. 3)

**Internal evidence.** Fig. 3(a) shows the curves collapsing between the dotted 3 mΩ floor and Rn/2; Fig. 3(c) (filled blue) shows widths of about 83–97 mK between 0.02 and 0.27 T, falling slightly at the highest fields. S4 gives the numbers: with linear interpolation in R, widths 81–97 mK and a slope of 18 ± 20 mK/T (about 5 mK over 0.27 T); with interpolation in ln R, 65–83 mK and 70 ± 9 mK/T (about 19 mK over 0.27 T). The statement "about 20 mK or less" covers both. The paper also states the resolution of the test: one 10 mT field step equals about 50 mK in T*, comparable to the width itself. Because S is defined from the 50% points, coincidence at Rn/2 is built in; the test is the width from 1% to 50%, which is what is reported.

**Literature.** Not needed beyond the definition of the test.

**Alternatives.** (1) Interpolation artefact: tested with two interpolations (S4). (2) Coarse field step hiding a broadening: a broadening of a few tens of mK could be hidden; the claim's wording ("about 20 mK or less") allows for this. (3) Below the 3 mΩ floor nothing is tested, as stated.

**Standard practice.** P-16 (robustness to processing) is met by the two interpolations; P-39 (scaling collapse: range, how parameters were fixed, sensitivity) is met: S comes from an independent fit, the range is stated, and the sensitivity is shown. P-24 (resolution) is stated as R/Rn ≈ 2 × 10⁻³.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), (c); S4

### C-02: Upper half of the 122 Å transition widens from 29 to 223 mK

**Check.** Fig. 3(c) open blue squares rise from about 30 mK to about 225 mK at 0.27 T, as stated, and S4 gives the 90% line slope 0.236 T/K against S = 0.206 T/K, consistent with the widening.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Upper-half widening as expected for flux flow

**Check.** Flux-flow resistance grows with field in proportion to B/Bc2 (Bardeen-Stephen; the abstract of Ref. [23], C-015, reports a flow resistivity in agreement with the empirical laws of Kim and co-workers), so the approach to Rn spreads out in field; that is the expected behaviour and is what is seen. S4 argues against a spread of local slopes as the alternative: a spread large enough (about 16% of S) to widen the upper half would also widen the lower half, which allows at most 4%. That argument assumes the slope spread is independent of local Tc, which S4 says. The phrase "as expected" claims consistency, which holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: In the 90 Å film the lower half widens from 27 to 109 mK

**Claim (verbatim).** "In the 90 Å film [Fig. 3(b)], the upper half widens from 33 to 59 mK. The lower half, in contrast, widens from 27 to 109 mK as µ0H50 increases from 0.01 to 0.07 T." (Sec. III B, p. 4)

**Internal evidence.** Fig. 3(b) shows the tails fanning out in T* below about 10⁻¹ R/Rn; Fig. 3(c) orange filled circles rise from about 27 to about 109 mK and open circles from about 33 to about 58 mK. The 1% line in Fig. 2(b) has a lower slope (0.19 T/K) than the 50% line (0.313 T/K), which is the same observation in another form. The field step for this film (5 mT) corresponds to about 16 mK in T*, much smaller than the 80 mK change, and S4 states that the two interpolations agree within a few mK. The data grid is fine enough to resolve the effect.

**Literature.** Not needed.

**Alternatives.** (1) Interpolation or field-step artefact: excluded by the grid and S4. (2) A temperature error that grows with field (e.g. thermometer magnetoresistance, P-53): at 0.07 T in a PPMS, thermometer magnetoresistance is not expected to produce an 80 mK error, and the same set-up shows no comparable effect in the 122 Å film up to 0.27 T, which acts as a control. (3) Current-driven effects: these are about why the tail broadens (D-04), not whether it does.

**Standard practice.** P-7 (a comparison in which the effect should be absent): the 122 Å film measured the same way serves as one. P-16 met.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), (c); Fig. 2(b); S4

### C-05: The lower half of the 90 Å transition cannot be described by a common shift

**Check.** Follows from C-04 and the definition of Eq. (3): if a common shift with a single S applied, the widths would be field-independent. The width quadruples. The phrase "common shift" here means a uniform shift with one slope, which is how the paper defines it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: 122 Å coincidence consistent with a local-Tc distribution with one slope

**Claim (verbatim).** "In the 122 Å film, the near coincidence of the lower halves is consistent with a distribution of local Tc in which all regions have nearly the same slope [29, 35]." (Sec. III B, p. 4)

**Internal evidence.** S4 derives the first-order width change 1 + gµ0H/S² for a correlation δS = g δTc and finds g = 0.009 ± 0.010 or 0.045 ± 0.006 T/K² depending on interpolation, against g = −0.10 T/K² if the difference between the two films applied within one film. That rules out the between-film slope change as the within-film relation. The zero-field transition has a finite width (about 80 mK for the lower half) and a rounding far above Tc (E-04), which is the premise of a Tc distribution.

**Literature.** The abstract of Ref. [35] (C-008) reports that in random-resistor-network models the transition width of 2D superconductors is set mainly by disorder and that tails can arise from distributions of local Tc. It supports the general picture of a local-Tc distribution.

**Alternatives.** An intrinsic (homogeneous) broadening that does not change with field would also give coincidence; the paper states "consistent with", which does not exclude it.

**Standard practice.** P-38 (width intrinsic or from a Tc spread): addressed by argument, not by a spatially resolved probe; the claim is phrased as consistency.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S4, Fig. 3(c); C-008

### C-07: Slope–Tc correlation not found in 122 Å, not excluded in 90 Å

**Check.** S4 supports both halves: for the 122 Å film g is small with both interpolations; for the 90 Å film the 1% and 90% criteria have effective slopes 0.19 and 0.35 T/K, the first-order formula is not accurate for so large a change, and the 122 Å constraint does not transfer. The statement is accurate. It matters for D-03 and D-04, because a slope that varies with local Tc would broaden the tail without any extra dissipation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-08: The field affects the two films differently despite the same H50(0) and ξ(0)

**Claim (verbatim).** "The field affects the two films differently, although they have nearly the same µ0H50(0) and ξ(0) (Table II)." (Sec. III B, p. 4)

**Internal evidence.** C-01 and C-04 give the difference; B-06 and B-07 give the equality of H50(0) and ξ(0). Up to µ0H50 = 0.08 T the upper halves of both films widen by about 30 mK (Fig. 3(c): 122 Å from about 30 to about 60 mK; 90 Å from 33 to 59 mK), while only the 90 Å lower half widens. The comparison is made at equal µ0H50, which is the fair axis.

**Alternatives.** The two films also differ in temperature range (the 90 Å data are at t > 0.9, the 122 Å data down to t = 0.6) and in T* resolution (16 vs 50 mK per field step). In the overlapping range of µ0H50 below 0.08 T both differences are small compared with the 80 mK effect.

**Standard practice.** P-17: two films, one each. The observation is about these two films, and the claim does not generalize.

**Strongest reading.** As written, for these two films.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), Table II

## Group C summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-07, C-08
- Registry changes made in this phase: none
