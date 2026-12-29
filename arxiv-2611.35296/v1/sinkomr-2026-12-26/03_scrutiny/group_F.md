# Group F: Scope and significance

### F-01: Mapper built and used at 100 mK

**Check.** Figs. 2-5 show the schematic, layout, board and cryogenic stack; Figs. 7-8 show LED-induced shifts and a position-resolved map of the array. The companion paper reports using the map [C-005].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs. 3-5; C-005
- **Summary:** Schematic, layout, board, stack and mapped array are shown.

### F-02: Announced analysis content

**Claim (verbatim).** "This includes a signal model for the detector response under illumination, a mapping algorithm for associating resonator shifts with LED positions, and a framework for quantifying mapping confidence and identifying failure modes." (Sec. 1, p. 2)

**Internal evidence.** Sec. 4 has two summary statistics (index shift, minimum magnitude) and a threshold. There is no equation for the illuminated response, no confidence score, no uncertainty on assignments. Sec. 1 also announces "measurements of optical uniformity and system-level performance" and "assignment confidence"; none appears.

**Literature.** None.

**Alternatives.** Content cut from a longer draft.

**Standard practice.** Not applicable.

**Strongest reading.** A two-statistic thresholding algorithm with manual review is described. Neither the abstract nor the conclusion claims the missing content, so removing the sentences leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. 1, 4, 5
- **Would settle it:** Add the model, a per-assignment confidence and the uniformity data, or remove the sentences.
- **Summary:** The algorithm is described, but there is no signal model, confidence measure or failure-mode framework, nor the announced uniformity measurements.

### F-03: Announced trimming pipeline

**Claim (verbatim).** "Finally, we integrate the resulting resonator-position map into a corrective trimming pipeline, in which the measured frequency deviations are used to design lithographic modifications to the resonator capacitors." (Sec. 1, p. 2)

**Internal evidence.** The paper ends at Sec. 6 (Conclusion). The outline promises Sec. 6 on trimming, Sec. 7 on performance impact and conclusions in Sec. 9. Sec. 6 calls trimming "subsequent".

**Literature.** The companion paper also describes trimming as still to be done [C-005].

**Alternatives.** Content cut from a longer draft.

**Standard practice.** Not applicable.

**Strongest reading.** The map is intended as input to future trimming, as the abstract and Sec. 6 ("subsequent") say. Neither the abstract nor the conclusion claims the missing content, so removing the sentences leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. 1, 5, 6
- **Would settle it:** Add the trimming design and results, or say it is future work.
- **Summary:** The paper has no trimming section or results; the announced Sections 6, 7 and 9 do not match its six sections.

### F-04: More systematic than earlier work

**Claim (verbatim).** "These elements enable a more systematic evaluation of mapping performance than has been previously reported." (Sec. 1, p. 2)

**Internal evidence.** Depends on F-02.

**Literature.** Middleton et al. report yield and offset spread [C-001]; Martsen et al. report a threshold criterion and design-order comparison [C-002]. This paper reports a similar set on a larger array.

**Alternatives.** Not applicable.

**Standard practice.** Compare explicitly.

**Strongest reading.** This is a mapping of a larger, denser array.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** paper: Sec. 1; C-001; C-002
- **Would settle it:** A comparison of reported metrics with earlier mapping papers.
- **Summary:** The elements it rests on are absent and no comparison with earlier mapping work is made.

### F-05: Previous viability

**Check.** Middleton et al. LED-mapped 3,282 resonators (about 95%) of the 280 GHz TiN array [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Reference 5 reports mapping about 95% of a 280 GHz array.

### F-06: Baseline for eliminating collisions

**Claim (verbatim).** "These high-fidelity spatial-frequency maps provide the critical empirical baseline required for a post-fabrication lithographic capacitor trimming pipeline to eliminate frequency collisions and maximize final detector yield." (Abstract; Sec. 6)

**Internal evidence.** No trimming is performed. The conclusion says "ensuring the mitigation of frequency collisions". Qc and Qi limit the loaded collision rate (Sec. 5.3), which capacitor trimming of frequency does not by itself remove.

**Literature.** Trimming after LED mapping reduced collided resonators by more than 30% on a 280 GHz Al array [C-001]: reduction, not elimination.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate or word as an expectation.

**Strongest reading.** The map provides the position-frequency input needed to design a trim, which can be expected to reduce collisions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Sec. 6; C-001
- **Would settle it:** Trim this array and remeasure the collided fraction.
- **Summary:** A map is a needed input to trimming; map accuracy, elimination of collisions and yield recovery are not shown.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
