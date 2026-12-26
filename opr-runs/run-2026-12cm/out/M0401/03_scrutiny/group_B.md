# Group B: zero-field bistability and pump ellipticity

### B-01: unpolarized emission below threshold

**Claim (verbatim).** "At zero magnetic field and under linearly polarized pumping, the PL below threshold is unpolarized" (p. 2)

**Internal evidence.** Fig. 1d shows low-power points near the sphere's centre. ρc is near zero below threshold (Figs. 2b, 4a). ρ0 is not: the lowest-intensity red points of Fig. 2c (0 T) and the low-power points of Fig. 4a reach ρ0 ≈ 0.2–0.35.

**Literature.** Not cited.

**Alternatives.** A positive noise floor of √(Sx² + Sy² + Sz²) at weak signal would produce this; no noise floor is given.

**Standard practice.** A dark or unpolarized-source measurement of the polarimeter's ρ0 bias (P-5).

**Strongest reading.** Below threshold there is no circular polarization; any total polarization is at or below an unstated noise level of a few tenths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 4a
- **Would settle it:** ρ0 of an unpolarized reference at the same count level
- **Summary:** ρc is zero below threshold; ρ0 is not shown to be, within an unstated noise floor

### B-02: random circular polarization above threshold

**Claim (verbatim).** "under linearly polarized nonresonant pumping the condensate randomly acquires right or left circular polarization above threshold" (abstract)

**Internal evidence.** Fig. 1d (points at both poles), Fig. 2a middle panel and Fig. 2b at 0 T (branches at ρc ≈ ±0.9) and Fig. 4a all show both handednesses at the same setting.

**Literature.** The same effect in an optically trapped condensate is reported in [C-001].

**Alternatives.** A slow drift of pump ellipticity during an acquisition could also give two branches; the narrow, symmetric window in Fig. 3a and the sharp bias with ellipticity make this unlikely. Shot-to-shot independence is not tested.

**Standard practice.** Counts of each outcome and a shot-sequence correlation would be good to have (P-20).

**Strongest reading.** As written, for pump powers inside the window of Fig. 2b.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** seen in several panels and in agreement with earlier work

### B-03: ellipticity biases the selection

**Claim (verbatim).** "Pump ellipticity biases this selection and changes a bimodal distribution into a unimodal one" (abstract)

**Internal evidence.** Figs. 2a and 3a,b: moving ρc^pump by a few percent from the balance point gives one branch of fixed sign.

**Literature.** [C-001] reports the same bias toward the pump's handedness.

**Alternatives.** None that would mimic a sign-following response.

**Standard practice.** Met in substance (P-6).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** clear and previously reported response

### B-04: bistability window of 15–18 mW

**Claim (verbatim).** "bistability occurs only within a narrow window of pump polarization around ρcpump = 0 and of pump power near threshold, between 15 and 18 mW" (p. 2)

**Internal evidence.** Fig. 1e (0 T) shows high values from about 15 to 18 mW. Fig. 2b (0 T), also at the balance point, has threshold near 14.1 mW, two branches from about 14.1 to 15.6 mW (±0.2) and one branch above 15.7 mW. The two ranges barely overlap (P-16). The paper does not say whether they are different spots, days or power calibrations.

**Literature.** Not applicable.

**Alternatives.** A different threshold in the two runs would reconcile them; not stated.

**Standard practice.** Both datasets referred to their own measured threshold.

**Strongest reading.** Bistability is confined to a narrow range of ellipticity and to powers just above threshold; the absolute range is not reproducible between the two figures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, Fig. 2b
- **Would settle it:** the thresholds and acquisition conditions of Figs. 1e and 2b
- **Summary:** Figs. 1e and 2b give different power windows at 0 T

### B-05: dip statistic as measure of bimodality

**Claim (verbatim).** "The test discriminates between unimodal and multimodal distributions, and the resulting dip statistic serves as a measure of the strength of bimodality." (p. 2)

**Internal evidence.** For two sharp peaks with weights p and 1 − p the dip is about min(p, 1 − p)/2, so it mixes the balance of the two outcomes with their separation. A Monte Carlo run for this review (20 000 uniform samples of 100 points) gives a 95th percentile of 0.051, the least favourable unimodal case. The colour scales start below that and no threshold is marked (P-24). The colour bar of Fig. 1e reads "BC", the caption says dip test.

**Literature.** The test is that of [C-008].

**Alternatives.** Not applicable.

**Standard practice.** A significance contour or p value, and the shot number for Fig. 3 (P-20, P-21).

**Strongest reading.** Dip values well above 0.05 (the bright regions) indicate two populations; values near the floor do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3a
- **Would settle it:** dip maps with the null threshold for the actual shot number marked
- **Summary:** usable measure, but no null level and an unexplained "BC" label

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
