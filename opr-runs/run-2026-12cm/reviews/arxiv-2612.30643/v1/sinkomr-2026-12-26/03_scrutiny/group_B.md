# Phase 3: Group B, Magnetometry and evaluation

### B-01: TComp of representative sample

**Check.** The field-cooled moment of d = 5 nm, t = 0.7 nm changes sign near 215-220 K (Fig. S3c, Fig. 2), inside 221 ± 18 K. The repeat sample gives 253 ± 15 K, so sample-to-sample spread is larger than this single-sample bar (see C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sign change agrees with the quoted value.

### B-02: Divergence at TComp

**Claim (verbatim).** "The field-cooled magnetization changes sign at about 220 K, where the saturation magnetization is minimal, and the coercive field diverges." (Sec. 3, p. 10)

**Internal evidence.** The sign change near 220 K is visible (Fig. 2 right). The saturation moment is broadly flat and lowest (about 1.6e-5 emu) from about 230 to 260 K. The coercive field defined in Sec. 2.3 (zero crossing, '@0 emu' in Fig. 2) falls to near zero around TComp; what rises is the saturation field and the hard sub-loop coercivity (saturation field about 48 kOe, hard sub-loop coercivity about 45 kOe, near 175 K).

**Literature.** Coercivity diverging towards compensation is reported for Tb/Co multilayers [C-003].

**Alternatives.** Not an issue of cause: the zero-crossing field is small because the soft component dominates it near TComp.

**Standard practice.** Name the field that diverges (P-5).

**Strongest reading.** Sign change, a moment minimum nearby, and a diverging hard-component switching field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. 2.3; C-003
- **Would settle it:** Wording change.
- **Summary:** The coercive field as defined does not diverge; the hard sub-loop field does.

### B-03: Decomposition reproduces loops

**Claim (verbatim).** "The decomposition reproduces the measured loops well, as shown in Fig. 3(a, b) for 150 K and 275 K" (Sec. 3, p. 10)

**Internal evidence.** Fig. 3b (275 K) follows the data closely. Fig. 3a (150 K) does not: the data level near ±2.9e-5 emu on the upper branch while the fitted sum is ±2.5e-5 emu, about 14% low. No residuals or parameter uncertainties are given.

**Literature.** The paper cites its ref. [19] for the soft/hard wording; [19] was not read and nothing here rests on it.

**Alternatives.** Imperfect background subtraction or a third component could cause the misfit.

**Standard practice.** Fit uncertainties and residuals (P-13).

**Strongest reading.** The two-component tanh model captures the two-step shape; amplitudes are uncertain at the 10-15% level at 150 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Residuals and refit with free amplitude and linear background.
- **Summary:** At 150 K the fit misses the saturation level by about 14%.

### B-04: Soft sub-loop coercivity

**Check.** Fig. 3c shows soft-loop coercive fields close to zero (below about 1 kOe) at all plotted temperatures, as claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3c agrees.

### B-05: Soft moment smaller far from compensation

**Claim (verbatim).** "For the sample in Fig. 3, it carries the smaller part of the moment far from compensation." (Sec. 3, p. 11)

**Internal evidence.** Fig. 3d contradicts this on the high-temperature side. At 25 K the soft moment (1.4e-5 emu) is smaller than the hard (2.9e-5), but from 150 K upward it is larger, and at 380 K, about 160 K above TComp = 221 K, it is 2.05e-5 against 1.5e-5 emu.

**Literature.** No outside source needed.

**Alternatives.** None: this is a reading of the paper's own plot.

**Standard practice.** Text and figure should agree (P-4, P-5).

**Strongest reading.** The soft component carries the smaller part only well below compensation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Correct the text, and discuss that most of the moment above TComp does not belong to the compensating component.
- **Summary:** Above TComp the soft sub-loop carries the larger moment.

### B-06: Single TComp per sample

**Claim (verbatim).** "Each sample therefore exhibits a single compensation temperature, identified from the hard sub-loop, which coincides with the minimum of the saturation moment and with the sign change of the field-cooled magnetization." (Sec. 3, p. 11)

**Internal evidence.** Shown for d = 5 nm, t = 0.7 nm (Figs. 2, 3) and partly for t = 0.9 nm (Fig. S1b), where the field-cooled moment stays positive up to 300 K and so no sign change is seen near 313 K. In Fig. 3d the soft component keeps a moment of order 1e-5 emu through TComp, so the sample as a whole does not compensate in saturation. Fig. S3 sign changes for d = 1.5 and 3 nm (about 123 and 72 K) sit about 18 K below the Fig. S2 values (141 ± 16, 90 ± 16 K), and the SI says TComp comes from the divergence while the main text uses the sign change.

**Literature.** The paper says its ref. [11] found such a two-component reversal in CoFe/Tb, one part nearly independent of temperature. Only the abstract was read [C-004]; it reports two-step switching under laser heating and does not mention that temperature independence, so it is not relied on.

**Alternatives.** A distribution of regions with different compensation temperatures, which the paper itself proposes on p. 12, would give an effective rather than a single TComp.

**Standard practice.** A table of each criterion per sample (P-18).

**Strongest reading.** Each sample's hard component has one compensation temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3d, S1b, S3; SI p. 18; Sec. 3, p. 12
- **Would settle it:** Table of TComp from each criterion for all samples.
- **Summary:** Shown for the hard component of few samples; the soft part does not compensate and criteria differ by up to about 18 K.

### B-07: Same behaviour in all samples

**Check.** Loop data are shown for only two of the samples (Figs. 2/3 and S1b, both d = 5 nm), and the decomposition for one.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, S1
- **Would settle it:** Sub-loop parameters for every sample.
- **Summary:** Data for the other samples are not shown.

### B-08: Multidomain state

**Check.** A more gradual reversal can come from a spread of switching fields or a tilted anisotropy as well as from domains, and no domain imaging is shown. The paper's own p. 12 offers anisotropy distributions as an explanation of loop splitting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. 3, p. 12
- **Would settle it:** Kerr or magnetic force imaging near TComp.
- **Summary:** Loop shape alone does not show a multidomain state.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
