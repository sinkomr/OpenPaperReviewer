# Group C: 2D competition and recovery

### C-01: Crossover in 2D

**Check.** Fig. 3a shows uniform probability 1 at 1000-1200 Ω and staggered 1 above about 1650 Ω over 400 runs per point. C, drive and saturation are not specified (see Topic 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows the crossover.

### C-02: Crossover resistance

**Check.** Fig. 3b: median about 1365 Ω, 95% interval about 1356-1374 Ω. This is sampling uncertainty only, for one choice of circuit and initial-condition parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Histogram median and interval are shown.

### C-03: Cause of the shifted crossover

**Claim (verbatim).** "Its displacement from the homogeneous linear-mode estimate, … results from the additional uniform-mode contribution of the common periodic drive." (Sec. III)

**Internal evidence.** The 1000 Ω estimate checks out if R_NN = 8 kΩ (not stated in Sec. III): equating 4/R_NN - (1/36)/R_U (staggered) with (35/36)/R_U - 4/R_NN (uniform) gives R_U = R_NN/8 = 1000 Ω. At 1365 Ω the same expressions give 0.48 and 0.21 mS, so the linear rates favour the staggered mode although both states are reached equally often.

**Literature.** None needed.

**Alternatives.** Initial-condition statistics (Eq. 24 amplitudes, not given) and saturation could also move the crossover.

**Standard practice.** P-8: the proposed cause is not tested.

**Strongest reading.** The crossover lies well above the linear estimate; a uniform drive is a plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Eq. 7
- **Would settle it:** Repeat Fig. 3a with the drive amplitude varied down to zero.
- **Summary:** No simulation without or with a varied drive is shown.

### C-04: Recovery after eight flips

**Check.** Fig. 3e: both targets above 0.98 at k = 8 with 400 runs each. What this says about memory is judged under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Fig. 3e shows both probabilities near 1 at k = 8.

### C-05: Return to either pattern

**Claim (verbatim).** "The crossover regime also enables the same feedback setting to return to either selected collective pattern after pseudospin perturbations." (Sec. III; abstract 'pattern recovery')

**Internal evidence.** Fig. 3d,e: at the single setting R_U = 1410 Ω both targets are recovered exactly for k = 0 to 10 flipped sites (uniform at about 0.99-1.0, staggered at 1.0), so the input decides which of the two is reached. The uniform-target success also stays near 0.98 up to k = 18, where the overlap Q with the target (Eq. 25) is zero; the staggered target is never reached from k = 11.

**Literature.** None needed.

**Alternatives.** The common periodic drive selects the sign and favours the uniform mode (the paper invokes it in Sec. III, C-03); this can explain the wide uniform basin. It does not explain the return to the staggered pattern, which depends on the input.

**Standard practice.** P-7: unrelated inputs and the opposite-sign uniform pattern are not reported. These are optional for the claim as written.

**Strongest reading.** As written, for up to about 10 flips at 1410 Ω (the paper states eight). The two basins are unequal: the uniform state is also the outcome for inputs carrying no information about it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. 3d,e
- **Summary:** One setting returns perturbed uniform and staggered inputs to their targets up to about 10 flips; the uniform basin is much wider than the staggered one.

### C-06: Operating region

**Check.** The criterion (smaller 95% Wilson lower bound above 0.90) is stated and the contour is shown. The reading of 'recovery' is judged under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The region is drawn with a stated criterion.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
