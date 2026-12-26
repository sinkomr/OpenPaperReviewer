# Phase 3: Group D: Dependence on the protocol

### D-01: Minimum-work protocol in both directions

**Claim (verbatim).** "We compare a linear ramp with the protocol of Schmiedl and Seifert that minimizes the mean work, in compression and expansion" (Abstract)

**Analysis.** Sec. III says the reverse protocol is λF(τP−t), and the deposit README says it "is not the optimum of the expansion". Own simulation of the true Schmiedl–Seifert expansion protocol: P differs from the reversed one by at most 0.002 and mean work by at most 0.005 kBT over r = 2–12 and τP = 0.1–20 τR. So the wording is wrong but no result changes; marked not headline for that reason (a wording correction leaves every conclusion standing).

**Checklist.** P-10.

**Strongest reading.** In expansion the protocol is the time reversal of the compression optimum, not the expansion optimum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-009; C-003
- **Would settle it:** Call the expansion protocol the time-reversed compression optimum and add the true optimum curve.
- **Summary:** In expansion the protocol is the time reversal of the compression optimum, not the expansion optimum.

### D-02: Protocol effect size

**Claim (verbatim).** "The choice of protocol changes this probability by a few percentage points at most" (Sec. VI)

**Analysis.** Between the two protocols tested, measured differences are at most 3.3 points (3.8 with per-run ratios); simulated up to 5.5 at 2 τR and about 7 beyond; amplitude changes P by about 16 points and direction by 30 or more.

**Checklist.** P-5.

**Strongest reading.** Measured ≤3.8 points; amplitude moves 15+ points.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; C-009
- **Summary:** Measured ≤3.8 points; amplitude moves 15+ points.

### D-03: Weak dependence on protocol shape

**Claim (verbatim).** "In this system the probability of free lunches is thus set mainly by the direction and amplitude of the driving, and only weakly by the protocol shape." (Abstract)

**Analysis.** The data compare a linear ramp with the mean-work optimum (and its reversal). Protocol shape at large includes a stiffness jump at t=0 followed by a hold for τP: w is then fixed by x0 and P equals Eq. (6) or (7) at any duration. At r=11.96 and τP=2 τR that gives 0.37 against a simulated 0.49 (compression, linear; measured 0.48) and 0.10 against a simulated 0.24–0.29 (expansion; measured 0.16–0.18, lowered by the calibration deficit), as large as or larger than the change from r≈4 to r≈12 in compression. Duration also moves P by about 10 points at r=12. The paper's own Sec. V notes other protocols reaching 65–95% in other systems. **Defence.** The paper compares two protocols (Sec. I) and Sec. V allows that shaping the work distribution can change P a lot in other systems, but the abstract’s statement is about this system and is not limited to the two shapes. What is established: between linear and mean-work-optimal ramps at these settings, shape changes P by a few points.

**Checklist.** P-3, P-5.

**Strongest reading.** Shown for two related shapes only; the paper's own quench values imply a step protocol changes P by more than 10 points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (6)-(7), Figs. 3, 4
- **Would settle it:** Restrict the statement to the two protocols, or measure a quench-and-hold or other markedly different shape.
- **Summary:** Shown for two related shapes only; the paper's own quench values imply a step protocol changes P by more than 10 points.

### D-04: Sign of the protocol effect in compression

**Claim (verbatim).** "In compression the optimal protocol gives fewer free lunches than the linear ramp" (Sec. VI)

**Analysis.** Weighted mean of the five longest durations at r≈12: −1.1 ± 0.3 points (similar at r≈2 and 4). At the shortest durations the model difference is ≤+0.4 points; the paper states that the difference vanishes there.

**Checklist.** P-7.

**Strongest reading.** Holds at longer durations (−1.1 ± 0.3 points); vanishes or reverses slightly at the shortest.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-009
- **Summary:** Holds at longer durations (−1.1 ± 0.3 points); vanishes or reverses slightly at the shortest.

### D-05: Expansion differences

**Check.** Measured 0.8–3.3 points; model to 5.5 at 2 τR; after rescaling each run by its mean-work factor the data follow the model to within about 0.4 point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-009
- **Summary:** Recomputed.

### D-06: Gaussian expectation

**Check.** Own simulation: (W−ΔF)/σ = 0.33, 0.29, 0.45, 0.34; Gaussian P 0.371→0.385 (compression) and 0.328→0.367 (expansion).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV B
- **Summary:** Recomputed.

### D-07: Measured skewness reduction

**Claim (verbatim).** "measured change of the skewness, −0.59 ± 0.07 in compression and +0.38 ± 0.05 in expansion, agrees with the model, −0.50 and +0.42." (Sec. IV B)

**Analysis.** Own bootstrap over the five longest durations: −0.58 ± 0.07 and +0.38 ± 0.05.

**Checklist.** P-2.

**Strongest reading.** Reproduced with own bootstrap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-009
- **Summary:** Reproduced with own bootstrap.

### D-08: Attribution to skewness

**Claim (verbatim).** "we attribute this to the reduction of the skewness of the work distribution" (Sec. VI)

**Analysis.** The Gaussian part alone favours the opposite sign, so non-Gaussian shape must account for the difference. With skewness near 2–3, higher cumulants are also large and nothing separates them. Marked not headline: it is an explanatory remark, and the headline is the measured sign and size.

**Checklist.** P-3.

**Strongest reading.** Non-Gaussian shape is implicated; skewness is not isolated from higher cumulants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B
- **Would settle it:** Decompose the difference by cumulants, or soften to "the change in non-Gaussian shape, including reduced skewness".
- **Summary:** Non-Gaussian shape is implicated; skewness is not isolated from higher cumulants.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
