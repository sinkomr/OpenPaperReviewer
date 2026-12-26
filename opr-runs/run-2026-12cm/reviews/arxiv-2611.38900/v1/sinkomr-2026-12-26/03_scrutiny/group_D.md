# Phase 3: Group D: Water sorption

### D-01: S-PVB absorbs more water, diverging with activity

**Claim (verbatim).** "At very low activity levels (a ∼ 0.3), the sorption of water appears nearly identical for both formulations but then progressively diverges with S-PVB absorbing more water in relation to C-PVB." (p.9, Fig. 9)

**Internal evidence.** S-PVB takes up more at every activity. Read values: 0.52 vs 0.47 % at a = 0.3 (ratio 1.11) and 1.06 vs 0.96 % at a = 0.5 (1.10). The absolute gap grows, but the relative difference is about 10 % already at a = 0.3, as a single scale factor (D-07) requires.

**Standard practice.** Uncertainty on the isotherms (P-2).

**Strongest reading.** S-PVB takes up about 8-11 % more water throughout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Replicate isotherms.
- **Summary:** Relative difference is roughly constant, not absent at low activity.

### D-02: Linear Henry regime up to a ≈ 0.5

**Claim (verbatim).** "include an initial linear Henry-like sorption mode (up to a ∼ 0.5) that is followed by a non-linear convex mode (fig. 9)" (p.9)

**Internal evidence.** In Fig. 9 S-PVB rises from 0.135 % at a = 0.1 to 1.06 % at a = 0.5: 7.8 times for 5 times the activity. The fitted ENSIC curve is convex from the origin.

**Strongest reading.** The isotherm is convex throughout, nearly linear only at the lowest activities.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Uptake divided by activity plotted against activity.
- **Summary:** Uptake is already clearly non-linear below a = 0.5.

### D-03: ENSIC fit implies water clustering

**Claim (verbatim).** "water clustering induced by water-to-water interactions is the governing water sorption mechanism in the PVB polymers since ks∗ > kp∗ in both cases." (p.10)

**Internal evidence.** Both fits follow the data and ks > kp expresses the convexity.

**Literature.** The abstract of [24] (C-001) supports clustering in PVB.

**Alternatives.** Convex isotherms can also arise from plasticization or swelling; ENSIC is one of several models that fit such data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-001
- **Summary:** Consistent with the data and prior work; model-based.

### D-04: Mean cluster size smaller in S-PVB

**Claim (verbatim).** "the MCS value is smaller, however slightly, in S-PVB when contrasted to C-PVB." (p.10, Fig. 10)

**Internal evidence.** At equal φs, Fig. 10 shows S-PVB lower by about 3 %. The text adds that this holds across the activity range; at equal activity the two sets of constants give 1.630 vs 1.635 (a = 0.5) and 2.217 vs 2.231 (a = 0.9), under 1 %. No fit uncertainty is given, and these differences are far inside what a few percent in ks, kp would produce.

**Standard practice.** Propagated uncertainty (P-2).

**Strongest reading.** The two have the same cluster size at equal activity to within about 1 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eq. 5, Fig. 9 constants, Fig. 10
- **Would settle it:** Uncertainties on ks, kp.
- **Summary:** Difference is under 1 % at equal activity with no error bar.

### D-05: Fitting variable does not affect conclusions

**Claim (verbatim).** "The selection of φ∗m in lieu of φs is utilitarian and bears no impact on the conclusions obtained from the ENSIC model insofar as it only affects the magnitude of the obtained constants." (p.9, footnote)

**Internal evidence.** Changing the variable rescales kp by about 100 and therefore changes k2 = (ks−kp)/kp, which enters eq. 5. Putting the quoted ks*, kp* and the φs of eq. 6 into eq. 5 as written gives MCS = 1.00 at all activities, not the 1.1-2.3 of Fig. 10. Fig. 10 is reproduced only if k2·φs is replaced by exp[(ks*−kp*)a]−1, which is the consistent form.

**Standard practice.** Quote the constants fitted to φs (P-9).

**Strongest reading.** The clustering sign ks > kp does not depend on the variable; the printed constants cannot be used in eq. 5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eqs. 4-6, Figs. 9, 10
- **Would settle it:** The k2 values actually used for Fig. 10.
- **Summary:** The printed constants do not reproduce Fig. 10 through eq. 5.

### D-06: Plasticizer deactivates VOH sorption sites

**Claim (verbatim).** "the plasticizer at hand would seem to render some free VOH unit sites inactive from the sorption point of view." (p.10)

**Internal evidence.** Uptake is per mass of whole sheet. With 27 and 17 wt% plasticizer, the resin fractions are 0.73 and 0.83, so dilution by a non-sorbing plasticizer alone predicts S/C = 1.14. The observed factor is 1.08 (and 1.08-1.11 point by point). If 27 and 17 wt% were instead parts added per resin mass, dilution would predict 1.27/1.17 = 1.09, again the observed value. Per mass of resin, C-PVB takes up as much or slightly more than S-PVB.

**Alternatives.** Simple mass dilution, with any small uptake by the plasticizer itself, accounts for the whole difference; the paper does not consider it.

**Standard practice.** Normalize uptake by resin mass (P-3).

**Strongest reading.** Sheets with more plasticizer take up less water per total mass.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp.3, 9-11
- **Would settle it:** Isotherms per resin mass with measured plasticizer fractions, and the isotherm of 3G8.
- **Summary:** Mass dilution alone predicts more than the observed difference.

### D-07: Sorption isotherms collapse with β*A = 1.08

**Claim (verbatim).** "the isotherms do collapse onto a single curve" (p.11, Fig. 9 inset, eq. 7)

**Internal evidence.** The inset overlay and the near-equal fitted shape constants (ks−kp = 2.20 and 2.21) agree with a single multiplicative factor. C-PVB data are imported (A-03) and no residuals are given.

**Alternatives.** The factor is what dilution would give (D-06); this does not weaken the collapse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Summary:** One factor superposes the isotherms within marker size.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
