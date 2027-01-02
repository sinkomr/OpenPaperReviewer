# Phase 3: Group B, Screening

### B-01: Counts and filters are tabulated and consistent

**Check.** Table S1 gives 32,006, 5,023, 3,836, 1,211 and 249; S1-S2 counts are consistent with each other (65,838 + 62,558 = 128,396). Classifier test ROC-AUC 0.9877; on the 306 labelled candidate-pool cases 277 are correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Summary:** Counts and filters are tabulated and consistent.

### B-02: No screening step computes a Nernst sign or its temperature dependence, and the 249 are not listed

**Claim (verbatim).** "we identified 249 BANE materials, exhibiting near-room-temperature polarity switching" (Abstract; Results p. 5)

**Internal evidence.** The filters are flat-band flags, topology flags, is_metal, magnetic versus non-magnetic (which includes antiferromagnets and ferrimagnets), DOS-peak limits and manual curation. None computes αxy, a polarity, or a temperature. The list of 249 is absent.

**Alternatives.** The 249 may be flat-band magnetic metals; that does not make them bipolar near room temperature.

**Standard practice.** A screening claim about a property should compute or measure it (P-19).

**Strongest reading.** Filtering left 249 flat-band, topological, metallic candidates predicted or labelled magnetic, which the paper itself calls candidates (p. 3; p. 5; p. 10). The narrower statement established is that 249 materials were shortlisted by these filters; polarity switching is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1; Table S3; S1-S3
- **Would settle it:** The list of 249 with computed αxy(T) and the sign-change temperature of each.
- **Summary:** A shortlist of 249 stands, but no screening step computes a Nernst sign or its temperature dependence, and the 249 are not listed.

### B-03: The ranking rests on partly subjective scores for ten hand-picked materials

**Claim (verbatim).** "Among the identified candidates, the full-Heusler ferromagnet Co2TiGe stands out as a quintessential platform to experimentally demonstrate this flat-band BANE mechanism" (Results, p. 5)

**Internal evidence.** S6 assigns synthesis feasibility from experience and gives every material 100 for topology. No total score or weighting is given, and how ten of 249 were chosen is not stated.

**Strongest reading.** Co2TiGe passes the filters and is a reasonable test material.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 1; S6
- **Would settle it:** A stated combined score over all candidates.
- **Summary:** The ranking rests on partly subjective scores for ten hand-picked materials.

### B-04: No Fe3Ga measurement is in the paper, and the published Curie temperature is about 720 K

**Claim (verbatim).** "The value of 1000 K for Fe₃Ga was determined experimentally in this work" (Supplement S6, p. 36)

**Internal evidence.** No Fe3Ga sample, method or data appear anywhere. The value feeds the radar scores.

**Literature.** Sakai et al. give TC of about 720 K for Fe3Ga [C-006, submitted version].

**Strongest reading.** Fe3Ga is a ferromagnet with a high Curie temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: whole text
- **Would settle it:** The measurement, or a corrected value and radar plot.
- **Summary:** No Fe3Ga measurement is in the paper, and the published Curie temperature is about 720 K.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
