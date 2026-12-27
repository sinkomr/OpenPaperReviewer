# Phase 3: Group C: Protocols and convergence speed

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### C-01: Bayesian spin thermometry implemented

**Claim (verbatim).** "we implement Bayesian thermometry with non-equilibrium spin-based single-atom probes immersed in an ultracold atomic bath." (Abstract, p. 1)

**Internal evidence.** Fig. 4 shows sequential posteriors over 550 measurements for each protocol, and Fig. 5 final estimates for 9, 8 and 11 datasets.

**Literature.** [C-001] did non-equilibrium thermometry with this system by chi-square fitting; [C-005] did adaptive Bayesian cold-atom thermometry with a different sensor.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 5; C-008
- **Summary:** Posterior updating on measured counts is shown for three protocols.

### C-02: Both optimised protocols converge faster

**Claim (verbatim).** "Both optimized protocols accelerate convergence" (Abstract, p. 1)

**Internal evidence.** Threshold numbers k_t from the deposited Fig. 6: means 246 (unoptimised, 9 datasets), 175 (a priori, 10), 106 (adaptive, 11). For TOF >= 950 nK the means are 185, 177 and 92; below 950 nK they are 368, 172 and 122. The ensemble curves of Fig. 7 first cross 1e-4 at k = 313, 234 and 125 [C-008].

**Literature.** [C-005] likewise reports that optimising the control time cuts the measurement number.

**Alternatives.** Dataset-to-dataset differences in probe number and drift add scatter (k_t for a priori ranges from 38 to 350); the baseline scans 0-1200 ms, including tau = 0, which carries no information.

**Standard practice.** Matched temperatures or a paired comparison on the same bath preparation (P-11, P-25).

**Strongest reading.** As written, as an average over the sampled temperatures against a uniform 0-1200 ms scan. Sec. III C itself says hot-bath unoptimised numbers are comparable to the optimised ones; the dataset scatter is large (median 204 against 175 for a priori).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 7; C-008
- **Summary:** Averaged over the datasets both need fewer measurements; for hot baths the gain is small, as Sec. III C says.

### C-03: Factor 2.5 speed-up

**Claim (verbatim).** "the adaptive protocol reducing the average number of measurements required to reach a prescribed precision by a factor of 2.5 compared with the unoptimized protocol." (Abstract, p. 1)

**Internal evidence.** Fig. 7 averaged curves (8 unoptimised, 9 adaptive datasets) cross 1e-4 at 313 and 125: 313/125 = 2.50. Per dataset (Fig. 6): 246.1/105.5 = 2.33. Two adaptive datasets (k_t = 37 and 17) end at the prior edge; without them 246.1/123.0 = 2.0. For TOF >= 950 nK including them: 185.2/91.5 = 2.0; excluding them: 185.2/123.8 = 1.5. The single example of Fig. 4(d) gives 168/118 = 1.4 [C-008]. "Precision" here is the posterior width, not the distance from TOF.

**Alternatives.** The factor depends on the baseline (range and grid of tau, all seven mF) and on the temperature mix.

**Standard practice.** Quote the factor with its spread and dataset selection, and against a reasonably chosen non-adaptive baseline (P-24, P-25).

**Defence.** The paper defines the factor on the averaged error curves (Sec. III D 2, Fig. 7), where it reproduces exactly. Fig. 7 uses nine adaptive datasets; Fig. 8 lists nine that omit the two edge-limited ones, so the 2.5 probably does not contain them (the deposit does not say). The temperature dependence is stated in Sec. III C.

**Strongest reading.** As written, as an average over the sampled temperatures, for a 1 % posterior width against this uniform scan. It is not a factor for hot baths and has no quoted uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 7; paper: Sec. III C; C-008
- **Summary:** The averaged curves give 313/125 = 2.5; per-run means give 2.0 to 2.3, so read it as approximate.

### C-04: Mean threshold numbers

**Claim (verbatim).** "the threshold is reached after k̄t, ado = 106 (41) and k̄t, apo = 173 (88) measurements, with no strong dependence on the bath temperature." (Sec. III C, p. 12)

**Internal evidence.** Deposited values give adaptive 105.5 (population s.d. 41.0), matching 106(41), and a priori 175.1 (90.5), not 173(88). The adaptive values at 1345 and 1421 nK (37 and 17) belong to the two estimates pinned at 1500 nK; a posterior cut off by the prior edge narrows artificially. Without them the adaptive mean is 123, still below the a priori 175 and the unoptimised 246, so the ranking stands [C-008].

**Standard practice.** Flag or exclude boundary-limited runs (P-14, P-26).

**Strongest reading.** Adaptive runs with posteriors inside the prior interval need about 120 measurements; a priori about 175 with large scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-008
- **Would settle it:** Repeat the two high-temperature runs with a prior extending well above 1500 nK.
- **Summary:** The adaptive mean includes two runs stuck at the prior edge; the a priori value differs from the data.

### C-05: Unoptimised cost at cold baths

**Claim (verbatim).** "about five times more measurements, kt,uo ≈ 500, are required for cold bath temperatures." (Sec. III C, p. 12)

**Internal evidence.** Unoptimised k_t: 496 (630 nK), 371 (765 nK), 237 (825 nK), and 167-212 from 975 to 1390 nK. 496/167 = 3.0 against the hot runs; against the adaptive run at 583 nK (137) it is 3.6. Read against the adaptive mean over all temperatures, 496/106 = 4.7, which may be what was meant [C-008].

**Strongest reading.** The coldest run needs about three times more measurements than the hot runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-008
- **Would settle it:** State the comparison behind "five times".
- **Summary:** The coldest run needs about three times the hot-bath unoptimised number; five fits only against the optimised mean.

### C-06: Inverse scaling with k

**Claim (verbatim).** "The fitted exponents of these power laws are α ≈ −1 for all three protocols." (Sec. III A, p. 10)

**Internal evidence.** Legend values -1.02, -1.04, -0.99; this is the expected narrowing of a posterior built from independent counts.

**Strongest reading.** As written, for the posterior width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** Exponents -1.02, -1.04, -0.99 are shown with the curves.

### C-07: Laboratory time favours a priori

**Claim (verbatim).** "When laboratory time is used as the resource, the a priori optimized protocol is favorable" (Sec. III C, p. 12)

**Internal evidence.** Deposited Fig. 13 means: a priori 58 min, unoptimised 116 min, adaptive 166 min [C-008]. The adaptive protocol is the slowest in time, which the abstract does not say.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13; C-008
- **Summary:** Mean times 58, 116 and 166 minutes support it.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
