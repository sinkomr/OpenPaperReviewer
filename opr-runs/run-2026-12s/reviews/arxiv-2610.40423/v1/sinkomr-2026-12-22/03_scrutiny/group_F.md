# Group F: Circuit model

### F-01: Shape of Eq. (3)

**Check.** At B = 0 Eq. (3) gives RP(1+P²)/(1−P²) before the parallel channel and at Bsw gives RP, so the peak follows. It is an assumed form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Summary:** Follows from the expression.

### F-02: Fit quality

**Claim (verbatim).** "The fit shows excellent agreement with the experimental MRR traces at different D values (Figure 6b)." (Modelling, p.14; Fig. 6b)

**Internal evidence.** Fig. 6b: at D = 0 the model is near 14% where data are near 8% around 1.6 T, and at D = −0.7 differs by up to about 10 points near 1 T. No residuals or goodness-of-fit is given.

**Strongest reading.** The model follows the sign, size and overall shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Show residuals and parameter uncertainties.
- **Summary:** Shape and end values match; differences of about 10 points appear at 1–1.6 T.

### F-03: Intralayer saturation values

**Claim (verbatim).** "In contrast, a negative D enhances the NMR contribution, as seen for D = −0.7 V/nm, where the intralayer MRR saturates just below 40%." (Modelling, p.15; Fig. 6c)

**Internal evidence.** Fig. 6c at 3 T: about 41% (D = 0), 42% (D = −0.7 and 1.1). The three intralayer curves nearly coincide.

**Strongest reading.** The intralayer term is almost independent of D.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** Correct the text.
- **Summary:** The red D = −0.7 curve ends near 42%, above the D = 0 curve.

### F-04: Current distribution over layers

**Claim (verbatim).** "for positive D the current is confined to the two bottom layers, whereas for negative D it spreads across the entire stack." (Modelling, p.15; Fig. 6d)

**Internal evidence.** Fig. 6d shows this for the network. 30 nm / 0.791 nm ≈ 38 layers [C-001]; the text gives no reason for 10. All layers get equal resistances, so D does not act layer by layer.

**Alternatives.** Different fitted parameters or layer number could give other distributions; no sensitivity study is shown.

**Standard practice.** P-7.

**Strongest reading.** With fitted values, a ladder spreads current more when interlayer resistance is low.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d; paper: p.3; C-001
- **Would settle it:** Repeat fits with 38 layers and give the parameter sensitivity.
- **Summary:** True of a 10-layer fitted network; the channel has about 38 layers and no layer current is measured.

### F-05: One model for both current directions

**Claim (verbatim).** "an effective spin-circuit model that reproduces the anisotropic magnetotransport." (Abstract; p.15)

**Internal evidence.** Fig. 6 shows only I∥a with H∥c at three D. The I∥b results are stated with supplementary figures.

**Strongest reading.** The model fits the I∥a, H∥c traces approximately (F-02).

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.15
- **Would settle it:** Supply the I∥b fits with parameters and which of them differ from I∥a.
- **Summary:** The I∥b fits are only in Figs. S.16 and S.17; the main text shows I∥a, H∥c only.

### F-06: Model success as support

**Claim (verbatim).** "The ability of a single circuit model to capture both behaviours, therefore, provides strong support for our central interpretation of the magnetoresistance in CrSBr." (Modelling, p.15)

**Internal evidence.** The magnetic-response parameters are held fixed across D (p.14), but the other circuit parameters are refitted at each D, the intralayer term has an added phenomenological negative part. No alternative model is fitted.

**Alternatives.** A network with a different origin for either term would fit equally.

**Standard practice.** P-6: compare with a competing model, or predict data not used in the fit.

**Strongest reading.** The two-term picture is sufficient to describe the traces.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.14; paper: Eq. (3),(4)
- **Would settle it:** Fix parameters from independent data and predict a held-out D or thickness.
- **Summary:** A two-channel network with resistance parameters refitted per D can fit either sign without testing the mechanisms.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02, F-05
- Registry changes made in this phase: none
