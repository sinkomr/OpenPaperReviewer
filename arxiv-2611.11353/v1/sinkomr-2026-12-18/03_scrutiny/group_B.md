# Group B: Magnetic data, subtraction and the {100} test

### B-01: magnetic-to-nuclear area ratios

**Check.** Table S6 gives 1.54–1.62 % ({110}), 1.14–1.39 % ({111}), 1.86–2.05 % ({210}) and 7.50–8.48 % ({211}); the text rounds these to 1.6 %, 1.1–1.4 % and 1.9–2.1 %. The values are consistent with an independent estimate: for an ideal helix of 0.535 μB per Mn, standard scattering lengths (b_Mn = −3.73 fm, b_Si = 4.149 fm), the paper's x and B values and an Mn²⁺-like form factor give 1.4 %, 1.1 %, 1.9 % and 8.7 % (recomputed in this review, approximate to about 10 % because the form factor is not stated in the paper). The paper's own demand (percent-level cancellation, 0.1–0.2 % of the nuclear area) is correct for these ratios.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratios agree with Table S6 and with an independent structure-factor estimate.

### B-02: three datasets as independent tests

**Check.** H1 (May 2023), H2 (July 2025) and H3 (Oct 2025) are separate campaigns with their own base and 54 K patterns, nuclear refinements and calibrations (Table S1, S4A), analysed on native grids. They are independent in counting statistics, calibration and in time. They share the sample, the instrument, the 54 K reference temperature and the subtraction method, so a systematic of the method would be common to all three. The wording "independent tests of the magnetic intensity distribution" is fair for statistical and calibration scatter, and the paper does not use it for the absolute scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Independent in statistics and calibration; shared sample and subtraction method are not independent.

### B-03: no resolved satellites around {100}

**Claim (verbatim).** "Neither group is resolved above the local background within experimental sensitivity." (Sec. IV A, p. 5)

**Internal evidence.** The test uses the DMC base-minus-54 K pattern, which has about 50–60 times the HRPT count rate (S1C). The expected positions are 2θ ≈ 30.77° and 31.71° at λ = 2.45 Å (recomputed from k = 0.0147 and a = 4.55109 Å; the paper gives 30.8° and 31.7°), far from any nuclear peak (the nearest, {110}, is at 44.75°), so there is no overlapping nuclear scattering to subtract. A local weighted fit over 28–34.5° gives χ² = 0.960 for 52 bins and four parameters, areas I− = 12.7 ± 19.0 and I+ = 34.2 ± 19.1, sum 46.9 ± 28.3 (1.66σ above zero; Fig. S2). Fig. 3a (inset) shows points scattering about zero with σ ≈ 40–60 counts. I100/I110 = 0.0064(39) (B-04). The HRPT patterns H1–H3 keep the {100} bins in the fit with intensity fixed to zero (Sec. IV A), so they provide no independent test; H4 gives no {100} result either (S4C reports only {200}). The test therefore rests on one DMC difference pattern whose subtraction behaviour changes between campaigns (Fig. S3, S2).

**Literature.** None needed for the observation.

**Alternatives.** A true weak satellite below the sensitivity; a reference pattern that contains the same intensity (the 54 K pattern is above T_N, so a signal present only below T_N would not cancel); a base-versus-reference instrumental change that hides or creates a small intensity. The region is flat for ±1–3° around, so the baseline is well defined. The paper does not claim exact zero (C-07).

**Standard practice.** A null result needs a stated upper limit. The paper gives I100/I110 = 0.0064(39); the review adds a one-sided 95 % limit of 0.0128 (0.0064 + 1.645 × 0.0039). A repeat with a second DMC base/warm pair (Fig. S3 has several) would confirm it; this is optional.

**Strongest reading.** At the DMC sensitivity the sum of the two {100}±k areas is below about 1.3 % of the {110} area (95 %), with a 1.7σ positive central value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset; Fig. S2; Sec. IV A
- **Summary:** The first satellites are not resolved; the central value is 1.7σ above zero and the paper gives it.

### B-04: I100/I110 = 0.0064(39)

**Check.** Fig. S2 gives areas 12.7 ± 19.0 and 34.2 ± 19.1 (sum 46.9 ± 28.3, covariance included); 0.0064/0.0039 = 1.64σ and 46.9/28.3 = 1.66σ, so the two descriptions agree. "Consistent with zero" is correct at 1.6σ. The ratio is not an upper limit; the paper's own numbers allow 0.0128 at 95 %. The ratio's denominator, the complete {110} area of the DMC pattern, is not tabulated in the paper, so the ratio cannot be rebuilt from the supplied numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio and its significance are consistent with the Fig. S2 areas.

