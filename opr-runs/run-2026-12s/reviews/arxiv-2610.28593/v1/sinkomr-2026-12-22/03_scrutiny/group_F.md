# Phase 3: Group F, Framing, citations, availability and guidance

### F-01: Stack-position-dependent rates

**Claim (verbatim).** "Sputter rates of the same material can also differ with its position in a stack" (II, p.5)

**Internal evidence.** The paper's own data show regional rate differences (SiO2 0.8 vs 1.2 nm per cycle), which it does not attribute to stack position.

**Literature.** Ref. 27 [C-002], read in full, assigns rates per material and blend composition. It notes enhanced sputtering of one component in the presence of another, which is not a dependence on position in a stack.

**Alternatives.** Not applicable.

**Standard practice.** A citation should contain the statement.

**Strongest reading.** The statement may well be true; the cited work does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: II
- **Would settle it:** Cite a source that measures the same material at two stack positions.
- **Summary:** The cited paper does not say this.

### F-02: Steepest-rise criterion accurate with counts

**Claim (verbatim).** "a criterion that locates interfaces accurately when counts are adequate" (VI-A, p.19)

**Internal evidence.** The paper's own profiles (VI-A) support a weaker form: the two criteria agree where the rise is sharp.

**Literature.** Ref. 26 [C-001], read in full, builds morphology from total-ion-count images with a substrate mask threshold; it contains no derivative or steepest-rise interface criterion and no count requirement. Ref. 27 [C-002] does use the maximum of the first derivative, but does not test count requirements.

**Alternatives.** Not applicable.

**Standard practice.** A citation should contain the statement.

**Strongest reading.** Maximum derivative is a common criterion; ref. 26 does not support it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Replace ref. 26 here with a source that uses and tests the criterion.
- **Summary:** The cited paper has no such criterion.

### F-03: Per-layer calibration precedent

**Claim (verbatim).** "Laterally uniform layers; constant rate within a layer" (Table 1, Tier 1a+ (refs "This work, 27, 29"))

**Internal evidence.** The method is demonstrated in this work (Eqs. 4-5).

**Literature.** Ref. 27 [C-002] applies per-material rates from measured reference-film thicknesses, close to the tier. Ref. 29 [C-003] corrects z from total-count images and reports no appreciable rate variation in one cell type; it does not use known layer thicknesses.

**Alternatives.** Not applicable.

**Standard practice.** A citation should match the tier it is listed under.

**Strongest reading.** Ref. 27 is a fair precedent; ref. 29 belongs with data-only z-correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Move ref. 29 to a data-only z-correction row.
- **Summary:** One of two references does not match the row.

### F-04: Data-only approaches listed

**Claim (verbatim).** "Data-only approaches use a buried reference interface, secondary electron (SE) images,24, 25 total ion count (TIC) images,26 or measured sputter rates.27-30" (I, p.4)

**Internal evidence.** Table 1 and III-B repeat the list.

**Literature.** [C-007, C-008, C-001, C-002, C-003] support the listed classes. A further data-only route, surface morphology from time-of-flight shifts [C-009], is not mentioned.

**Alternatives.** Unbunched 100 ns pulses, as used here, would likely limit the time-of-flight route on this dataset (speculation).

**Standard practice.** A tutorial classification should name the other route even if it is not demonstrated.

**Strongest reading.** The listed classes are data-only approaches; the list is not complete.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: I
- **Would settle it:** Add time-of-flight-shift topography to Tier 1b.
- **Summary:** A published data-only route is omitted.

### F-05: Reproducible data and code

**Check.** The DOI is registered and resolves to Zenodo [C-012], but the record could not be opened from this run, so neither contents nor reproducibility were checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Data availability
- **Would settle it:** Open the archive and run the code; compare Table 2 and the 136 nm value.
- **Summary:** The archive could not be opened in this run.

### F-06: All methods evaluated and compared

**Check.** Table 2 reports both tests for uncorrected, 1a, 1a+, 2 and 3, and marks the substrate test as not informative for Tier 1. The evaluation rests on one device and one profile, which the text states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; IV-A
- **Summary:** Both evaluations are reported for every method.

### F-07: Flowchart: similar rates need only single-stage

**Claim (verbatim).** "For similar rates a single-stage correlative correction suffices, and Tier 1a is also adequate if a flat reference interface exists." (III, p.9)

**Internal evidence.** Follows from Eq. 7 if rates are uniform in space and constant in depth, which Fig. 2 defines as "uniform". No sample with similar rates is measured.

**Literature.** None needed.

**Alternatives.** Geometry-driven erosion (the trench, Fig. S2) and unexplained time variation (cycles 110–135) occur here independently of material contrast and would break linearity even for similar materials.

**Standard practice.** The recommendation should carry the condition that no geometric or temporal rate variation is present.

**Strongest reading.** Single-stage suffices when the local rate is constant in depth; material similarity alone does not guarantee that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; VIII-B
- **Would settle it:** A profile with intermediate AFM on a patterned sample of one material.
- **Summary:** Geometric and temporal rate changes are ignored in this branch.

### F-08: Isobaric overlaps can change layer sequence

**Check.** Follows from A-03 and A-04: Pt-mass counts in the oxide place false Pt there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: V-B
- **Summary:** Shown by the isotope ratios and unmixing checks.

### F-09: Electrode-line structure of Tier 2 result

**Check.** Consistent with C-02 and Table 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e
- **Summary:** Consistent with Fig. 6e.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
