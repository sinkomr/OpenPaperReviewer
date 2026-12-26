# Group C: relaxation and coherence

### C-01: T1 and T2Hahn at P1

**Check.** Table I matches Fig. 3e,f. The decays are visible in Fig. 3a,b; the five-electron echo trace has low contrast but a resolved decay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b,e,f; Table I
- **Summary:** Data, fits and table agree.

### C-02: consistency with stronger SOC

**Check.** 1/T1 rises 13-fold while the Rabi frequency squared rises 54-fold: the same direction, without a quantitative model, which the paper does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** A hedged consistency statement with the right sign.

### C-03: quality-factor increase

**Claim (verbatim).** "the number of π/2 rotations per T2∗ , or the quality factor, more than doubles from one to five electrons" (p. 4)

**Internal evidence.** Table I: T2*/Tπ/2 goes 1.9 → 21 (11×); T2Hahn/Tπ/2 goes 182 → 429 (2.4×). The next paragraph says rotations per T2* increase by more than an order of magnitude. The preceding clause, that the Rabi frequency grows faster than 'the decoherence rate', holds for 1/T2Hahn (3.1×) and 1/T2* (falls) but not for 1/T1 (13× against 7.3×).

**Strongest reading.** Rotations per T2* rise about 11-fold and per T2Hahn about 2.4-fold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Correct the quantity or the number.
- **Summary:** The T2* quality factor rises 11-fold; "more than doubles" matches the echo ratio.

### C-04: T2* rise read as noise suppression

**Claim (verbatim).** "T2∗ increases from 3.4 µs with one electron to 5.5 µs and 5.0 µs with three and five electrons, indicating that the quasistatic noise acting on the valence spin is partially suppressed at higher occupancy" (p. 4; Fig. 3c,g)

**Internal evidence.** 5.0 − 3.4 = 1.6 ± 0.86 µs (1.9σ); 5.5 − 3.4 = 2.1 ± 0.99 µs (2.1σ). P3 shows 3.6 → 6.0 (about 3σ, Fig. 3g); P2 and P4 show none. The text itself later calls the improvement 'marginal', while the conclusion says occupancy 'suppresses quasistatic dephasing'.

**Alternatives.** Ramsey averaging time and drift change T2*; fit-covariance errors do not include run-to-run scatter. Core-electron screening is one hypothesis, stated as plausible.

**Standard practice.** Repeated Ramsey runs with stated total time (P-18).

**Strongest reading.** T2* is not reduced at higher occupancy, and is higher at P1 and P3 in these runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** Repeated, interleaved T2* measurements per occupancy.
- **Summary:** The P1 rise is about 2 standard errors.

### C-05: charge noise limits T2*

**Claim (verbatim).** "the dephasing in the present device is likely dominated by charge noise coupling to the qubit frequency through the spin–orbit-induced Stark shift" (p. 5)

**Internal evidence.** No noise measurement or correlation with Stark shift in the main text.

**Literature.** 800 ppm devices have reached T2* = 120 µs [C-009], so 3–6 µs is not a hyperfine limit on that scale. T2* depends on field angle through the Stark shift [C-008].

**Alternatives.** Slow magnet or reference drift, bias-line noise, readout-induced heating.

**Strongest reading.** 'Likely' charge noise is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-008; C-009
- **Would settle it:** T2* against field angle or Stark shift at these sites.
- **Summary:** Hyperfine is plausibly negligible; charge noise is inferred, not tested.

### C-06: T1 spread between sites

**Check.** T1 runs from 11.6 ms to about 3 s. The text cites Fig. 3d and 3f where panels e and g are meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Visible in Fig. 3e.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