### B-05: the three HRPT amplitudes agree

**Check.** Table II gives 0.4410(56), 0.4426(57) and 0.4372(33) μB; the native values used for the average are 0.4410(56), 0.4426(59) and 0.4335(36). The χ² of the native values about their inverse-variance mean is 2.35 for 2 degrees of freedom (recomputed), p ≈ 0.3. They agree within the formal errors. The datasets share their systematic errors (sample, form factor, scale convention), so agreement says the statistical errors are about right; it does not test accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** χ² = 2.35 for 2 dof; statistical agreement only.

### B-06: consistent relative intensities across datasets

**Claim (verbatim).** "The independent diffraction datasets yield consistent relative intensities and modulation amplitudes." (Sec. VIII, p. 16)

**Internal evidence.** The amplitudes are consistent (B-05). The relative intensities are compared by eye in Figs. 5 and S4 and in Table S6, which gives the free-fit family areas as a percentage of the nuclear area but no uncertainties. Between H1 and H3 the {111} ratio changes from 1.39 to 1.14 %, a 20 % difference; {210} from 2.05 to 1.86 % (9 %); {211} from 7.92 to 8.48 to 7.50 % (up to 12 %); {110} varies by 5 %. For an ideal helix the family ratios should move together with m1k², which differs by at most 3 % between the datasets, so the free-fit family areas scatter more than the amplitude does. Without errors on the Table S6 ratios one cannot say whether this scatter is statistical.

**Literature.** None needed.

**Alternatives.** Counting noise in the free-fit areas (the {111} group in Fig. 3c has large error bars); a dataset-dependent subtraction residual.

**Standard practice.** A claim of consistency needs the quantity compared with its uncertainty (P-17, P-19, P-23).

**Strongest reading.** The amplitudes agree within formal errors. The group intensities are described as agreeing in Figs. 5 and S4 on visual inspection; the paper gives no measure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S6; Table II; Fig. S4
- **Would settle it:** Table S6 with propagated uncertainties for each family and dataset.
- **Summary:** Amplitudes agree; the relative-intensity consistency is unquantified and Table S6 ratios scatter by 5–20 %.

### B-07: propagation-vector components

**Claim (verbatim).** "0.01433(19), 0.01520(20) and 0.01467(12) for H1, H2 and H3, respectively, in reciprocal-lattice units." (Sec. IV A, p. 5)

**Internal evidence.** The values are fit results (Table II). H1 and H2 differ by 0.00087, with a combined formal error of 0.00028, i.e. 3.2σ; the χ² of the three values about their inverse-variance mean (0.01470) is 10.1 for 2 degrees of freedom (recomputed, p ≈ 0.006). The earlier H0 gives 0.01406(25) and H4 0.01465(23) (S4B, S4C); DMC gives 0.01510(10). The stated errors are formal and "conditional on the fixed nuclear-refinement parameters" (S4B). A period of a/(√3 k) is 183 Å for H1 and 173 Å for H2 (recomputed), spanning the previously quoted 180 Å.

**Literature.** [7] quotes a period of about 180 Å (cited in the paper); not opened (C-006).

**Alternatives.** Different sample states, small angular-calibration offsets between campaigns (the angles are calibrated separately), or a real change of the helix period with sample history.

**Standard practice.** An uncertainty that is too small for the spread between replicates should be enlarged (P-3, P-23).

**Strongest reading.** k = 0.0147 ± 0.0004 (the spread across campaigns), with the formal errors understating the real variation by a factor of about 2–3. k enters the profile fits and the amplitude only weakly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Sec. IV A
- **Would settle it:** the k values from a joint fit with a common k and separate angular zero-points, or a comparison with the DMC and H0 values on one angular calibration.
- **Summary:** The k values differ by 3σ between campaigns, so the formal errors are too small.

### B-08: "20 independent satellite groups"

**Check.** The 320 calculated reflection entries fall into 20 distinct powder positions (Sec. I), and 18 of them are fitted; two are the {100} groups fixed to zero (Sec. IV A). The count is right for the number of powder positions. "Independent" is loose wording: the two {100} groups are not fitted in HRPT and are constrained by one DMC test, several groups overlap in 2θ (the {110} satellites at 44.06°, 44.76° and 45.45° are not resolved, Fig. 3b), and the ideal model fixes their ratios. The conclusions do not rest on the number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 2; Sec. IV A, p. 5; Fig. 3b
- **Would settle it:** state "20 powder positions, of which 18 are fitted".
- **Summary:** 20 powder positions exist; "independent" overstates it as 2 are fixed and several overlap.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
