# Phase 3: Group B: Information gain and choice of measurement parameters

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### B-01: Which state gives most information

**Claim (verbatim).** "For our flat prior, the largest value of information gain is reached for the edge state |+3⟩, which therefore sets the parameters of the a priori optimized protocol" (Sec. II B 3, p. 8)

**Internal evidence.** In the deposited Fig. 3(a) data the maximum over tau is 0.0875 for |-3> (340 ms) and 0.0812 for |+3> (220 ms), 8 % higher for |-3>; the plotted pink |-3> curve is visibly above the blue |+3> curve [C-008]. The same file has K = 0.008 for |2> at tau = 0, where the text says no information is available.

**Alternatives.** |-3> may have been excluded for an experimental reason (it collects atoms, detection, sensitivity to losses or to an imperfect initial state), or Fig. 3(a) may use an idealised initial state unlike the one used to choose the settings. The paper states neither.

**Standard practice.** Eq. 18 defines the a priori protocol as the argmax over both tau and mF, so the figure and the choice should agree (P-12).

**Strongest reading.** |+3> is near-optimal, about 7 % below the largest computed gain. The sentence needs correcting; the measured speed comparison (Figs. 6, 7) stands, since a slightly sub-optimal state cannot inflate the optimised protocols' advantage.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-008
- **Would settle it:** K(tau, mF) computed with the initial state and atom number used to set the protocols, and any restriction on mF.
- **Summary:** Fig. 3(a) and its data put the largest gain in |-3>, not |+3>.

### B-02: Intersections explain poor settings

**Claim (verbatim).** "identifying intersections of temperature-dependent population trajectories as a source of thermometric ambiguity." (Abstract, p. 1)

**Internal evidence.** The minimum of K for |0> near 200 ms sits close to the peak of the intersection-time histogram (Fig. 3d), and data taken at 200 ms give two posterior peaks at temperatures whose trajectories cross there (Figs. 11, 12).

**Alternatives.** A flat (insensitive) trajectory would also give low information; Fig. 12 shows distinct slopes and a shared value, which excludes that.

**Standard practice.** A dedicated measurement at the predicted bad setting was taken (P-12).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 11; paper: Fig. 12
- **Summary:** The gain minimum, the intersection histogram and the bimodal posterior agree.

### B-03: Bimodal posterior at bad settings

**Claim (verbatim).** "Measurements performed at minimal information gain lead to a bimodal posterior PDF." (Fig. 11 caption, p. 21)

**Internal evidence.** The deposited final posterior peaks at 644 nK and 1149 nK with about one third of the weight below 900 nK. The text gives 670 nK for the lower peak, which does not match the figure; the TOF value is 661(33) nK [C-008].

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11; C-008
- **Summary:** Two separated peaks persist over 550 measurements.

### B-04: Prior choice hardly matters

**Claim (verbatim).** "only changes the estimates by a few percent at the beginning of the measurement sequence and has no effect in the many-measurement regime or on the posterior convergence." (Sec. II B 3, p. 7)

**Internal evidence.** No Jeffreys-prior analysis appears. Two adaptive estimates end at the upper edge of the flat prior [C-008]; that concerns the prior's interval rather than its shape, which is what the sentence is about.

**Standard practice.** Show the final estimates under both priors (P-15).

**Strongest reading.** For posteriors well inside the interval the prior is expected to matter little.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B 3; C-008
- **Would settle it:** Final estimates recomputed with a 1/theta prior and with a wider interval.
- **Summary:** No comparison of the flat prior with another prior shape is shown.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
