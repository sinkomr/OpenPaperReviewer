# Phase 3: Group B, Au port geometry

### B-01: Bridge as bottleneck

**Check.** Fig. 2 shows Au touching W over a small region in the bridge design and over the whole disc in the island design; conductance across an interface scales with contact area. No number is given for either conductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from geometry as drawn in Fig. 2; the conductance is not measured.

### B-02: Earlier island results

**Claim (verbatim).** "Previous studies have shown that the Au island configuration results in a faster pulse decay compared to the Au bridge design, for events occurring both in the absorber and within the Au phonon collector itself [12, 31]." (§4.1, p. 6)

**Internal evidence.** Only the citation.

**Literature.** [12] (publisher returned HTTP 503, repository copy blocked, no arXiv copy found) and [31] (thesis host blocked) were not read.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The present Fig. 3 shows the same direction for one pair of detectors.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §4.1
- **Would settle it:** Reading [12] and [31].
- **Summary:** Neither cited source could be opened.

### B-03: Island decays faster

**Claim (verbatim).** "The Au island design, with the Au port deposited entirely on the W film, yields faster pulse decay than the Au bridge design" (§5, p. 10-11)

**Internal evidence.** Fig. 3 shows a clear difference: at 150 ms the absorber-hit templates are about 0.14 (island) and 0.40 (bridge). §4.1 describes only the island detector (absorber, collector, sources, bonds). Nothing says which absorber, collector, TES chip, run or operating point gave the bridge traces.

**Literature.** Earlier reports [12, 31] could not be opened (B-02).

**Alternatives.** A different bath coupling, transition temperature, bias point (electrothermal feedback changes the effective time constant), collector or wire would each change the decay. None is excluded in the text.

**Standard practice.** A single-variable comparison with both detectors' operating conditions stated (P-5, P-22).

**Strongest reading.** In the two detectors compared, the island-TES traces decay faster for both absorber and collector hits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, §4.1
- **Would settle it:** Describe the bridge detector and its operating point; or measure both TES designs on one absorber, collector and cooldown at matched points.
- **Summary:** Traces decay faster, but the bridge detector is not described, so the difference is not isolated to the port.

### B-04: Conductance dominates heat capacity

**Claim (verbatim).** "Since the Au island design nonetheless shows faster pulse decay overall, we conclude that the increase in thermal conductance dominates over the accompanying increase in heat capacity in determining the overall decay time." (§4.1, p. 7)

**Internal evidence.** The inference is from the sign of the change in decay time only. No thermal model, no heat capacity of the two W films, no conductance estimate. The decay time of a TES also depends on electrothermal feedback and on the weak link to the bath.

**Literature.** No source.

**Alternatives.** Changed bath conductance, bias point or transition steepness; different collector or wire in the bridge run (B-03).

**Standard practice.** Fit a thermal model to both, or estimate C and G with units (P-7).

**Strongest reading.** The result is compatible with a larger port-to-film conductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4.1
- **Would settle it:** A fit of a lumped thermal model to both templates with independently estimated heat capacities, at matched operating points.
- **Summary:** Neither conductance nor heat capacity is measured or estimated, and other causes are not excluded.

### B-05: Effect of port geometry and collector on resolution

**Claim (verbatim).** "This work investigated two design parameters, the Au port geometry and the phonon collector material, and their effect on signal transmission and consequently on the baseline resolution in Si-based remoTES detectors." (§5, p. 10)

**Internal evidence.** Table 1 and §4.2 give resolutions for three collectors, all with the island TES. §4.1 reports only pulse shapes; no resolution for either bridge or island there.

**Literature.** None needed.

**Alternatives.** Faster decay does not by itself imply better resolution: under optimal filtering a shorter pulse of equal height in the same noise integrates less signal at low frequency.

**Standard practice.** Report resolution for both TES designs (P-11).

**Strongest reading.** Port geometry was studied for its effect on pulse shape; collector design for pulse shape and resolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4.1, Table 1, §5
- **Would settle it:** Baseline resolution of the bridge and island detectors under the same conditions.
- **Summary:** No baseline resolution is reported for the bridge design; only the collector study gives resolutions.

### B-06: Island adopted

**Check.** This records a choice; it makes no testable performance statement beyond B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A statement of a design decision.

### B-07: Ball versus wedge bonding

**Claim (verbatim).** "No significant improvement in detector performance was observed. However, ball bonding was established as the standard method because it is less destructive" (Footnote 1, p. 5)

**Internal evidence.** Only the citations.

**Literature.** [12] and [31] not opened. [14] (C-007) states that ball bonding is preferred because it is less destructive, but does not report the comparison.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Ball bonding is the collaboration's standard.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: footnote 1
- **Would settle it:** Reading [31].
- **Summary:** Cited sources were not reached.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
