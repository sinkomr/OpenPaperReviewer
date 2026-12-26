# Group C: Rail tuning

### C-01: rail suppresses bimodality

**Claim (verbatim).** "the bimodal edge and center peak structure is suppressed, leaving a primarily Gaussian distribution with a reduced full-width at half-maximum (FWHM)" (p. 7, Fig. 3b)

**Internal evidence.** Read widths: 49–52 ps at 0 mA and 26–30 ps at 14.4 mA across Center, Off Center and Edge, against the stated 48.8 to 28.4 ps. A faint early shoulder remains. The data are at one threshold (−100 mV) and one non-zero rail current.

**Literature.** Ref. 14 already reported that rail current narrows latency histograms of 20 µm WSi wires under flood illumination [C-001].

**Alternatives.** A rail-induced change in switching current or operating point at fixed 645 µA could contribute; the paper's explanation through relative latency is examined in C-02.

**Standard practice.** A rail-current scan would show whether 14.4 mA is near an optimum (P-11); not needed for the observation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** The 14.4 mA histograms are single-peaked and narrower at all three positions.

### C-02: latency mismatch minimized

**Claim (verbatim).** "This in-situ tuning minimizes the latency mismatch" (abstract; p. 8 "converges", Fig. 3d)

**Internal evidence.** Measured from Fig. 3c,d (colour-weighted mean delay in each slew band, uncertainty about ±2 to 3 ps). At 0 mA the fast band (905–965 mV/ns) sits at −10 ps and the slow band (690–745 mV/ns) at +5 ps: fast minus slow is −15 ps. At 14.4 mA the fast band is at +8 ps and the slow band at −7 ps: fast minus slow is +16 ps. The order is reversed; the size is similar (a second reading gave +12 ps for the densest core and +17 ps with the long-delay tail). The text's own remark that edge events move to longer delays is seen, but they move past the centre events. Only two rail currents are shown, so no minimum is located. Separately, peaks in Fig. 3a are about 24 ps apart, more than the 15 ps in Fig. 3c, and offsets of similar size and opposite sign in 3c,d do not by themselves explain the narrowing from 49 to 28 ps in 3a,b; the two analyses may not be at matching conditions.

**Literature.** Ref. 14 finds jitter has an optimum in rail current and rises beyond it [C-001]; an intermediate current with smaller mismatch is therefore plausible but not shown here.

**Authors' best reply.** The double peak vanishes (Fig. 3b) and p. 10 says the slew-induced delay difference is 'partially mitigated'. The abstract says 'minimizes', without that qualification.

**Alternatives.** The reversal points to over-compensation at 14.4 mA. A different delay reference between the two runs would shift both clusters together and cannot change their difference.

**Standard practice.** Minimization needs a scan (P-11).

**Strongest reading.** At 14.4 mA the double peak in the -100 mV histogram (Fig. 3a,b) is no longer resolved, and edge (fast-slew) events shift later relative to centre (slow-slew) events. No minimum is shown, and in Fig. 3c,d the mismatch between the two slew clusters changes sign and at most shrinks modestly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Cluster-resolved mean delays against rail current, from zero through 14.4 mA, under the same conditions as Fig. 3a,b.
- **Summary:** Histograms merge, but the slew clusters show the delay reversed at similar size.

### C-03: FWHM 48.8 to 28.4 ps

**Check.** Read widths (49–52 and 26–30 ps) agree. The paper does not say which spot position the two numbers belong to and gives no uncertainty (P-2). The caption's 'location-dependent jitter' wording is judged under C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read widths agree within reading error.

### C-04: slew rate counteracted

**Claim (verbatim).** "the rail can be utilized to actively tune the timing dynamics of the SSPD, effectively counteracting the location-dependent slew rate" (p. 7)

**Internal evidence.** In Fig. 3c,d the two slew clusters stay near 715 and 930 mV/ns at both rail currents. What changes is the delay of the fast cluster relative to the slow one.

**Literature.** None needed.

**Authors' best reply.** 'Counteracting' means offsetting the delay effect of the slew difference; p. 10 says exactly that. Only the wording on p. 7 needs correcting.

**Alternatives.** Not applicable.

**Standard practice.** Plot slew histograms with and without rail.

**Strongest reading.** The rail tunes relative latency, offsetting at threshold the time walk caused by the slew difference, without removing that difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Slew distributions against rail current at fixed spot position.
- **Summary:** The rail changes delays; the two slew values do not move.

### C-05: delays correlate with lower edge current

**Claim (verbatim).** "This shift correlates with a reduction in the local bias current at the edges, a direct consequence of the field induced by the rail." (p. 8)

**Internal evidence.** Fig. 3d shows edge events delayed. Local current is not measured or computed for this device.

**Literature.** Gurevich's calculations support lower edge current under a rail [C-002]. Korzh et al. show latency rising as total bias falls [C-004], which is a global-bias result applied here to a local one. The preprint of ref. 36 studies jitter in meanders and sets each delay histogram's maximum to zero because the absolute delay is unknown, so it does not show the delay dependence there [C-005].

**Alternatives.** Rail-induced heating or a change in the hotspot-to-vortex process could also shift delays.

**Standard practice.** A computed current profile would make this quantitative.

**Strongest reading.** Later edge events are consistent with the reduced edge current that theory predicts for this rail direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-002; C-004
- **Would settle it:** A London-model current profile for this device at 14.4 mA with the predicted delay change.
- **Summary:** The delay shift is seen; the local current is inferred from theory, not measured.

### C-06: reversed rail amplifies separation

**Claim (verbatim).** "when current is supplied to the rail in the opposite direction, the location-dependent slew rate amplifies, and we observe an increased temporal separation in the edge jitter." (pp. 8–9)

**Internal evidence.** No figure or number. This would be the most useful control for the rail mechanism.

**Literature.** Ref. 14 reports that reversing rail polarity lowers the dark-count curve's current, not timing [C-001].

**Alternatives.** Not testable without data.

**Standard practice.** Show the data (P-3).

**Strongest reading.** None for timing from the material shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 8–9
- **Would settle it:** The reversed-polarity histograms and slew–delay plot.
- **Summary:** No reversed-current data are shown.

### C-07: rail tunes timing: the new capability

**Claim (verbatim).** "Beyond improving the switching current, we demonstrate that the rail can be utilized to actively tune the timing dynamics of the SSPD" (p. 7)

**Internal evidence.** Fig. 3 shows tuning.

**Literature.** Ref. 14 (arXiv v4 read) reports jitter against rail current for 5, 10 and 20 µm WSi wires, about 30% lower at the optimum [C-001]. The present paper cites ref. 14 for the rail and switching current but not for this.

**Alternatives.** Not applicable.

**Standard practice.** Credit the earlier jitter result.

**Strongest reading.** This work adds spot-position- and slew-resolved measurements of the rail's effect on timing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A sentence stating what ref. 14 had already shown about jitter.
- **Summary:** Rail jitter reduction on 20 µm WSi was already in ref. 14; the position-resolved view is the addition.

### C-08: rail produces a more uniform profile

**Check.** Gurevich derives the current profiles under control wires [C-002] and ref. 14 computes them for WSi strips with Nb rails [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both cited works support it by calculation.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
