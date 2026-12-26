# Group F: Context, citations and outlook

### F-01: physics largely unexplored

**Check.** Ref. 14 states that understanding of resistive-domain dynamics in wide strips is incomplete [C-001]. Simulation and experiments on strips up to 3 µm exist [C-003], which 'largely' allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. 14 also says the timing dynamics are not understood.

### F-02: current crowding lowers vortex barrier

**Check.** Gurevich [C-002] and ref. 14 [C-001] treat this directly. Refs. 23 and 25 were checked as records only [C-010] [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Supported by both sources opened.

### F-03: non-uniformity grows with width

**Claim (verbatim).** "as the active width scales, the bias supercurrent distribution across the strip becomes non-uniform [22]." (p. 2)

**Internal evidence.** Background statement.

**Literature.** Renema et al. measure position-dependent local detection efficiency in a nanowire of about 100 nm scale and do not study width scaling [C-006]. The statement itself is supported by refs. 14 and 24 [C-001] [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Cite ref. 24 or 25 here.

**Strongest reading.** Wide strips have non-uniform current (other sources); ref. 22 shows edge effects matter in a nanowire.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Cite a width-scaling source.
- **Summary:** Ref. 22 is about position-dependent efficiency in one narrow nanowire, not width scaling.

### F-04: latency mismatch broadens jitter

**Claim (verbatim).** "This spatial discrepancy generates a latency mismatch between edge and center absorption events, broadening the timing jitter of wide SSPDs [26]." (pp. 2–3)

**Internal evidence.** Stated as fact in the introduction.

**Literature.** Ref. 26's abstract: measured jitter of 190 nm to 3 µm NbN strips is close to the instrumental value; the width dependence is calculated [C-003]. Only the abstract was read.

**Alternatives.** Not applicable.

**Standard practice.** Distinguish prediction from measurement.

**Strongest reading.** Modelling predicts position-dependent latency and more intrinsic jitter in wider strips.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Say that ref. 26 is a model prediction for NbN strips.
- **Summary:** Ref. 26 predicts it by calculation; its measured jitter was instrument limited.

### F-05: single-strip 2D mapping

**Claim (verbatim).** "it enables the potential for single-strip 2D spatial mapping when combined with established longitudinal time-of-flight techniques [27]." (p. 3)

**Internal evidence.** Fig. 1d is symmetric: fast slew at both −10 and +10 µm. Slew alone could give at most the distance from the centre, and the per-position distributions overlap strongly. The rail, which skews the current to reduce crowding, is applied symmetrically.

**Literature.** Ref. 27 [C-012] (by its title, longitudinal delay-line imaging; not read; erratum listed) is not evidence about the transverse coordinate.

**Alternatives.** Not applicable.

**Standard practice.** Quantify single-event position resolution.

**Strongest reading.** Slew carries coarse, sign-ambiguous information about transverse position.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** A demonstration that position can be recovered event by event, including a way to tell the two edges apart.
- **Summary:** Both edges give the same slew, so the transverse coordinate is ambiguous in sign.

### F-06: two-threshold readout

**Check.** The low-threshold part is shown in Fig. 2b. The two-threshold idea is consistent with the narrow corrected histograms of Fig. 1b, though that correction is not described (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low threshold and slew correction both narrow the histograms.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
