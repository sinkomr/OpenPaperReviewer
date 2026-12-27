# Group C: PCA and yielding

### C-01: the stated PCA pipeline

**Claim (verbatim).** "This preprocessing centers and standardizes each strain field before taking the absolute value" … "uncentered second-moment decomposition of X." (Sec. 2.2)

**Internal evidence.** By Eq. 2 every element of X is non-negative, and the text calls the decomposition uncentred. X^T X is then non-negative and, by the Perron-Frobenius theorem, its leading eigenvector can be taken non-negative: before any further step, PC1 loadings and PC1 projections each have one sign, which the decomposition leaves open. The plots show both signs, and every projection curve (Fig. 5c-d) and component map (Fig. 6) spans -1 to 1. Eq. 4 does not give such values, so at least a rescaling was applied that the paper does not describe. With a min-max rescaling the written pipeline can give the plots: in a Phase 7 simulation of 120 maps of independent noise, the non-negative PC1 loading, rescaled, had both signs and a median near zero (-0.11), as in Fig. 6 (medians -0.12 to +0.05). Maps that repeat one fixed pattern gave medians near -0.7.

**Literature.** The same preprocessing is written in [14] [C-002]. [13] uses signed, zero-mean, unit-variance maps and states that it normalizes its components to ±1 [C-001].

**Alternatives.** Temporal mean-centring (as common PCA libraries do) or omitting the absolute value would also give signed outputs. Which was done cannot be told from the paper.

**Strongest reading.** The written steps may have been applied, followed by an unstated rescaling to [-1, 1] with an unstated sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2-4; paper: Figs. 5c-d, 6
- **Would settle it:** the analysis code, or a statement of centring, rescaling and sign.
- **Summary:** The description omits at least the rescaling to [-1, 1] that gives the plotted values their signs.

### C-02: two components capture the deformation

**Claim (verbatim).** "the first two principal components account for approximately 80% of the cumulative variance … represented by the first two dominant deformation modes" (Sec. 3.2)

**Internal evidence.** Fig. 5b gives 0.733, 0.785, 0.775, 0.795, so "approximately 80%" holds to within 7 points. The second sentence reads this as deformation modes. For an uncentred decomposition of |z| values from pure Gaussian noise, the first component alone holds mean²/second moment = 2/π = 0.64 of the sum of squares; the observed PC1 values are 0.62-0.71. If the data were centred instead (C-01 leaves this open), this estimate does not apply.

**Alternatives.** Offset from the absolute value; noise. No noise or static-image run excludes them.

**Strongest reading.** Two components hold 73-80 % of the sum of squares or variance of the processed maps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Eq. 2
- **Would settle it:** the same scree plot for a static (unloaded) image series.
- **Summary:** The percentage is roughly right; that it measures deformation modes is not shown.

### C-03: a PCA2 peak near yielding

**Claim (verbatim).** "PCA applied to sequential strain fields reveals a characteristic peak in the second principal component projection near the yielding transition" (Abstract)

**Internal evidence.** Fig. 5d shows one clear maximum in each of the four curves, at axis strains 0.53-0.66 %, where the curves of Fig. 5a bend. Both are indexed by the same frames, so the coincidence with the knee does not depend on the strain scale (A-02).

**Literature.** [13] reports the same kind of peak for two alloys, with yield defined differently [C-001].

**Alternatives.** The sign of a singular vector is arbitrary [C-003]; a flipped PC2 would show a trough at the same place, so the location stands. A change from noise-dominated to structure-dominated maps could also make the peak (C-07); that concerns its meaning, not its presence.

**Standard practice.** No control without yielding and no variation of the window end (P-3, P-4).

**Strongest reading.** As written, for these four records and this window.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5d; C-001
- **Summary:** All four PCA2 curves peak where the stress-strain curve bends.

### C-04: agreement with the 0.2 % offset criterion

**Claim (verbatim).** "showing agreement with the conventional 0.2% offset criterion across the investigated conditions." (Abstract)

