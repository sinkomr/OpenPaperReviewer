# Group D: population statistics

### D-01: Independent post-classification checks

**Claim (verbatim).** "These quantities were not used to assign bubble type; they provide independent post-classification checks on whether the two experimental populations remain distinct." (Sec. IV.B, p. 4)

**Internal evidence.** Classification used only the core stream. A stream is easier to resolve in a larger ring (Fresnel scale sqrt(λ·Δf) ≈ 31-35 nm at 200-300 kV and Δf = 500 µm, against a median radial distance of 46 nm for Type-II; a calculation of this review), so size may enter the labels. Area and radial distance are both size measures, so the four tests are not four independent lines. The paper does not offer these differences as proof of topology (Sec. IV.B, p. 5).

**Literature.** None needed.

**Alternatives.** The separation may reflect which objects let a stream be seen, not their topology.

**Standard practice.** Size-matched comparison, or a classification whose sensitivity to size and noise is measured on simulated images.

**Strongest reading.** The two hand-classified groups differ in size and induction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; Fig. 4
- **Would settle it:** Injection of simulated Type-II and III bubbles of several sizes into experimental noise, classified blind.
- **Summary:** The quantities were not inputs to the rule, but stream visibility may depend on size; the paper rests the Type-III reading elsewhere.

### D-02: Size differs

**Claim (verbatim).** "The results confirmed the two populations differ significantly in projected area (q = 0.003), radial distance (q = 3.62 × 10−4 ), and projected magnetic induction (q = 0.003)." (Sec. IV.B, p. 5)

**Internal evidence.** Bin centres read from Fig. 4(a) give medians 7.9e3 and 1.38e4 nm² (n = 14, 11) and a two-sided Mann-Whitney p ≈ 0.0016 (normal approximation, U = 135 of 154), consistent with q = 0.003 after Benjamini-Hochberg over four tests. Medians are given as effect sizes; the number of fields, sweeps and specimens is not.

**Literature.** None needed.

**Alternatives.** Selection, treated under D-01.

**Standard practice.** State the sampling unit and field of view.

**Strongest reading.** As written, for the classified groups.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The area test recomputes from the histogram (p ≈ 0.0016).

### D-03: Joint distributions differ

**Check.** p = 1.0×10⁻⁴ equals 1/10001, the smallest value the test can return, so it should be read as p ≤ 1e-4. The joint test inherits the selection issue of D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B
- **Summary:** p = 1.0e-4 is the floor of 10,000 permutations; features are partly redundant.

### D-04: Helicity profiles

**Claim (verbatim).** "The Type-III helicity profile changes more sharply near the Bloch-line position (θ = 0) and remains flatter away from it, like Type-I bubbles. Alternatively, Type-II bubbles are closer to a linearly decreasing helicity, like a uniform magnetization." (Sec. IV.B, p. 5)

**Internal evidence.** Type-III is somewhat flatter and steeper than Type-II, mainly near θ = -π. Both experimental curves have plateaus near ±π/2 and a step at θ = 0; at θ ≈ -0.5 rad the Type-II value is about 1.2 rad against 0.5 rad for the uniform-domain line (read, ±0.15). No Type-I curve is shown and no test is given.

**Literature.** None needed.

**Alternatives.** Ridge geometry differences.

**Standard practice.** A sharpness parameter with uncertainty per group.

**Strongest reading.** Type-III profiles are slightly more step-like than Type-II.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fitted step widths with intervals, and a Type-I profile.
- **Summary:** Differences are modest; Type-II is far from linear, and no Type-I profile is plotted.

### D-05: Trends agree with simulation

**Claim (verbatim).** "Although the absolute values differ between experiment and simulation, the relative trends agree: Type-III bubbles are generally larger, less eccentric, and have weaker projected induction than Type-II bubbles." (Sec. IV.B, p. 4)

**Internal evidence.** Fig. 4 shows the same ordering in size and |B|. The experimental eccentricity difference is not significant (q = 0.163); simulated n = 16 and 7, with no test, and their selection from the tracked bubbles is not described. Absolute values differ by about 2 in area and in |B|.

**Literature.** None needed.

**Alternatives.** Three binary orderings can agree by chance with probability of order 1/8 if independent; size and contrast are linked.

**Standard practice.** Simulated images processed like the data.

**Strongest reading.** Size and induction orderings agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-d
- **Would settle it:** The same pipeline applied to simulated Fresnel images.
- **Summary:** Directions agree; eccentricity is not significant and the simulated groups are small.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
