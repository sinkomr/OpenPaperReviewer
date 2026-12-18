# Group A: Sample, data and methods

### A-01: Sample preparation

**Check.** The preparation is a standard route for MnSi and is stated in enough detail (purity, arc melting, remelting, 1000 °C anneal for 48 h). No bulk composition measurement is reported; the only composition information is the Mn occupancy 0.965(14) from the refinement (Table S4), which the paper itself says does not fix the stoichiometry (B-08). Powder preparation (grinding, grain size) is not stated (Phase 0, unstated item 2), which matters later for G-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine, stated preparation; composition is not independently measured.

### A-02: Three HRPT datasets analysed independently

**Check.** Table II, Table S5 and Fig. S4 show separate fits of H1, H2 and H3 on their own grids, each with its own nuclear scale, calibration and profile parameters, as stated. "Independent" holds for the counting statistics and the measurement runs (May 2023, July 2025, October 2025, Table S1); the three share one sample, one instrument and one analysis route, so common systematics (sample, 54 K reference choice, form factor, profile model) are not tested by their agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Separate fits per dataset are shown; independence is statistical, not systematic.

### A-03: Magnetic-to-nuclear area ratios

**Check.** Table S6 gives {110}: 1.54, 1.60, 1.62 %; {111}: 1.39, 1.33, 1.14 %; {210}: 2.05, 2.04, 1.86 % for H1, H2, H3. The ranges in the text (1.6 %, 1.1–1.4 %, 1.9–2.1 %) agree with these after rounding. The text and the table use the same definition (complete group area over the 54 K nuclear area). My independent check of the magnitude is in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted ranges follow from Table S6.

### A-04: Subtraction and impurity phases

**Check.** A logical statement with its condition stated. The paper itself shows, in Sec. VI and Fig. S3, a case where the condition fails (a feature at 51.5° that varies with measurement history), and treats it as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A conditional statement; the paper itself documents a violation of the condition.

### A-05: Consistency of the datasets

**Claim (verbatim).** "The independent diffraction datasets yield consistent relative intensities and modulation amplitudes." (Sec. VIII, p. 16)

**Internal evidence.** Table II lists four datasets (H1, H2, H3, DMC). For the HRPT datasets the amplitudes are 0.4410(56), 0.4426(57) and 0.4372(33) μB: the weighted mean is 0.4391(25) μB and the deviations are 0.3σ, 0.6σ and −0.6σ, so they agree. Relative intensities of the groups (Table S6) agree for {110} (1.54–1.62 %); for {111} H3 is 18 % below H1 (1.14 against 1.39 %) and for {210} 9 % below (1.86 against 2.05 %); no errors on these ratios are given, so I cannot judge them. The DMC amplitude, 0.4729(56) μB, lies 0.034 μB above the HRPT mean. The combined standard deviation is √(0.0056² + 0.0025²) = 0.0061 μB, so the difference is 0.0338/0.0061 = 5.5σ and the intensity-equivalent is (0.4729/0.4391)² = 1.16. The DMC fit has χ² = 15.99 (ideal) and 8.29 (free) against 1.07–1.14 and 1.03–1.10 for HRPT (Table II); the paper attributes this to subtraction residuals (S2). The paper therefore states in Table II and S2 that DMC is "a complementary comparison, not a fit of comparable quality".

**Literature.** None needed.

**Alternatives.** The DMC–HRPT difference can come from the instrument's resolution function and background, from different subtraction references, or from sample changes between campaigns (Fig. S3 shows profile changes within a reference measurement). Nothing in the paper separates these.

**Standard practice.** P-25 asks that the quoted uncertainty include the spread between datasets and instruments.

**Strongest reading.** The three HRPT datasets give consistent amplitudes; the fourth dataset (DMC) differs by about 8 % in amplitude, which the paper discloses in Table II but the conclusion does not mention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Table S6; S2
- **Would settle it:** a table of the satellite-to-nuclear ratios per group with errors for all four datasets, and the DMC amplitude refitted with the HRPT-like background treatment.
- **Summary:** HRPT datasets agree; the DMC amplitude is ≈ 8 % (5.5σ) higher and not mentioned in the conclusion.

### A-06: Number of groups and Q range

**Check.** 18 free groups plus the two {100} groups set to zero make 20 (Sec. IV A; Sec. I: "20 distinct powder positions"), so the number agrees. The range 0.5–3.8 Å⁻¹ is the range of the fitted patterns (2θ = 11°–96° at λ = 2.45 Å gives Q = 0.49–3.81 Å⁻¹, which I recomputed as 4π sin θ/λ). The satellites themselves lie between {100} at Q = 2π/4.551 = 1.38 Å⁻¹ and {211} at 2π√6/4.551 = 3.38 Å⁻¹, so "over the range Q ≃ 0.5–3.8" overstates the Q range of the satellite groups. The groups are "independent" only in the sense of being separate fit coefficients.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Summary:** 20 groups is right; the satellites span Q ≈ 1.4–3.4 Å⁻¹, not 0.5–3.8.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
