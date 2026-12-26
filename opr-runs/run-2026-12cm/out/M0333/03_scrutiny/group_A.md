# Phase 3: Group A, Quiescent dynamics and persistence

### A-01: Curling to jittery motion at 6 wt%

**Check.** Fig. 2a shows curls at 51–65 µm and irregular tracks at 113–125 µm; Table I has τr falling from about 8 s to 2–3 s across the same range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Table I
- **Summary:** Fig. 2a shows the change with size and tau_r in Table I falls with size.

### A-02: Ballistic motion at 1.5 wt%

**Check.** Fig. 2b tracks are nearly straight over 120 s and the correlation in Fig. S1b stays near 1 to 20 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. S1b
- **Summary:** Nearly straight tracks and a flat velocity correlation at all sizes shown.

### A-03: Table I summarizes the measurements

**Claim (verbatim).** "The system parameters and measured values are summarized in Supplementary Table I." (Sec. III.A; Table I)

**Internal evidence.** Table I's internal arithmetic is consistent (Lp = v τr and Pr = Lp/a to rounding, recomputed for all 47 rows). It does not match Fig. S1(a). At 6 wt% Table I lists droplets of 61, 63, 66 and 67 µm with speeds 37.6–40.3 µm/s; Fig. S1(a) shows no 6 wt% point between about 57 and 75 µm. Table I has 43.1 µm/s at 82 µm, above any red point near that size (≤ 33 µm/s). At 1.5 wt% it has 13.7 µm/s at 118 µm, where the figure's points are near 23–25 µm/s. No glycerol or PEO rows exist although Figs. 6 and 7 use them.

**Literature.** No outside source involved.

**Alternatives.** Figure and table may show different droplet sets; the paper does not say so.

**Standard practice.** One data set per quantity, or a statement of the difference (P-6).

**Strongest reading.** The table lists values for 47 droplets whose trends agree with the figure; it is not the data plotted in Fig. S1(a).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. S1a
- **Would settle it:** Release the per-droplet data behind Fig. S1 and Table I.
- **Summary:** Table I and Fig. S1(a) disagree on which sizes were measured and on several speeds.

### A-04: Fuel and size said to lower propulsion

**Claim (verbatim).** "increased fuel (surfactant) availability or size typically enhances direction fluctuations, resulting in lower droplet propulsion" (Sec. III.A)

**Internal evidence.** The sentence is offered as agreeing with the observation just before it, that v0 falls with decreasing size and concentration. Fig. S1(a) and Table I show speed higher at 6 wt% than at 1.5 wt% and rising with size. More fluctuation is supported (A-01); lower propulsion is not.

**Literature.** Refs. [11, 35] were not opened; the finding rests on the paper's data.

**Alternatives.** The authors may mean lower net displacement rather than lower speed.

**Standard practice.** P-6.

**Strongest reading.** More surfactant or a larger droplet gives more reorientation, and in these data a higher speed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A; Fig. S1a; Table I
- **Would settle it:** Reword: propulsion speed rises while persistence falls.
- **Summary:** The paper's own speeds rise with both surfactant and size.

### A-05: Pr falls with size at 6 wt%

**Check.** Table I gives Pr 4.4 to 0.6; group means are 3.6, 1.7 and 0.9 for the three size classes. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; Fig. S1c
- **Summary:** Table I gives 4.4 to 0.6 over 49 to 127 um.

### A-06: Surfactant changes Pr a hundredfold

**Claim (verbatim).** "lowering the surfactant concentration increases P r by nearly two orders of magnitude" (Sec. III.A)

**Internal evidence.** Median Pr is 1.9 (6 wt%) and 125 (1.5 wt%), a ratio of about 65. At 1.5 wt% τr runs from 116 to 2222 s, while trajectories are 120 s long (Figs. 2b) and Fig. S1(b) shows lags to 20 s. A correlation exp(−120 s/τr) is still 0.36 for τr = 116 s and 0.95 for 2222 s, so the fit sees at most one decay time, usually a small fraction of one. 21 of 22 values exceed the record length and 12 exceed 600 s. No uncertainty or fit window is given.

**Literature.** Izzet et al. report a steep fall of persistence time with surfactant in a different surfactant (SDS) [C-004], so the direction is expected.

**Alternatives.** Slow drift, weak residual flow or wall guidance in the well could set the apparent τr; nothing tests this.

**Standard practice.** Records several times τr, or τr quoted as a lower bound (P-8).

**Strongest reading.** Persistence at 1.5 wt% is far longer than at 6 wt%, by at least an order of magnitude (estimate assuming τr of order 100 s or more); individual values above about 100 s are not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. III.A; C-004
- **Would settle it:** Records of 20 min or more at 1.5 wt%, or quote lower bounds.
- **Summary:** Pr certainly rises strongly, but the 1.5 wt% values come from 120 s records that cannot fix persistence times of hundreds of seconds.

### A-07: Agreement with earlier persistence data

**Check.** The preprint of [34] reports that τ falls by more than four orders of magnitude over one decade of SDS concentration [C-004]; the surfactant differs from TTAB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The source reports four orders over one decade, in SDS rather than TTAB.

### A-08: PEO persistent, glycerol jittery

**Check.** Fig. 6a,c show this for three PEO and six glycerol droplets. The Péclet explanation attributed to [11] is in a later paper by the same group [C-009]; the preprint of [11] read here [C-008] does not state it and the published version returned HTTP 403.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a,c
- **Summary:** The two panels show straight and jittery tracks.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
