# Group C: Local magnetic moment (Fe Kbeta x-ray emission spectroscopy)

Values below are read from Fig. 3b by eye (uncertainty about 0.03 in S/S0 and 0.3 GPa in pressure) and are marked as read values.

### C-01: what Kbeta XES measures

**Check.** The spin sensitivity of the Fe Kbeta' satellite through the 3p-3d exchange interaction is the basis of refs 26-28, and quantitative use against reference compounds is described there [C-010, C-021, C-011, abstracts read]. Ref 29 adds that the spin sensitivity of Kbeta is "dominated by the exchange interaction" but that covalency has a strong influence on both Kbeta and Kalpha lines [C-009]; the paper itself says so in the Discussion. The phrase "the entire 3d valence shell" and the statement that itinerant electrons are included are standard for an instantaneous (fs-scale) probe. Checklist P-26. Only abstracts of refs 26-29 were read, so confidence is Medium.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: quantitative milestones of S/S0

**Check.** Read values from Fig. 3b: S/S0 is about 0.92 (0 GPa), 1.0 (1.8), 0.6 (3.2), 0.55 (5.3), 0.30 (7.1), 0.43 (9.4), 0.25 (12), 0.20 (14.1), 0.13 (17.7), 0.14 (20.1), each with an error bar of about +/-0.07 from photon statistics. "Half by 5 GPa" matches 0.55 +/- 0.07; "30% at 8 GPa" matches the 7.1 GPa point and is within the error of an interpolation between 7.1 and 9.4 GPa (no point sits at 8 GPa); the "plateau at approximately 20%" is the mean of four points (0.13-0.25), with the dashed guide drawn flat at about 0.18. The agreement is within the plotted errors (P-17, P-23). S0 is not defined: the 0 GPa point is 0.92, not 1. The values are ratios against an ambient-pressure reference with no absolute scale.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: "dramatic and continuous" suppression

**Claim (verbatim).** "the XES spectra reveal a dramatic and continuous suppression of the local magnetic moment ... decreases steadily from ambient pressure" (Results p. 3)

**Internal evidence.** Fig. 3b: 0.92 and 1.0 at 0 and 1.8 GPa (no decrease within error), then 0.6 at 3.2 GPa (a drop of about 0.4, about 4 sigma for the combined errors), 0.55 at 5.3 GPa, 0.30 at 7.1 GPa, then 0.43 at 9.4 GPa (higher than at 7.1 GPa by about 1.3 sigma), then a slow fall. The dashed guide is a straight line that does not pass through the 0-2 GPa and 3.2 GPa points. The overall trend is clearly a decrease (S/S0 from about 1 to about 0.15), but the data do not show a steady decrease from ambient pressure; a step lies between 1.8 and 3.2 GPa, near the pressure range where ref 24 reported its magnetic anomaly and above the paper's structural transition (A-03), not discussed.

**Literature.** In an earlier XES study of BaFe2Se3 (ref 22) the local moment is roughly constant to 3 GPa and decreases above 3-4 GPa [C-005], so threshold-like behaviour is known in a related case.

**Alternatives.** Scatter of 2-3 sigma from systematics (different loadings, reference spectrum) rather than a real step.

**Standard practice.** Repeated runs and an error treatment beyond photon statistics (P-23, P-11).

**Strongest reading.** S/S0 decreases from about 1 at 0-2 GPa to about 0.15-0.25 at 12-20 GPa, with a step between 1.8 and 3.2 GPa and some scatter.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** XES points at 0.5-3 GPa in steps, with repeated spectra.

### C-04: "suppressed by nearly 80%"

**Claim (verbatim).** "the local iron magnetic moment is suppressed by nearly 80%" (Abstract)

**Internal evidence.** The abstract sets this number next to the persistence of order "up to the onset of superconductivity". The 80% (S/S0 about 0.2) is reached only above 12 GPa (0.25 at 12 GPa, 0.13-0.20 at 14-20 GPa). In the pressure region where order was observed (up to 7.7 GPa) and where superconductivity is reported (7.5-8.2 GPa), S/S0 is about 0.55 at 5.3, 0.30 at 7.1 and 0.43 at 9.4 GPa: a suppression of about 45-70%, not 80%. At 9.9 GPa, where order is gone, S/S0 is about 0.4. The quantity is S/S0, a ratio of IAD values at 300 K to an ambient value; it is a local spin proxy with no absolute scale and no conversion to a moment.

**Literature.** IAD against a nonmagnetic FeS2 reference is a standard approach [C-010, C-021] but is also "strongly" influenced by covalency [C-009]. The unit-cell volume falls by 17% between 0.3 and 10 GPa (Table S1: 521.6 to 431.1 Å^3) and Fe-Fe leg and rung distances shrink by about 5-8% by 16 GPa (Fig. S1b); shorter Fe-S bonds raise covalency and can reduce the IAD without a change in the 3d spin. A pressure-induced high-spin to low-spin crossover in FeS was observed by the same method [C-011], an alternative to a continuous loss of local moment.

**Alternatives.** (i) A covalency-driven decrease in IAD at constant moment. (ii) A spin-state crossover (high to low spin) of the whole Fe d shell instead of selective delocalisation. (iii) The "plateau" at about 0.18 as an offset between FeS2 (a covalent, low-spin pyrite reference) and BaFe2S3 rather than a residual moment: the 17.7 and 20.1 GPa points are 0.13 and 0.14 with errors of 0.07, which touch zero. The paper concedes (i) in the Discussion but does not test it.

**Standard practice.** Calibrate the IAD against reference compounds measured in the same run, state the absolute moment, and address covalency with multiplet calculations or a second reference (P-26, P-5, P-11). Not done here.

**Strongest reading.** The XES-derived local spin proxy falls to about 20% of its ambient value above 12 GPa and to about 30-55% at 5-7 GPa (where order persists). "Nearly 80%" holds only above the pressures where order, and the reported superconductivity, exist.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b (S/S0 about 0.3-0.45 between 7.1 and 9.4 GPa); C-009
- **Would settle it:** the absolute spin (in mu_B) from XES calibrated on several Fe compounds, shown against pressure up to 8 GPa alongside the ordered moment measured on the same pressure scale.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04 (for E-03, E-04)
- Registry changes made in this phase: none
