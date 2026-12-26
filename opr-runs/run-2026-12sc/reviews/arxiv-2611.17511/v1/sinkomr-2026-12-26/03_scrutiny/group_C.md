# Scrutiny: group C, Abstract-level transport conclusions

### C-01: Few hundred effective channels

**Claim (verbatim).** "this current is dominated by ≲ 300 effective channels" (Abstract)

**Internal evidence.** Ne is about 47 (Square A), 90 (HAR C), 274 +/- 5 (HAR A/B), but 349 +/- 27 for Square B (Fig. S2b inset) and up to 800 for HAR A/B at 0.6 um2. Ne inherits the unstated factor of about two of A-05. It is a participation ratio of <tau>, <tau2>, not a count of the channels carrying I2: in the paper's own model the top channel carries 55 to 60 % of I2 and (sum tau^2)^2/(sum tau^4) is about 3 (my recomputation). The paper defines 'effective channels' as Ne (Eq. 3), so this is a point to clarify, not a fault.

**Literature.** Not needed.

**Alternatives.** Part of I2 may not be junction MAR (A-03). Any such part raises the true Ne above the value computed from I2, so the upper bound depends on that identification.

**Standard practice.** A range with uncertainty per batch.

**Strongest reading.** The paper ties the number to qubit-sized junctions (Gn below 100 uS, p7), where Ne is 47 and 274; the values up to 800 are for larger junctions and do not count against it. For the smallest junctions Ne is of order 50 to 350, to a factor of about two, if I2 is MAR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 3c,f, Fig. S2b
- **Would settle it:** State the area range and the uncertainty including the read-off window.
- **Summary:** The upper bound holds only if all of I2 is Andreev current, and only to about a factor of two.

### C-02: Transparencies far above ideal

**Claim (verbatim).** "transparencies exceed the ideal tunneling limit (≲ 10−6 ) by orders of magnitude" (Abstract)

**Internal evidence.** tau_e is 1e-3 to 3e-2 in Fig. 3, three or more orders above 1e-6, robust to the factor of two in A-05. With n_ch = 1e6/um2 the mean channel transparency of these junctions is 4e-6 to 2e-5, so the comparison holds.

**Literature.** Willsch et al. [C-003] infer high-transparency channels from transmon spectra; Aref et al. [C-005] and Zeng et al. [C-006] find thickness variation that concentrates conduction. Greibe et al. [C-002] show that an apparent subgap ratio of this size in Al/AlOx/Al SIS junctions need not reflect barrier transparency.

**Alternatives.** Non-MAR subgap current (A-03) is not excluded.

**Standard practice.** A control (P-4, P-12).

**Strongest reading.** The SIS subgap ratio is as large as if channels of tau 1e-3 to 1e-2 dominated <tau2>; that they exist is plausible from other work but not isolated here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 3; C-002; C-003
- **Would settle it:** A control separating junction MAR from environmental or other subgap current.
- **Summary:** The inference rests on reading all subgap current as MAR.

### C-03: Added area adds more transparent channels

**Claim (verbatim).** "instead adds additional channels of even greater transparency" (Abstract)

**Internal evidence.** For small squares I2 grows faster than area (Fig. S4b, up to 9 times in I2/A), which for parallel channels means the added area is more transparent on average than the old. Sampling of rare extremes is one explanation; it predicts large junction-to-junction scatter that is not seen (D-06).

**Literature.** None cited for this.

**Alternatives.** A systematic change of the barrier or its roughness with electrode width; a non-MAR contribution that grows faster than area (A-03). Neither is excluded.

**Standard practice.** An independent handle, such as microscopy against electrode width (P-7).

**Strongest reading.** The second-order current per unit area grows with size in these small and HAR junctions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4, S5.1
- **Would settle it:** Scatter statistics over many identical junctions.
- **Summary:** The faster-than-area I2 is seen; its reading as newly sampled channels is not established.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
