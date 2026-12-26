# Group D: Rigidity counting and pebble game

### D-01: Rolling arch is floppy

**Check.** Recomputed: 3n degrees of freedom, n+1 contacts with 2 constraints each, f = 0 with pinned walls, so N0 = n - 2 + Ns, positive for n > 2. "Floppy" here is the bar-joint sense; load-bearing funicular arches can stand with floppy modes, which the word "mechanically unstable" covers as marginal to perturbation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Constraint count is correct under the stated assumptions.

### D-02: Blocked arch is rigid

**Check.** Recomputed: 3(n+1) constraints, a single loop through ground gives Ns = 3, so N0 = 0. This treats contacts as two-sided and below both thresholds, which the text states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Constraint count gives N0 = 0 with three redundant constraints.

### D-03: n-squared argument

**Claim (verbatim).** "the total number of particles involved in clog stability is expected to scale as n2 ." (Theory, p. 4)

**Internal evidence.** The argument needs O(n) wall contacts and takes that to mean n layers above the arch, with the bulk at or below generalised isostaticity. The assumption is stated, not measured for the simulations. A region of height and width proportional to n also follows from geometric self-similarity, without rigidity.

**Literature.** [26] proposes a region of size (width)^dimension and independent grain microstates and calls its model highly oversimplified [C-001]; [42] establishes generalised isostaticity for slowly prepared static packings, not flowing ones [C-003].

**Alternatives.** Self-similarity of the near-outlet region gives the same exponent.

**Standard practice.** P-21: mobilisation during flow is not reported.

**Strongest reading.** A plausible scaling estimate consistent with the measured cluster sizes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001; C-003
- **Would settle it:** Measured contact number and mobilised fraction in the flowing region.
- **Summary:** A heuristic scaling argument resting on stated assumptions, not a derivation.

### D-04: Linear cluster size when blocked

**Claim (verbatim).** "the minimal cluster size simply equals n when both sliding and rolling are blocked, as no additional constraints are needed for rigidity." (Results, p. 5; Fig. 4b)

**Internal evidence.** All mu_r = 1 points lie on ncluster = n in Figs. 4b, S4b and S5.

**Literature.** Not needed.

**Alternatives.** This is close to an identity once every contact is assigned three constraints: it checks the implementation more than it tests clogging. Contacts at mu = 1, mu_r = 1 are assumed below threshold.

**Standard practice.** P-21.

**Strongest reading.** With all contacts treated as fully constrained, the spanning arch is the minimal rigid cluster.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. S4b, Fig. S5
- **Summary:** Follows from the constraint count and is what the algorithm returns.

### D-05: Quadratic cluster size when rolling is free

**Claim (verbatim).** "allowing particles to roll freely leads to the predicted quadratic relationship, ncluster ∝ n2 , both on clogs and during flow." (Results, p. 5; Fig. 4b; Supplement S4)

**Internal evidence.** Fig. 4b keeps clogs for n <= 8 and flow for n >= 7. Refits of read values: clogs n = 3 to 8 give a log-log slope of 1.75 and n = 4 to 8 give 1.57; the clog averages plotted in Fig. S4b but left out (n = 9 to 13: 31, 37, 44, 47) give about 1.1 from n of 7 to 13; flow n = 7 to 16 gives 1.9 with large scatter, and flow from n = 6 to 17, all the flow averages plotted, gives about 1.6. Clog averages over their full plotted range (n = 3 to 13) give about 1.45. At n = 7 and 8 flow averages exceed clog averages by a factor of about 1.9, which the text calls slight; joining the two series across that step steepens the combined trend.

**Literature.** No outside source is needed.

**Alternatives.** Supplement S4 argues that clogs under-estimate and flow over-estimates at intermediate n. That is a plausible selection effect, but the cut at n = 7 to 8 is not tested against other cuts, and the flow average at n = 6 (about 55) is also left out. The alternative reading, that clog clusters grow roughly linearly at large n, is not excluded.

The authors' best reply is that each set bends exactly at the end where Supplement S4 expects bias, that the retained windows give 1.6 to 1.9, and that Fig. S5 shows similar trends at three other angles. This makes faster-than-linear growth solid and a square law plausible, not measured.

**Standard practice.** P-8, P-16: exponents for each data set, with all points, and sensitivity to the cut.

**Strongest reading.** With rolling free, minimal clusters grow faster than n: roughly n^1.5 to n^2 over less than a decade, depending on which configurations are used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b; Supplement S4; Fig. 4b
- **Would settle it:** Fitted exponents for clog-only and flow-only data over their full ranges, or an unbiased sampling scheme (for example conditioning flow configurations at matched contact number).
- **Summary:** Clog data alone give a lower exponent; the quadratic is strongest after switching data sets.

### D-06: Independence of hopper angle

**Claim (verbatim).** "the different systems yield the same two scalings, following ncluster ∝ n2 for µ = 1 and µr = 0, and ncluster = n for µ = 1 and µr = 1, which suggests the universality of our findings." (Supplement S5; Fig. S5)

**Internal evidence.** At 30, 60 and 75 degrees mu_r = 0 points scatter about 0.5 n^2, with factors of several at large n (75 degrees: about 65 at n = 14 and 320 at n = 15). No exponents are fitted; the same clog/flow split is used.

**Literature.** Not applicable.

**Alternatives.** As for D-05.

**Standard practice.** P-3.

**Strongest reading.** Angle does not visibly change the trends.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Fitted exponents per angle.
- **Summary:** Hopper angles give similar trends, with scatter and the same data split.

### D-07: Robustness to removal order

**Check.** Fig. S4a shows mostly zero spread, with two points near 0.05 to 0.056; the text of S4 says around 5 percent. The test measures reproducibility of minimal (irreducible) clusters, not that they are the smallest possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Removal order changes cluster size by only about 5 percent at most.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
