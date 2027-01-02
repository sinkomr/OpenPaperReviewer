# Phase 3: Group A: Theory and bounds

### A-01: Jarzynski requires free lunches

**Check.** The inequality argument after Eq. (4) is correct: if w ≥ ΔF always, the average of exp(−βw) can equal exp(−βΔF) only if w = ΔF almost surely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, Eq. (4)
- **Summary:** Follows from Jensen-type argument.

### A-02: Quench-limit formulas

**Check.** Re-derived: w = (r−1)λi x0²/2 in compression gives erf sqrt(ln r/(2(r−1))); expansion gives erfc sqrt(r ln r/(2(r−1))). r=2 gives 0.595 and 0.239; erf reaches 0.5 near r=4.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (6)-(7)
- **Summary:** Re-derived and recomputed.

### A-03: Gaussian quasi-static limit

**Check.** Speck (read as arXiv:1105.1053) shows the Gaussian limit for this system. With this variance, P = erfc(sqrt(β(W−ΔF))/2)/2, which is the printed form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** Matches Speck; printed erfc form is consistent with this variance.

### A-04: Crooks bound

**Claim (verbatim).** "Free lunches cannot be the majority in both directions: whenever PF > 1/2, the expansion must give PR < 1/2." (Sec. II A, Eq. (8))

**Analysis.** Integrating the Crooks ratio gives P_R(w<−ΔF) < 1 − P_F(w<ΔF). It needs equilibrium start states and a time-reversed reverse protocol, both of which the experiment uses.

**Strongest reading.** One-line consequence of Crooks, valid for the time-reversed reverse protocol used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (8)
- **Summary:** One-line consequence of Crooks, valid for the time-reversed reverse protocol used.

### A-05: Signs of the work weights

**Check.** Chvosta et al. (arXiv:2003.07875) associate each positive step with a negative root of their generating polynomial, which corresponds to positive work; negative steps the reverse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** Consistent with Chvosta et al. root signs.

### A-06: Median below mean

**Check.** Own simulation at r = 1.97, 3.89, 11.96 and τP = 0.1, 2, 20 τR, both protocols: median below mean in all 18 cases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II A
- **Summary:** Reproduced by independent simulation.

### A-07: Optimal protocol formula

**Check.** The expression for c2* matches the Schmiedl–Seifert solution (read as arXiv:cond-mat/0701554); in own simulations it gives a smaller mean work than the linear ramp at every point tried.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Matches Schmiedl and Seifert; optimal beats linear in simulated mean work.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-07
- Registry changes made in this phase: none
