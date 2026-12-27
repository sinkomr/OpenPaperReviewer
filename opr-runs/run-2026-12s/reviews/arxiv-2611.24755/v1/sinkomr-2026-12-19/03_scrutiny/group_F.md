# Group F: Significance and practical value

### F-01: Usefulness for high-throughput work: minimal preparation and short exposures

**Claim (verbatim).** "This method of grain-size distribution determination is expected to be particularly useful in the context of high-throughput experimentation, where the minimal sample preparation requirements and short exposure times of single-shot x-ray diffraction are substantial advantages relative to microscopy techniques." (Abstract)

**Internal evidence.** What the paper shows that bears on this: (1) no surface preparation was applied to the XRD specimens (p. 8); (2) synthetic recovery uses a 150 s simulated exposure at the instrument's flux (Sec. 6.2), not a short exposure; (3) the exposure for the experimental patterns in Fig. 5 is not stated (the Cu-Ti study of [23] used 30 s per point, C-001); (4) the analysis uses up to 150,000 retained states per chain with 344 component proposals each (Sec. 6.4), and no analysis time is reported (the method of [18] took about 8 hours for a 12,000-frame data set, C-004); (5) the title's "single-shot" holds for modes of about 6-10 µm; for grains of 20 µm and larger the paper itself uses five pooled patterns (Fig. 3) and says single-pattern recovery is limited by few grains; (6) in the experiment the method works for the two coarser foils only. The statement is hedged ("expected to be"), and the instrument can take patterns in 1 s [23]. A test of recovery at 1-10 s exposure and a measured analysis time are the missing pieces.

**Literature.** [23] supports short acquisition on the instrument; [18] indicates the cost of the sampler. Both opened.

**Alternatives.** The throughput advantage over EBSD depends on analysis time and number of patterns pooled, which are not reported.

**Strongest reading.** XRD of unpolished foils needs less preparation than EBSD, the acquisition hardware can record patterns in seconds, and the method recovers the GSD in simulated 150 s patterns for modes ≥ 6 µm; the advantage in short exposures and in total time per sample is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.2 p. 9, Sec. 6.4 p. 11, Fig. 3, Sec. 2.2; C-001, C-004
- **Would settle it:** recovery tests at 1, 10 and 30 s simulated exposure and the wall-clock analysis time per pattern.
- **Defence pass (Phase 7).** Strongest reply for the authors: the sentence is an expectation ("is expected to be particularly useful"), not a result; the advantages named (minimal preparation, short exposures) are properties of transmission XRD, supported by [23] ("exposure times as short as 1 s", C-001) and by the unpolished XRD specimens (p. 8); and the paper states that large grains need several scans ("Recovery of GSDs from XRD patterns for materials with large grains may be limited ... multiple scans", Sec. 2.1, p. 3; "A well-designed experiment must balance spot separability with adequate grain sampling", p. 6). Is it answered in the review? In part: the review notes the hedge and the instrument's 1 s capability. The reply covers the pooled-pattern limit for large grains and the generic advantages of XRD, but not the premise that the advantage holds for this method: no recovery test at short exposure (synthetic 150 s, experimental exposure unstated, 30 s in [23]) and no analysis time are shown, and the abstract rests its significance on exactly these. This is an abstract (headline) claim that stands only in a narrower form (reduced preparation; short acquisition possible on the instrument; recovery shown for 150 s simulated patterns and mid-sized grains), so the rubric's headline rule gives Major. Re-rated on the rubric's tests alone: Major retained; no change. Passages: abstract (last sentence), Sec. 2.1 p. 3, Sec. 6.2 p. 9.
- **Summary:** Hedged, but no short-exposure recovery test and no analysis time; single-shot holds for mid-sized grains only.

### F-02: Acquisition takes about 1-10 s per point on a laboratory system [23]

**Check.** [23] states exposure times "as short as 1 s" and shows patterns from 1 to 100 s; its Cu-Ti study used 30 s per point (162 patterns in about 90 min including transfers) (C-001). The quoted 1-10 s range is within "as short as 1 s" for generic patterns, but it is not the exposure used for this paper's data (not stated; 30 s in [23]; 150 s in the simulation).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Sec. 6.2 p. 9; C-001
- **Would settle it:** the exposure time of the Fig. 5 patterns and recovery at that exposure.
- **Summary:** [23] supports "as short as 1 s"; the data analysed here are 30 s (in [23]) or 150 s simulated.

### F-03: Complementary to EBSD

**Check.** The paragraph argues that EBSD gives morphology, orientation and neighbour relations, while XRD samples the bulk, needs little preparation and is fast. Both halves are standard and consistent with the paper's use of EBSD as the reference. "Complementary" is a modest claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A modest, standard statement.

### F-04: A promising approach for autonomous and high-throughput characterization

**Check.** The sentence is hedged ("promising") and rests on "the demonstrated ability to accommodate crowding and texture", which is demonstrated for one unimodal GSD family and one fibre texture in simulation (C-01, C-02) and which fails for the finest experimental foil (D-08). The adaptability of the jointly learned prior is argued (B-01, B-02), not isolated. The sentence is a reasonable prospect statement but its stated evidential base is narrower than the wording.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p. 7
- **Would settle it:** an automated run over a gradient library with a pass criterion (see C-13).
- **Summary:** "Promising" is fair; the "demonstrated ability" it rests on is narrower.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
