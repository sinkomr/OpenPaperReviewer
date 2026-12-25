# Group C: Robustness

### C-01: Robustness to impurity fraction, size, shift, displacement

**Claim (verbatim).** "The method remains robust to common experimental artifacts, including low impurity phase fractions, small crystallite size, peak shifts, sample displacement" (Abstract)

**Internal evidence.** Fig. 4 tracks only the CNN probability of the correct phase. It stays high to 1 wt% for two of three pairs (Mn3O4 is lost at 3 wt% and below), to 0.3 deg uniform shift (at 0.5, about 0.75-0.8 for LiMn2O4 and Fe2O3 and near zero for TiO2; zero at 0.75), and to 0.75 mm displacement (Fe2O3 0.009 at 1.0 mm). Crystallite size rests on four ball-milled patterns with no measured size.

**Literature.** None needed.

**Alternatives.** High probability for the right phase is sensitivity only. The same screen has precision 0.180 on pristine data, so a high score is weak evidence of identification. No false positives, refined results or scores after DARA are reported for the impurity, shift or displacement series. Uniform shifts are numerical.

**Standard practice.** P-6, P-8: 2-3 compounds per series; no replicates.

**Strongest reading.** The CNN screen keeps flagging the correct phase for perturbations inside or slightly beyond the training ranges, for the few compounds tried; it fails for larger shifts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 11; p. 18
- **Would settle it:** Report full-pipeline precision and recall on each stress series, with measured crystallite sizes and more compounds.
- **Summary:** Shown only as CNN sensitivity within about the training range on a few compounds.

### C-02: Robustness to texture

**Claim (verbatim).** "The method remains robust to common experimental artifacts, including … texture" (Abstract)

**Internal evidence.** Fig. S5: MoO3 probability 0.052 for the fully textured film, 0.998-1.000 after 1-20 min milling. The Results say GALAXI "can become unreliable" under strong preferred orientation and the Discussion says performance "degrades sharply". The abstract lists texture among artifacts the method is robust to.

**Literature.** March-Dollase augmentation is used in training; no outside source needed.

**Alternatives.** The mild-texture successes may reflect patterns already close to random; the degree of texture is not quantified (no March coefficient).

**Standard practice.** P-6, P-8: one compound, four patterns, CNN screen only. Table S1.1 shows the training texture range does not improve validation F1.

**Strongest reading.** The MoO3 classifier detects mildly textured powders and fails on a strongly textured film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; p. 11; p. 18; Fig. S5
- **Would settle it:** Quantify texture for each film and test several layered or needle-like compounds through the full pipeline; or remove texture from the abstract list.
- **Summary:** Fails for strong texture, as the paper's own body states.

### C-03: Impurity series

**Check.** Fig. 4a matches the text for the CNN probability. The caption names Fe2O3 where the legend and text have Fe3O4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Matches Fig. 4a.

### C-04: Uniform-shift series

**Check.** Fig. 4b matches for 0-0.3 deg. The 0.4 deg level listed in Methods 8.3, the first beyond the training range, is not plotted or discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Matches Fig. 4b.

### C-05: Displacement series

**Check.** Fig. 4c matches. The 0.2 mm level in Methods 8.3 is not plotted. The equivalent angle shift depends on the goniometer radius, which is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Matches Fig. 4c.

### C-06: Ball-milled samples

**Check.** 0.889 = 8/9, what four single-phase patterns with one extra call would give (inference; Fig. 2a shows four). Whether DARA was applied is not said, no result figure or table is given, and crystallite sizes are not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 11; Fig. 2a
- **Would settle it:** Per-pattern results with the pipeline stated and Scherrer or refined sizes.
- **Summary:** Very small set, pipeline unstated, broadening unquantified.

### C-07: Failure under strong texture

**Check.** Fig. S5 shows it for MoO3 (0.052). The axis calls the treatment ball milling, the caption and methods SpeedMixer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Summary:** Shown by Fig. S5.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
