# Group C: Agreement with the manual analysis and workload

### C-01: Sample reflections recovered

**Claim (verbatim).** "SeriesXRD recovered the sample-associated reflections identified in the original manual analysis" (Abstract, p. 1; Sec. 3.2, p. 6)

**Internal evidence.** The only comparison is Fig. 3 (p. 7): stacked 1D patterns for eight pressures between 1.0 and 9.8 GPa, from a "28-frame subset", manual on the left and "SeriesXRD output" on the right. Neither panel carries peak markers, phase labels, assignments or a peak list, so the figure cannot show which reflections are "sample-associated" or which of them SeriesXRD identified. Measured from the 300 dpi crops (±0.15° in 2θ), the two panels have the same peak positions at all eight pressures (e.g. at 9.8 GPa strong peaks at 2θ ≈ 8.0°, 9.6°, 11.3°) and broadly similar relative heights (not identical at 1.0–3.9 GPa, where the panels are scaled and clipped differently), with different colours, offsets and normalization; this is what the same patterns processed two ways would look like. With λ = 0.3066 Å, 2θ = 8.0° and 11.3° correspond to q ≈ 2.86 and 4.04 Å⁻¹, close to the tungsten (110) and (200) lines in Fig. 4b at those pressures (≈ 2.84 and 4.01 Å⁻¹ by the model in A-01), so the strongest peaks in Fig. 3 are probably not sample reflections; the figure does not say. The left x-axis has no unit. Nothing is shown for 9.8–50.7 GPa, where Fig. 4c shows most of the clusters. The manual analysis is not described (who, which criteria, which reflections).

**Literature.** Not applicable (no cited work).

**Alternatives.** (i) Agreement of two renderings of the same processed pattern shows that processing did not delete strong peaks; it does not test peak identification. (ii) The manual result was known when the automated workflow was developed and run on the same dataset, so agreement may reflect tuning (P-7); no held-out data are shown.

**Standard practice.** An agreement claim needs a peak or frame list from each analysis, counts of agreeing and differing items, and some held-out data (P-6, P-7, P-25).

**Strongest reading.** At eight pressures between 1.0 and 9.8 GPa, patterns processed by SeriesXRD retain the same set of diffraction peaks as the manually inspected patterns, as seen by eye. That the reflections identified in the manual analysis were identified by the software, for the whole series, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3 p. 7 (no markers or lists; panels show the same peaks); Sec. 3.2 p. 6
- **Would settle it:** The list of reflections (q or 2θ, with hkl or phase label) from the manual analysis and from SeriesXRD for every sample-bearing frame, with counts of matches and misses, on frames not used to tune thresholds.
- **Summary:** Fig. 3 shows matching 1D patterns for eight pressures below 10 GPa, not identified reflections or any comparison above 9.8 GPa.

### C-02: Same sample-bearing frames

**Claim (verbatim).** "The automated analysis recovered the same sample-bearing frames as the prior manual inspection." (Sec. 3.2, p. 6; Sec. 5, p. 10)

**Internal evidence.** Asserted. The paper gives no frame list, no number of frames selected by each analysis, and no count of agreements, misses or false positives. The "approximately 48 of 1288" is not attributed to either analysis (B-03). Fig. 3 shows eight patterns of a 28-frame subset, not a frame-selection result. If the dataset were used to tune the thresholds (not stated), frame-level agreement would be expected.

**Literature.** Not applicable.

**Alternatives.** Agreement could be partial (some sample-bearing frames missed, some extra frames flagged) while the sentence still reads as written; "the same" is an all-or-nothing statement that the paper does not test numerically.

**Standard practice.** Frame selection is a detection problem and is normally reported with true and false positives and negatives (P-25).

**Strongest reading.** In the 28-frame low-pressure subset the sample-bearing patterns are present in the automated output as in the manual set (Fig. 3); full-series agreement is stated by the authors but not documented.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2 p. 6 (no frame-level data); Fig. 3 p. 7
- **Would settle it:** A table of frames flagged sample-bearing by each analysis, with the confusion counts over all 1288 frames.
- **Summary:** Frame-level agreement over 1288 frames is asserted; nothing beyond eight patterns is shown.

### C-03: Two months to overnight

**Claim (verbatim).** "reducing the corresponding phase-assignment and residual-analysis workflow from more than two months of researcher time to an overnight automated run." (Abstract, p. 1; Secs. 3.1, 3.5, 5)

**Internal evidence.** No timings, hardware or run log. The manual figure is described differently in different places: "to mask or identify tungsten, ruby/cell contributions and the sample-bearing patterns" (Sec. 3.1), "to identify useful patterns and separate dominant nonsample contributions" (Sec. 3.5). The automated run covers screening, subtraction and residual grouping; the manual work presumably also included the interpretation of the sample reflections, which the automated run does not replace (Secs. 2.5, 4). Time spent writing the software, building the phase library (five entries) and choosing thresholds is not counted on the automated side. Sec. 3.1 says the dataset "was selected because it represents the regime in which manual diffraction screening is most costly", so the figure is a best case; the paper does not claim it as typical.

**Literature.** Not applicable.

**Alternatives.** The speed-up may be due to a much narrower scope (known phases only) than the manual analysis; or the manual figure may include waiting and re-measurement. Neither can be told from the paper.

**Standard practice.** Time comparisons state hardware, what was included, and whether setup was counted (P-26, P-28; the reviewer's judgement of what a timing comparison should state). C-005 supports only the general principle that a paper should give a protocol clear enough to repeat an analysis, not this specific requirement.

**Strongest reading.** The screening and known-phase subtraction run unattended as one automated batch, which replaces frame-by-frame manual masking; the size of the saving is reported as "more than two months" against "overnight" with no documented basis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 3.1, 3.5 (no timing data)
- **Would settle it:** The run log (wall-clock, hardware) and an account of what the manual two months comprised, with the setup time for the automated route.
- **Summary:** The two durations are stated without timing data, hardware or a breakdown of the manual effort.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
