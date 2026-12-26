# Group A: Protocol and measurement speed

### A-01: Sub-second resolved maps

**Claim (verbatim).** "enables measurement of frequency- and time-resolved relaxations with sub-second temporal resolution in flux-tunable superconducting qubits" (Abstract)

**Internal evidence.** Fig. 2(a) spans 500 one-MHz steps with a stated 0.78 s per column; 500 × 1.5 ms = 0.75 s agrees. Individual switches are visible in the embedded raw image.

**Literature.** No outside source is needed for the capability.

**Alternatives.** Structure could be processing; the maps shown in Fig. 2 are estimates without smoothing and the switching is visible in them.

**Standard practice.** Per-point precision is not given (P-3); see A-02. The Fig. 2(b) data have a time step near 1.02 s (SM: 200 samples ≈ 204 s), so "sub-second" does not describe every data set, a note for C-02 (P-12).

**Strongest reading.** As written, as a capability, demonstrated on Q1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), p. 3
- **Summary:** The Device A Q1 map has 500 frequencies per 0.78 s sweep.

### A-02: More than 100× faster

**Claim (verbatim).** "Here we use the protocol of Ref. [27] to estimate Γ1 more than 100× faster than conventional decay measurements" (Sec. II, p. 2)

**Internal evidence.** No measurement here compares the adaptive and a conventional estimate at equal precision. The prior, α, β and the posterior width per point are not stated.

**Literature.** Ref. [27] reports its speed-up on fixed-frequency qubits with τ ≈ 0.51 T̂1 (and ≈ 0.98 T̂1 in another run), not 0.1 [C-005]. The figure therefore does not carry over without argument.

**Alternatives.** Speed can always be bought with precision. Binomial Fisher-information estimate (calculation, ideal readout): relative standard error = sqrt(p(1−p)/N)/(x e^−x), with x = Γ1τ, p = e^−x. For x = 0.1, N = 30 it is 0.59; with 5% excited-state misreading about 0.77; at x = 1.6 it is 0.23. The informative prior narrows the quoted posterior but not the data content.

**Standard practice.** Give the per-point uncertainty and the reason for c (P-3, P-16). The graininess of the maps is consistent with ~60% noise per pixel.

**Strongest reading.** Each estimate takes about 1.5 ms; how precise it is remains unstated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2; C-005
- **Would settle it:** Repeat one map point many times at c = 0.1 and against a full decay fit, and quote the spread of Γ̂1.
- **Summary:** No precision or head-to-head comparison is given for the c = 0.1 used here.

### A-03: 1.5 ms per estimate

**Check.** 0.78 s / 500 = 1.56 ms. The stated cycle parts (1.5 µs, 3 µs, 2.2 µs and τ) sum to about 10 µs, or 0.3 ms for 30 cycles, so the rest is overhead the paper does not itemize; this does not affect the total.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.78 s divided by 500 frequencies gives 1.56 ms.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
