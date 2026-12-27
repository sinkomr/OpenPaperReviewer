# Group F: Dependence on Hall-bar width (set B, x = 0.051, 1.5 K)

### F-01: Bc basically constant with a small downward trend

**Claim (verbatim).** "Figure 7(a) shows a basically constant Bc with a small trend of lower values towards smaller Hall bar widths." (Sec. III D, p. 8; Fig. 7a)

**Check.** Read values: Bc ≈ 111 (100 nm, no error bar), 121 ± 3.5 (300 nm), 129 ± 3.5 (500 nm), 129.5 ± 1.5 (1 µm), 125 ± 2.3 (3 µm) mT. The total spread is 15 % about the mean of 123 mT. The 3 µm value lies below the 500 nm and 1 µm values, so the dependence is not monotonic; the "trend" rests on the two narrowest bars (300 and 100 nm). The error bars (1.5–3.5 mT) are smaller than the scatter between devices, so the scatter is device-to-device, not measurement noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Would settle it:** A second device for each width.
- **Summary:** Bc is constant within 15 %, lower at 100–300 nm, but not monotonic in W.

### F-02: Thickness reduction as the cause of lower Bc

**Claim (verbatim).** "This trend is possibly due to the thickness reduction of narrower Hall bars found from the TEM analysis." (Sec. III D, p. 8)

**Internal evidence.** The only thickness data are two lamellae, 1 µm (12.8 nm) and 5 µm (14 nm) (B-04), neither the 100 or 300 nm bars that carry the "trend", and from sister samples (B-05). In Fig. 7a the 1 µm bar, which is the thinner of the two, has Bc = 129.5 mT, above the 3 µm bar (125 mT): the thickness difference goes the wrong way for the explanation. No Bc-vs-thickness data exist in this paper.

**Literature.** In [15] (C-001, opened), reducing co-evaporated films from ≈ 20 to ≈ 8 nm left Bc "not much affected" ("the coercive field Bc ... is not much affected by the thickness reduction, although for the thin samples a systematic increase with Cr concentration is observed"), far more thickness change than the 9 % here.

**Alternatives.** Device-to-device scatter of ≈ ±8 % (F-01); edge roughness; different Cr uptake at narrow openings (B-02).

**Standard practice.** A causal explanation should be supported by an independent variation of the cause.

**Strongest reading.** Narrow bars may be thinner; this paper does not show that thickness sets Bc here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; Sec. II C p. 4; C-001
- **Would settle it:** Bc of films of several thicknesses at fixed x and width, with the thickness of the measured bars.
- **Summary:** The thickness data cover other widths, go the wrong way for the 1 µm bar, and [15] saw little thickness effect on Bc.

### F-03: No significant width dependence of Bc

**Claim (verbatim).** "For a fixed Cr content, no significant width dependence of the coercive field is found" (Conclusion, p. 8)

**Internal evidence.** From F-01: five widths over a factor 30, Bc within 111–130 mT, one device per width. The claim says no dependence is found, and none that is monotonic is found; the largest deviation from the mean is −10 % (100 nm). The paper's own text describes a small downward trend (F-01), which the conclusion drops as not significant.

**Literature.** None needed.

**Alternatives.** With a device-to-device scatter of ≈ 8 % and no replicates, a systematic width effect of up to about 10–15 % could not be seen; this is the detection limit of the claim.

**Standard practice.** One device per condition is common for a first demonstration; replicates (P-20) would bound the effect.

**Strongest reading.** Bc stays within ≈ ±8 % of 123 mT from 3 µm to 100 nm; an effect smaller than ≈ 10–15 % could not have been seen.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a
- **Summary:** No systematic Bc change beyond ≈ 10 % is visible down to 100 nm, with single devices.

### F-04: Rxx(0) follows 1/W

**Claim (verbatim).** "the sheet resistance Rxx follows the expected 1/W trend" (Conclusion, p. 8; Sec. III D, Fig. 7b)

**Internal evidence.** Read values of Rxx(0) at 1.5 K: ≈ 495 ± 5, 145 ± 3, 85 ± 2, 49 ± 1.5, 19.9 ± 1.3 kΩ at W = 0.1, 0.3, 0.5, 1, 3 µm (Phase 7 re-reading from the marker centres; 1 pixel = 1.3 kΩ; the 3 µm value agrees with Fig. 4d, 19.5 kΩ, and the Fig. S2 cusp, ≈ 19.7 kΩ). The products R·W are 49.5, 43.6, 42.3, 49.4, 59.7 kΩ·µm: constant within about ±20 % (+22 %, −14 % about the mean 48.9; max/min 1.4) over a factor 30 in W (calculation). That supports a width-independent sheet resistance, i.e. no sign of width-dependent damage or edge depletion at the 20 % level, if the voltage-probe spacing L is the same for all bars; L is not stated (Q-1), and the dashed line's parameters are not given. The 100 nm value in Fig. 7b (≈ 494 kΩ) is about 10 % below the corresponding value in Fig. S3d (≈ 540–558 kΩ), which is unexplained (Q-7). "Sheet resistance" is a misnomer for Rxx (Cosmetic).

**Alternatives.** Equal L/W scaling by design (L ∝ W) would give constant Rxx, so the scaling does show L fixed if it holds.

**Standard practice.** A scaling check should state L and give a fitted prefactor.

**Strongest reading.** Rxx(0) varies as 1/W within ≈ ±20 % from 3 µm to 100 nm for one device per width.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; Fig. S3
- **Summary:** R·W is constant within about ±20 % over a factor 30 in width.

### F-05: n2d independent of width

**Claim (verbatim).** "The electron concentration remains in the same order of magnitude and is generally not expected to be dependent on the Hall bar dimensions." (Conclusion, p. 8; Sec. III D, Fig. 7c)

**Internal evidence.** Fig. 7c: n2d ≈ 1.65, 2.3, 5.0, 2.55, 1.0 × 10^14 cm⁻² at 0.1, 0.3, 0.5, 1, 3 µm (±0.05 as read): a factor 5 range, non-monotonic, no uncertainties. The 500 nm point (5.0 × 10^14) comes from a gate-series device (Fig. S3b) and rests on a Hall slope of ≈ 1.3 Ω/T, i.e. ≈ 12 Ω change over 9 T against an AHE of ≈ 190 Ω. The paper says the variation "can be expected for strongly disordered thin films". It also says (Sec. III C) that Hall analysis may give "misleading results" in this very regime (E-05), and uses n2d here as a measure. Constant resistivity (F-04) with n2d varying fivefold would need the mobility to vary inversely; no mobility is given.

**Alternatives.** The scatter reflects the sensitivity of a small-slope fit rather than carrier density.

**Standard practice.** n2d should have an uncertainty and a stated fit window (P-4, P-27).

**Strongest reading.** The Hall-slope n2d lies between 1 and 5 × 10^14 cm⁻² for all widths with no systematic dependence on W; with the scatter and missing uncertainties, a width effect smaller than a factor ≈ 3 cannot be excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; Fig. S3b; Sec. III C p. 8
- **Would settle it:** n2d with uncertainties from a stated fit window, plus mobility, for each width.
- **Summary:** A factor-5 non-monotonic scatter with no uncertainty is described as "same order of magnitude".

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-04
- Registry changes made in this phase: none
