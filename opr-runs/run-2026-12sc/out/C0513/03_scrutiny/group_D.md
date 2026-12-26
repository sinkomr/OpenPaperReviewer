# Group D: Velocities, modes and junction number

### D-01: Swihart velocities of the film

**Claim (verbatim).** "we find 𝑐𝑐0 = 5.4 × 10−3 𝑐𝑐; 𝑐𝑐𝑁𝑁 = 3.8 × 10−3 𝑐𝑐" (Sec. 4.1, p.10)

**Internal evidence.** c0/c = sqrt(6 x 6 / (2 x 10 x 250^2)) = 5.37e-3; cN = c0/sqrt2 = 3.80e-3. Both reproduce. t is set equal to s = 6 Å although t is the barrier and s the period.

**Literature.** The formulas agree with [C-001].

**Standard practice.** With lambda_ab = 250 nm both are ten times smaller.

**Strongest reading.** Formula and arithmetic are correct.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: p.10; C-001
- **Would settle it:** An independent lambda_ab and barrier thickness for this film.
- **Summary:** The arithmetic is right for the stated inputs, but lambda_ab = 25 nm is in doubt, and no uncertainty is given.

### D-02: Bi-2212 comparison velocity

**Check.** c_N/c = 0.5 sqrt(12 x 15.5 / (25 x 1700^2)) = 0.80e-3. [22] was not readable (the arXiv copy gave figures only). [C-001] gives (3.0 ± 0.6)e5 m/s, which is 1.0e-3 c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.10; C-001
- **Summary:** The stated parameters give 0.80e-3 c, close to the quoted value and to an independent Bi-2212 estimate.

### D-03: Limited set of resonant modes

**Claim (verbatim).** "our system exhibits a very limited number of resonant modes (corresponding to Swihart velocities 𝑐𝑐0 , 𝑐𝑐𝑁𝑁 and 𝑐𝑐𝑆𝑆𝑆𝑆 = 1.2𝑐𝑐𝑁𝑁 )" (Conclusions, p.14)

**Internal evidence.** Ratios of the listed periods are 3 : 2 : 1.5 : 1.2 : 1 relative to 4.25, exactly the ratios of 1/4, 1/6, 1/8, 1/10, 1/12. c0/cN is then 1.5 against a predicted 1.414, and cSL = 1.2 cN is 12/10. Table 2 gives (0,2)/(N,3) one value although 2c0 = 2.83 cN and 3cN differ. N_eff computed from each row is 2.3e3 to 2.5e3, a consistency that follows from the labels being chosen to fit.

**Literature.** Eq. (1) of [C-001] has modes n = 1..N only; there is no mode n = 0; c0 is the velocity Eq. (6) gives for the middle mode n = (N+1)/2 (or for an uncoupled junction), not a second fundamental. In small mesas modes are identified from step voltages tuned with field.

**Alternatives.** Any few numbers near ratios of small integers can be labelled with two velocities, three harmonics and one extra mode.

**Standard practice.** No prediction is tested (P-12).

**Strongest reading.** The listed numbers can be described approximately by these labels.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Tables 2, 4; C-001
- **Would settle it:** Field-tuned step positions matching predicted voltages with one set of parameters.
- **Summary:** The mode labels are fitted to five unverified numbers with free harmonic index and an ad hoc extra mode.

### D-04: Superluminal attribution

**Claim (verbatim).** "The only "extra" thing is the period ∆𝑗𝑗 = 5.1 × 10−5 А, which we on probation attributed to the superluminal (SL) mode" (Sec. 4.1, p.11)

**Internal evidence.** The paper says "on probation" and offers a different effective junction number as an alternative.

**Literature.** In [C-001] superluminal resonances are identified from step voltages with known N.

**Alternatives.** A grid value (0.51/10).

**Standard practice.** Stated limitation, so at most Minor here; the conclusion restating cSL is judged in D-03.

**Strongest reading.** None beyond a label.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: p.11; C-001
- **Would settle it:** As for D-03.
- **Summary:** The attribution is stated as tentative and rests on one unverified period.

### D-05: Effective junction number

**Claim (verbatim).** "we find an estimate for the effective number of active (phase-locked) intrinsic Josephson junctions in the studied sample: 𝑁𝑁𝑒𝑒𝑒𝑒𝑒𝑒 ~104 ." (Sec. 4.1, p.12; restated in Conclusions)

**Internal evidence.** Neff = dUH 2L / (cbar Phi0). (N,1): 6.4e-4 V x 8.6e-3 m / (1.14e6 m/s x 2.07e-15 Wb) = 2.33e3. (0,1): 9.6e-4 x 8.6e-3 / (1.62e6 x 2.07e-15) = 2.46e3. (N,2): 13e-4 gives 2.37e3. (0,2): 19e-4 with 2c0 gives 2.44e3. The quoted 1e4 is four times larger. With lambda_ab = 250 nm the result would be 2.4e4.

**Standard practice.** The inputs dUH and cbar are themselves unsupported (C-04, D-01).

**Strongest reading.** A number of order 1e3 to 1e4 follows from the assumptions, depending on lambda_ab: 250 nm would give 2.4e4. But the paper states 250 Å (p.10) and uses it in its velocities, which gives 2.4e3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04, D-01
- **Basis:** paper: Eq. (12), Table 4, Table 1
- **Would settle it:** Recompute; then justify lambda_ab and Ryx.
- **Summary:** Eq. (12) with the stated values gives about 2.4e3, not 1e4.

### D-06: Total junction number

**Check.** w/s = 800 um / 0.6 nm = 1.3e6, taking w as the extent along c as Table 1 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** A 800 um extent along c with 0.6 nm spacing gives about 1e6 layers, more than 1e4.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
