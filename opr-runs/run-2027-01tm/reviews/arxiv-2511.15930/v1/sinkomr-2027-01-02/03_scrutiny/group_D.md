# Phase 3: Group D: Transport models

### D-01: Matrix form of the LB equations

**Check.** Eq. 7 sets G_ii = -sum_k T_ik, so sum_j G_ij mu_j = -(sum_j T_ji mu_i - T_ij mu_j) when row and column sums agree: minus Eq. 5. Writing mu (an energy) with e^2/h also needs a factor 1/e. No effect on results.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. 5-7
- **Would settle it:** Flip the sign in Eq. 7.
- **Summary:** With G as defined in Eq. 7, Eq. 6 has the opposite sign to Eq. 5.

### D-02: General potential solution

**Claim (verbatim).** "Here, we provide a general solution for an injected current lead pair i, j." (Sec. III.B, Eq. 8)

**Internal evidence.** For N = 8, i = 1, j = 5, k = 0.3, Eq. 8 as printed gives V2 = -80.6 V_app; a direct solution of the stated T matrix (T_i,i+1 = 1 + k, T_i,i-1 = k; V_1 = 0, V_5 = 1, no current at other leads) gives 0.771 (or 0.0095 for the opposite chirality). The second branch reproduces the direct solution. The analogous expression in C-001 has exponent (j-1) with source lead 1, that is r^(k-i).

**Strongest reading.** With (k-i) in the first branch the formula is usable. The fits solve the linear equations numerically, so results are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 8; C-001
- **Would settle it:** Correct the exponent and state the chirality convention.
- **Summary:** The first branch of Eq. 8 has r^(k-j) where r^(k-i) is needed; as printed it gives negative potentials of magnitude far above the applied voltage.

### D-03: Central Hall resistance formula

**Check.** A direct solution for N = 8 (T_i,i+1 = 1 + k, T_i,i-1 = k; source and drain 5 and 1; R = (V3 - V7)/I) gives deviations from RK of 0.0165, 0.080 and 0.22 at k = 0.1, 0.25, 0.5; Eq. 9 gives 0.0164, 0.077 and 0.20. Eq. 9 equals V_H/V_app exactly; I = (h/e^2)^-1 V_app only to order r^(N/2). Strongest reading: Eq. 9 is a good leading-order result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 9
- **Would settle it:** State it as leading order or divide by the current.
- **Summary:** Eq. 9 is the Hall voltage over applied voltage; the resistance also divides by the source current, adding a correction of order r^(N/2).

### D-04: Figure 3 values

**Claim (verbatim).** "The reduction in quantization is shown in Fig. 3, as a function of k and number of leads." (Sec. III.B, Fig. 3)

**Internal evidence.** At N = 8, k = 0.1 Fig. 3(a) reads about -3.9 (10^-3.9 = 1.3e-4). Eq. 9 gives 1.6e-2 and the direct solution of D-03 1.65e-2. The two-terminal deviation, 1 - h/(e^2 R_2T), equal to about 2r^4 = 1.4e-4, matches the figure; likewise 2r^8 for N = 16. The figure would agree with Eq. 9 only if its N were half the N of the text.

**Strongest reading.** Non-chiral states reduce quantization, and much more strongly at N = 8 than Fig. 3 shows. The qualitative conclusion is strengthened.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 9, Fig. 3
- **Would settle it:** Replot Fig. 3 from the Hall resistance, or define its N.
- **Summary:** Fig. 3 matches the two-terminal deviation, about 2r^(N/2), not the central Hall deviation of Eq. 9; at N = 8, k = 0.1 it is low by about 100.

### D-05: Reduction is significant

**Check.** Confirmed by direct solution (D-03). The statement holds despite the error in Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B
- **Summary:** The direct solution gives percent-level deviations at k = 0.1 with eight leads, far above metrological levels.

### D-06: Scattering mitigates

**Check.** Direct solution for N = 16 gives 1.4e-4 against 1.65e-2 for N = 8 at k = 0.1. C-001 reaches the same conclusion with added floating probes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 9; C-001
- **Summary:** Deviation scales as r^(N/4) with r < 1, so it falls with N; the cited theory says the same.

### D-07: Large Hall angle limit

**Check.** C-007 says the two pictures give identical resistances when sigma_xx = 0, even in nonlocal geometries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** The source states that LB edge predictions and Laplace solutions coincide when sigma_xx = 0.

### D-08: Combined model as a bound

**Check.** Coupling also lets non-chiral carriers relax into the bulk, which changes how k appears in terminal resistances, not only the total conductance. No test is given. The combined fit should be read as a phenomenological parallel-channel model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D.1
- **Would settle it:** A model with distributed edge-bulk coupling, or a source.
- **Summary:** Edge-bulk coupling is argued only by "additional scattering channels"; no calculation or source supports the bound.

### D-09: Lead-spacing correction

**Check.** Reviewer refits of the chiral+non-chiral model: k = 0.158 (factor 1.8) and 0.132 (factor 1), weighted error 756 and 717 ohm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D.1
- **Summary:** Removing the 1.8 factor changes the chiral+non-chiral error by about 5% and k by about 16%, without changing any ranking.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
