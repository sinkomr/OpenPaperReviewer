# Group B

### B-01: Fermi-surface pockets

**Check.** Fig. 1(d) shows hole and electron sheets and Fig. 1(g) shows bands crossing E_F at L and Y and near Z. Standard DFT result; pocket volumes, and so the carrier balance, are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the calculation.

### B-02: type-II nodal-line semimetal from calculations

**Claim (verbatim).** "Band calculations reveal that VP2 is a type-II nodal-line semimetal" (Abstract; Conclusions)

**Internal evidence.** Fig. 1(e) shows nodal lines without SOC. The text on p. 2 then states that SOC gaps them and yields a topological crystalline insulator with semimetallic pockets. No panel shows the dispersion around a crossing, so the tilt that defines 'type-II' cannot be checked; the bands in Fig. 1(g),(k) are too compressed to read gaps or tilt. No Z2 or symmetry-indicator values are given for VP2.

**Literature.** Wang et al. [C-002] treat TaAs2-family compounds with Nb or Ta, find nodal lines without SOC that SOC gaps, and use 'type-II' for tilted Dirac cones on the (010) surface, not for the bulk nodal lines. The catalogue [C-004] lists VP2 as a high-symmetry-line semimetal.

**Alternatives.** With SOC (vanadium, small but finite) the material is a gapped-line system with pockets; PBE band overlap could also differ with another functional. Neither is tested.

**Standard practice.** P-5, P-6: a topological label normally comes with a band-resolved view of the crossing, its tilt, the SOC gap size and invariants.

**Strongest reading.** PBE calculations without SOC find nodal lines in VP2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e), p. 2; C-002; C-004
- **Would settle it:** Plot the dispersion perpendicular to the line at several points, with and without SOC, with the gap sizes.
- **Summary:** Nodal lines exist only without SOC, and type-II tilt is not shown.

### B-03: nodal-line geometry without SOC

**Check.** Fig. 1(e) shows four open lines near Z. The VAs2 paper reports two types of nodal line [C-003], consistent with the contrast drawn. Based on one calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by Fig. 1(e).

### B-04: SOC gaps the lines and gives a TCI

**Check.** The gaps and inversion cannot be read from Fig. 1(k), and no invariant is computed for VP2. Wang et al. [C-002] establish the TCI state for Nb and Ta compounds, not V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 1(k)
- **Would settle it:** Compute the Z2 and rotation invariants for VP2.
- **Summary:** TCI character of VP2 is carried over by analogy.

### B-05: semimetal with electron and hole pockets

**Check.** Fig. 1(d) and (k) show both kinds of pocket with SOC; positive, nonlinear Hall data are compatible with more than one carrier.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the calculation.

### B-06: initial prediction cited to [27]

**Check.** The catalogue lists VP2 in its table of high-symmetry-line semimetals [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source says what it is cited for.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