**Internal evidence.** From Fig. 5e, offset against PCA: 0.656/0.657, 0.638/0.613, 0.654/0.651, 0.626/0.532 %. Differences 0.001, 0.025, 0.003, 0.094 %; the last is 15 %, about two sampling steps of 0.044 %. The four offset values span only 0.030 %, so the data cannot show that the PCA value follows the yield strain: their mean, 0.644 %, used as a constant, is within 0.018 % of all four, closer than PCA for two specimens (100 and 300 °C). The offset strain itself is read on the crosshead axis (A-02), where the elastic slope is machine-dominated. No tolerance for "agreement" is stated.

**Literature.** [13] compared the PCA peak with the maximum of the second derivative of stress, not the 0.2 % offset [C-001].

**Alternatives.** Both markers lie in the narrow knee of nearly identical curves.

**Standard practice.** Uncertainty on both values and a range of yield strains (P-2, P-7).

**Possible reply.** The paper reports the larger deviation at 300 °C (Sec. 3.2), and the PCA value uses no stress data. This supports closeness in three specimens, not that the peak follows the yield strain.

**Strongest reading.** The PCA2 peak falls within 0.03 % crosshead strain of the offset value in three specimens and 0.09 % below it at 300 °C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. 5e; paper: Figs. 3, 4
- **Would settle it:** specimens with clearly different yield strains, specimen-gauge strain, and uncertainties on both estimates.
- **Summary:** Close for three specimens, 15 % low for the fourth, over almost no range in yield strain.

### C-05: signatures survive changes in mechanical response

**Claim (verbatim).** "The results indicate that PCA-derived deformation signatures remain identifiable despite thermally induced variations in mechanical response." (Abstract)

**Internal evidence.** A PCA2 peak and a PC1 hotspot near the failure appear in all four specimens. The responses they are tested against barely differ: offset yield strain 0.626-0.656 %, UTS within about 4 %, reference and 100 °C overlapping. One specimen each, so "thermally induced" is not established (A-03).

**Alternatives.** Four near-replicate tests would give the same result.

**Possible reply.** At 300 °C localization is much earlier (Fig. 4), so the behaviour does differ. That difference appears after yield, and 300 °C is also where the PCA yield value departs most (Fig. 5e).

**Standard practice.** Conditions that change the response well beyond scatter (P-7).

**Strongest reading.** The signatures were seen in four specimens of one alloy with similar curves, after four different thermal histories.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5, 6
- **Would settle it:** replicated tests including a condition that changes yield strength strongly.
- **Summary:** The signatures recur, but the responses hardly differ.

### C-06: solely from DIC strain fields

**Check.** The first-stage window runs to UTS, which comes from the load cell; the paper says so (Secs. 2.2, 4). The PCA input is strain only, but the workflow as run is not, and no run with another window end is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2 p. 6; paper: Sec. 4 p. 12
- **Would settle it:** the peak position for windows ending at fixed frame counts chosen without the load data.
- **Summary:** The window end uses the load-derived UTS time.

### C-07: yielding reorganizes the strain distribution

**Claim (verbatim).** "The correspondence therefore indicates that yielding is accompanied by a detectable reorganization of the spatial strain distribution." (Sec. 4)

**Internal evidence.** Fig. 5c shows PC1 rising from -1 to +1 across the same range as the PCA2 peak. Eyy maps at the peak have standard deviation 0.0009-0.0025 about means of 0.0034-0.0047.

**Alternatives.** Each map is divided by its own standard deviation (Eq. 2). At small strain the map is mostly measurement noise; as strain grows a specimen-fixed pattern (real or DIC bias) rises above the noise, and the standardized map changes from one population to another. Two components describing such a crossover would give a rise in PC1 and a peak in PC2 without any change in how the material deforms. The paper does not exclude this: no noise floor, no static or elastic-only control (P-3, P-9).

**Possible reply.** The PC1 rise and PC2 peak are measured changes of the spatial pattern at the knee (Fig. 5c-d), and emerging heterogeneity would itself be a reorganization.

**Strongest reading.** The standardized measured maps change character near the knee. That much is established; that the material's strain distribution reorganizes, rather than noise or bias giving way to signal, is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; paper: Fig. 5c-d
- **Would settle it:** the same analysis on an elastic material or load level with matched mean strain-to-noise, or synthetic speckle images with uniform strain and camera noise.
- **Summary:** The standardized maps change at the knee; a noise-to-signal crossover as the cause is not excluded.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
