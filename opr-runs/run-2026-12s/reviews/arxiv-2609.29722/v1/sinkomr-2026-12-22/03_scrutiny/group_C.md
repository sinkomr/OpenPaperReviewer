# Group C

### C-01: AAA ratio with 1/sqrt(v_g)

**Check.** η ratio 1.775/0.717 = 2.48; times sqrt(2866.6/2152.5) = 1.154 gives 2.86. The arithmetic is right; what it implies is judged in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** 2.48 × sqrt(2867/2153) = 2.86.

### C-02: Group-velocity deviations

**Claim (verbatim).** "Deviations from this leading-order behavior are associated with ... variations in waveguide group velocity" (Abstract; Secs. III.C, V)

**Internal evidence.** The support is the AAA ratio (C-01) and a remark on SAA. The same factor applied to the AAS pair, which has nearly the same two velocities, moves the predicted ratio from 1.94 to 2.25 against an observed 2.03: the agreement worsens. Across all entries, multiplying by 1/sqrt(v_g) does not raise the correlation (antisymmetric class: 0.99 to 0.98; symmetric: 0.93 to 0.93).

**Literature.** No source is offered for a 1/sqrt(v_g) factor; the paper calls it heuristic. Eq. (7) concerns the density of states.

**Alternatives.** Derivation: at a two-mode anticrossing f± = (f1+f2)/2 ± sqrt((Δ/2)² + g²). The minimum splitting is 2g whatever the slopes of f1(k) and f2(k); slope sets the width of the crossing in k. Density of states, proportional to 1/v_g, sets a decay rate into a continuum, not this splitting. Velocity can correlate with mode shape, but η already contains the shape. Different k, profile and Bloch phase are confounded in the examples.

**Standard practice.** P-8: a correction factor should be applied uniformly.

**Strongest reading.** Slow and fast crossings have different mode shapes; no independent effect of v_g on 2g is shown. The claim is in the abstract but the paper's main message does not rest on it, so it is not marked headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. III.C; Eq. (7)
- **Would settle it:** Vary the waveguide dispersion at fixed mode profiles, or apply one velocity factor to all 16 entries and show the residuals shrink.
- **Summary:** The velocity factor helps one pair and worsens another, and a discrete splitting does not depend on the slope at first order.

### C-03: Phase at small k

**Check.** λ_B = 2a/0.063 = 31.7a; over one period the phase changes by 0.063 × 180° = 11°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 1(c)
- **Summary:** 2/0.063 = 31.7 lattice constants.

### C-04: Phase at large k

**Claim (verbatim).** "the much shorter Bloch wavelength λB ≈ 3.5a produces a rapid phase variation and a nearly π-phase shift between the two islands in adjacent periods." (Sec. III.C)

**Internal evidence.** λ_B = 2a/0.579 = 3.45a agrees. For islands one period apart (the text's 'adjacent periods'; Fig. 1(c)), Δφ = k a = 0.579 π = 104°. Nearly π would need k near π/a.

**Literature.** Not applicable.

**Alternatives.** The islands could be two periods apart (Δφ = 208°); neither the text nor Fig. 1(c) indicates this.

**Standard practice.** P-13.

**Strongest reading.** The phase varies much faster than at k = 0.063 π/a, but the islands are not close to opposite phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I (k = 0.579 π/a); Fig. 1(c)
- **Would settle it:** A statement of the island separation, if it is not one period.
- **Summary:** The phase step between islands one period apart is 104°, not nearly 180°.

### C-05: Bloch phase weakens the coupling

**Claim (verbatim).** "The different Bloch-phase structure may therefore contribute to the significantly weaker coupling observed at the larger wavevector." (Sec. III.C)

**Internal evidence.** Table I: 2g = 3.527 and 1.286 MHz (ratio 2.74) with η = 0.357 and 0.247 (ratio 1.45). The two crossings also differ in v_g (1425 vs 2839 m/s) and in waveguide profile. Eqs. (2) and (6) include the Bloch phase in η; Sec. III.C asserts the metric 'does not fully represent' the phase-sensitive interaction without showing how.

**Literature.** Not applicable.

**Alternatives.** Change of waveguide mode shape along the SA branch (which has an avoided crossing near k = 0.25, Sec. III.A); the general inadequacy of η (B-06); both remain.

**Standard practice.** P-9: no island-resolved or phase-removed calculation is shown.

**Strongest reading.** The SAA–SA splitting is larger at small k, where the two island phases are nearly equal. Why is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; Table I; Eqs. (2), (6)
- **Would settle it:** Recompute η with the Bloch phase removed for both SAA crossings, and show island-resolved contributions.
- **Summary:** The phase is already inside η, no test isolates it, and the phase figure quoted is wrong.

### C-06: AS branches exchange profiles

**Check.** Fig. 5(b) shows the two branches swapping field patterns. The panel labels give k = 0.2, 0.33, 0.46 while the caption says 0.1, 0.25, 0.4; one is wrong. The crossing near 0.33 π/a in Fig. 5(a) favours the labels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5(b) shows the exchange across the AS anticrossing.

### C-07: Waveguide hybridization as a secondary mechanism

**Claim (verbatim).** "intrinsic waveguide hybridization constitutes a distinct secondary mechanism that breaks the simple overlap scaling." (Sec. III.C)

**Internal evidence.** ASS–AS: η = 0.536 gives 0.042 MHz and η = 0.282 gives 0.111 MHz, anti-ordered. Both lie near the AS–AS crossing (k = 0.293, 0.406). The comparison 'AA branch follows the expected overlap trend' rests on one AA entry.

**Literature.** Not applicable.

**Alternatives.** Failure of the displacement-overlap proxy (B-06); phase cancellation between islands; η evaluated on a mode profile at a slightly different k.

**Standard practice.** P-9.

**Strongest reading.** The two ASS–AS crossings break the overlap ordering and occur where the AS branches are mixed. The word 'breaks' and 'distinct mechanism' go further than that coincidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I (ASS rows); Fig. 5
- **Would settle it:** Track 2g and η through the hybridization region, for example by tuning the second AS branch away.
- **Summary:** Hybridization is shown; that it causes the ASS–AS mismatch is inferred from two points.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
