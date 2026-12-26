# Group D: Model and comparison with experiment

### D-01: Model CdGM analogs skewed, opposite in 1L and 2L

**Claim (verbatim).** "In 1L, the majority of CdGM-analog gaps are larger toward the right side of the lobe and cross zero energy steadily as one evolves toward the left side; the opposite happens in 2L." (p. 3)

**Internal evidence.** Fig. 3a,b shows dispersing features; the 1L right skew agrees with published calculations and tunneling data [C-001, C-002, C-003]. The 2L leftward trend depends on the large Zeeman term (g = 53).

**Literature.** See left.

**Alternatives.** Not applicable to a model result.

**Standard practice.** Parameter dependence should be shown.

**Strongest reading.** For the chosen parameters the model behaves as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-001; C-002
- **Summary:** Consistent with the published model family; 2L relies on the fitted large g.

### D-02: Ic inherits LDOS skew

**Check.** The deposited Icth has its weight right of centre in 1L (+0.013 T centroid) and left in 2L (-0.022 T), and [27] reports the 1L inheritance [C-001, C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001; C-007
- **Summary:** Confirmed in the saved calculation.

### D-03: Five free parameters

**Claim (verbatim).** "our microscopic model contains five free fitting parameters: the chemical potential µ, the SC/SM coupling ΓNS , the junction transparency TN , the average radius Rav of the CdGM analog wave-functions and the effective g-factor" (p. 3)

**Internal evidence.** The deposited code multiplies the calculated Ic by pref = 0.8 before drawing Fig. 3c and converting to Fig. 3d [C-007]; Te = 460 mK is a further constant. The paper mentions no prefactor. It shows in the paper itself: Fig. 3c reads about 116 nA at B = 0, while Fig. S8 says the same fitted calculation has Ic(0) = 144 nA (116/144 = 0.8).

**Literature.** None.

**Alternatives.** A lower TN could absorb part of the factor, but 0.8 is applied after the calculation at TN = 0.24. The rescalings quoted in Fig. S7 (0.4, 0.4, 0.5) are relative to the unscaled calculation: matching each gate run's zero-field switching current gives 0.39, 0.38, 0.53. The authors could reply that an overall scale amounts to a lower TN, which S-II.C argues for the other gate voltages; but Fig. 3 quotes TN = 0.24 and no refit is shown. In Fig. 3d only the ratio of scale to Te matters (the factor 0.8 at 460 mK gives the same curve as no factor at 575 mK), but the paper states 460 mK. Separately, the conversion constant in the code, 74.4 nA per meV, commented as 2e/h x meV, is about 4% below that product (77.5 nA); it enters Fig. 3c and Fig. S8 alike and does not offset the factor.

**Standard practice.** P-9 departs.

**Strongest reading.** The microscopic model has the five parameters listed; the plotted comparison has at least one more, an undisclosed overall scale, and Te.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. S8; C-007
- **Would settle it:** Plot the unscaled calculation, or state and justify the factor 0.8.
- **Summary:** An undisclosed factor 0.8 scales the theory curve; Fig. 3c and Fig. S8 disagree by it.

### D-04: Parameters separately determined

**Claim (verbatim).** "Since a single parameter set must reproduce the opposite skewness in 1L and 2L, as well as R0 /RN , the two parameters cannot compensate for each other." (p. 4)

**Internal evidence.** No fit procedure, objective function, scan or uncertainty is given; I found no optimizer for these parameters in the code, and many hand-named parameter sets are saved [C-007]. Also R0/RN is computed from the same data as IcAH, so it adds no constraint.

**Literature.** None.

**Alternatives.** Other (μ, Rav) pairs may fit equally well; nothing excludes them.

**Standard practice.** A parameter scan with a stated misfit measure.

**Strongest reading.** The two parameters act differently in the model, as described.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-007
- **Would settle it:** A misfit map over (μ, Rav, g).
- **Summary:** No fit statistics; R0/RN is not an independent constraint.

### D-05: g factor behaviour

**Check.** No g scan is shown. Saved runs with other g carry file names that follow an older convention (the code states that the earlier "g = 17" meant a physical 17π), so I could not identify a physical low-g run to test this. [43] supports the 4 to 50 range quoted beside it [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: footnote 39; C-005; C-007
- **Would settle it:** A figure of Icth(B) for several physical g.
- **Summary:** No g sweep shown or identifiable in the deposit.

### D-06: Good agreement over whole field range

**Claim (verbatim).** "We highlight that using a single set of fitting parameters, the behavior of both Ic and R0 /RN is well captured across the entire B range explored, including the distinct behaviors of 1L and 2L." (p. 4; also p. 1 and "remarkable agreement")

**Internal evidence.** Reproduced from the deposit. With the 0.8 factor, theory minus data in R0/RN has rms 0.13 and maximum 0.25 (at 0.135 T) in 1L, rms 0.05 and maximum 0.09 in 2L. Without the factor and at the same Te, 1L rms is 0.18 and maximum 0.39, while 2L improves slightly (rms 0.04). The 1L minimum is at +0.016 T in theory and +0.034 T in data (centroid +0.016 against +0.027 T). Theory has steps near 0.12, 0.175 and 0.20 T that the data lack. Near 0.34 T theory R0/RN is about 1.0 and data 0.93.

**Literature.** [27] predicts right skew in nonzero lobes [C-001].

**Alternatives.** An agreement obtained with an adjusted scale, hand-set Te and five parameters is weaker than a prediction.

**Standard practice.** Quote a misfit measure and residuals.

**Strongest reading.** The model reproduces the direction of the shift in both lobes and the overall scale after rescaling; it gives about half of the measured 1L shift (47% by the minimum, 59% by the centroid) and misses the low-field half of 1L.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-007
- **Would settle it:** Residuals of an unscaled calculation against data, with a stated fit criterion.
- **Summary:** Qualitative agreement in skew direction; large 1L deviations and an undisclosed rescaling.

### D-07: Depleted core gives symmetric Ic

**Check.** In the saved depleted-core run the Ic maxima and centroids lie within 0.006 T of the lobe centres, against +0.013 and -0.022 T for the fitted run [C-007]. The statement is about the model; its current is about 1600 times smaller.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8; C-007
- **Summary:** Verified in the saved calculation.

### D-08: Vanishing of Ic must come from CdGM crossings

**Claim (verbatim).** "Instead, it must arise from a finite population of CdGM analogs crossing zero energy and thus closing their respective gaps in those B-field regions" (p. 3)

**Internal evidence.** The shell gap stays finite in the fitted lead model. In the metallic windows the calculation gives a few nA, not zero.

**Literature.** Consistent with [C-001].

**Alternatives.** Thermal smearing: at Te = 460 mK a few-nA Ic gives R0/RN above 0.95, indistinguishable from normal. Orbital suppression and junction-region effects are not examined.

**Standard practice.** P-8 departs.

**Strongest reading.** CdGM crossings reduce Ic near the edges in the model; thermal smearing then hides what remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001; C-007
- **Would settle it:** Lower electron temperature measurement of the edge regions.
- **Summary:** Small Ic plus thermal smearing suffices; exclusivity is not shown.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
