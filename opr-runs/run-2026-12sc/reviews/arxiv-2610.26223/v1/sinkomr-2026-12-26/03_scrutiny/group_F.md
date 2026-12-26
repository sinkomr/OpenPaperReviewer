# Group F: conclusions

### F-01: applied to device components

**Check.** Figs. 3-5 apply the descriptors to junctions, capacitor pads, coupling structures and readout resonators; Table I summarizes the procedure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The measurements and protocol summary are shown.

### F-02: cross-laboratory foundation

**Claim (verbatim).** "This provides a foundation for quantitative comparisons of fabrication processes across laboratories, enabling future investigations of correlations between sidewall geometry and qubit performance." (Abstract)

**Internal evidence.** One instrument, one laboratory's operators as described, no interlaboratory comparison. Probe-to-probe differences near 20% (E-02), a projection formula that is wrong as written (B-03), an unestablished probe radius (B-04) and contradictory cutoffs (B-11) mean another laboratory could not reproduce the numbers from the text. Data and code only on request or not mentioned.

**Literature.** Not needed.

**Alternatives.** The authors can reply that 'foundation' claims no tested comparability and that Sec. V leaves a full uncertainty analysis to future work. The parameters are named, but the errors above must be fixed before others can build on them.

**Standard practice.** Cross-lab comparability is shown by a round robin or at least an independent implementation (P-1, P-7, P-15).

**Strongest reading.** It is a first draft of a protocol that names the parameters a comparison would need to fix.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, App. B, E, G, Fig. 3h
- **Would settle it:** A round robin on shared samples with released code.
- **Summary:** A draft protocol; cross-laboratory comparability is not demonstrated.

### F-03: consistent and meaningful measures

**Claim (verbatim).** "shown to provide consistent and physically meaningful measures of sidewall geometry" (Sec. V)

**Internal evidence.** Rq distinguishes rough from smooth walls (device 6, type-2 resonators). No known-geometry reference validates Rq or Rρ; no correlation with any loss or electrostatic quantity is shown; several text values disagree with the figures.

**Literature.** None.

**Alternatives.** Differences could partly reflect probe state and filtering.

**Standard practice.** Validation on a reference structure (P-4).

**Strongest reading.** Rq gives a repeatable ranking with one probe for large differences. Physical relevance of Rρ is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III-V, Fig. 3h, App. E
- **Would settle it:** Reference-structure validation and comparison with TEM/FIB cross sections.
- **Summary:** Large roughness contrasts are resolved; accuracy and physical meaning are not validated.

### F-04: position and average angle

**Claim (verbatim).** "methods for defining the sidewall position and extracting the average sidewall angle have been established" (Sec. V)

**Internal evidence.** Fig. 2 gives three position methods on two profiles; Fig. 5 reports medians (written ᾱ) and IQRs for two profiles; these are the only average angles, and Sec. III.C argues that a single angle is inadequate. No repeatability for any of these.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** An established method has repeatability and validation figures (P-6).

**Strongest reading.** Procedures for locating the sidewall and histogramming local angles are proposed and illustrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5, Sec. III.C
- **Would settle it:** Repeatability of width and angle over lines, scans and probes.
- **Summary:** Methods are proposed and illustrated, not established or validated.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
