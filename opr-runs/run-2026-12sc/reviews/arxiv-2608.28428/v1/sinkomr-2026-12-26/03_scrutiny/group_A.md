# Phase 3: Group A, device, linear response and fits

### A-01: bare resonator parameters

**Check.** Magnitude and phase data with the circle fit are shown in Fig. 1c with both junctions pinched off. No uncertainties are given, which affects nothing that follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit shown against data.

### A-02: pinched-off regime gives the bare resonator

**Check.** Fig. S3e shows no flux dependence with both junctions pinched off, which is the control that the reference state is independent of the junctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flux-independence shown in Fig. S3e.

### A-03: irregular gate dependence

**Check.** Fig. 1d and S3b show the irregular gate dependence. The multichannel explanation is the usual one for nanowire weak links; the channel number is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Irregularity shown; explanation routine.

### A-04: frequency shift consistent with Andreev transparency

**Claim (verbatim).** "These observations are compatible with tuning the transparency of ABS pairs." (p.3, Fig. 2a)

Fig. 2a shows the dip deepening from Dataset I to II and an avoided crossing in III. The single- and two-channel curves of Eqs. 1 and S8, with the basis in Park et al. and Metzger et al. [C-004, C-005], reproduce it. The wording is 'compatible', which is what is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-004; C-005
- **Summary:** Data and model curves agree.

### A-05: two-tone features

**Check.** Phase-dispersing features are visible for Datasets I and II with the calculated transition overlaid. The Dataset III panel is broad and saturated, and the dashed curve is hard to judge there. The claim is only 'consistent with'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dispersing feature visible for I and II.

### A-06: what Ref. [39] reports about junction length

**Claim (verbatim).** "The short-junction limit in InAs nanowire has been proven accurate up to ∼ 100 nm-long junctions [39]." (p.3)

**Literature.** Abay et al., read as arXiv v3 [C-007], study InAs nanowire junctions over a range of lengths, place the short/long crossover where the Thouless energy equals the gap (about 1.1 ξD, with ξD = 245 nm), and say most of their devices are intermediate. A statement that the short-junction formulas are accurate up to 100 nm was not found in the copy read.

**Consequence.** The paper's own junctions (250 nm) are near that crossover, and the text already treats the short-junction formulas as an effective description with a fitted gap, so no conclusion changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** The passage or figure of Ref. [39] that sets 100 nm as the limit of validity.
- **Summary:** The cited work supports a looser statement: length matters on the scale of about 250 nm.

### A-07: participation ratio

**Check.** The values agree with Table S1. The inputs to the estimate (Ls, Lr) are not given, so 0.028 cannot be recomputed. The departure of the fitted values from it is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated openly; range matches Table S1.

### A-08: Δ said to be fixed but differs within a dataset

**Claim (verbatim).** "In particular, the fitting parameters are τ and λ, while ∆ is kept fixed." (Supp. Sec. F)

**Internal evidence.** Sec. F says Δ is fixed at the two-tone estimate, (16, 15, 13) GHz for Datasets I–III, with only τ and λ fitted. Table S1 lists Δ = 9 GHz for the one-channel fit of Dataset III and 13 GHz for the two-channel fit; Dataset V has 15 and 13 GHz and Dataset VI 9.5 and 12.8 GHz. The main text (p.3–4) also says τ(V1) and Δ(V1) are extracted from the fit.

**Other reading.** Δ could have been held fixed at a different, hand-chosen value in each fit; Sec. F does not say so, and the main text says Δ(V1) is extracted from the fit.

**Consequence.** The fitting procedure is not what Sec. F describes for at least some datasets. The model is used only qualitatively.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Sec. F; Table S1
- **Would settle it:** A statement of which parameters were free for each fit, with their uncertainties.
- **Summary:** Table S1 gives different Δ for the same data, against the stated fixed Δ.

### A-09: two-channel fit

**Check.** Fig. 2a: the dashed curve follows the Dataset III points near π where the solid curve misses by about 10 MHz, and solid and dashed curves coincide for I and II. The added parameter τ2 and a different Δ account for the freedom.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2a.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
