# Phase 3: Group A, Motivation and prior work

### A-01: Device current requirement

**Check.** No citation is attached and no source-current budget is given. [1] and [2] appear later in the paper's list for other points and were not read for this figure. Note that no average curve in Fig. 4 reaches 10 µA, so the tested emitters do not meet the stated requirement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Sec. I
- **Would settle it:** A citation or a tube-current budget for s-DT per tip.
- **Summary:** The requirement is asserted with no citation or calculation.

### A-02: State of the prior case

**Check.** A web search in this run found no geometry-matched single-emitter Si versus SiC failure comparison. This is not an exhaustive search. Utsumi's expression uses several parameters, so 'single-parameter' is loose wording.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. I
- **Summary:** Consistent with what was found, but the search was not exhaustive.

### A-03: Material constants

**Check.** 3100/1690 = 1.83 and 3.95/1.5 = 2.63. These are standard handbook values (recalled, not opened). SiC decomposes rather than melting congruently, which does not change the comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** Ratios recompute (1.83 and 2.63) and are textbook-level values.

### A-04: Utsumi ratio

**Claim (verbatim).** "Applied to a set of high-power semiconductors 4H-SiC ranks first, with an expected current ratio of ×2.22 over silicon." (Sec. I, p. 2)

**Internal evidence.** The printed jmax = (√2·Tm·σ·κ)/h gives a ratio of (3100×3.95)/(1690×1.5) = 4.83 at equal σ and h. With the root over the whole product, √(2·Tm·σ·κ)/h, the units give A/m² and the ratio is √4.83 = 2.20. The 'set of high-power semiconductors' is not listed.

**Literature.** [4] was not opened (record only).

**Alternatives.** A transcription slip in the formula is the simplest reading.

**Standard practice.** Print the formula correctly and list the materials compared (P-6).

**Strongest reading.** For the two materials shown, the expression gives about 2.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** The formula as written in [4] and the table of compared materials.
- **Summary:** The ratio follows only with a square root that the printed formula lacks; the set of materials is not shown.

### A-05: Record SiC current

**Claim (verbatim).** "The highest single-emitter current we are aware of for SiC is 1 µA DC (6 µA pulsed) from a single nanowire [7]" (Sec. I, p. 2)

**Internal evidence.** Only asserted by citation.

**Literature.** The abstract of [7] gives no current values [C-005]. A 2019 journal paper from the same group reports a maximum of 1.0 µA in DC and 4.5 µA in pulsed mode [C-006], which may be a different sample set from [7].

**Alternatives.** The 6 µA may come from the conference full text.

**Standard practice.** Quote the value from the accessible source (P-6).

**Strongest reading.** 1 µA DC from one SiC nanowire is documented; the 6 µA figure was not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** The full text of [7].
- **Summary:** [7] could not be read; a later paper by the same first author reports 1.0 µA DC and 4.5 µA pulsed.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
