# Group E: Moments, equivalence of the one-arm and four-arm models, departures

### E-01: Moment of 0.535(3) μB per Mn

**Claim (verbatim).** "In the ideal single-arm model with MSSG R3.1′ (0, 0, g)ts, the moment has constant magnitude 0.535(3) µB per Mn." (Abstract; Sec. IV C; Sec. VIII)

**Internal evidence.** The number is the inverse-variance mean of three HRPT amplitudes, m1k = 0.4371(27) μB (S6B), converted by √(3/2). Recomputed from the SM values 0.4410(56), 0.4426(59), 0.4335(36): weights 3.19, 2.87 and 7.72 × 10⁴ give a mean of 0.43713 and a standard error of 0.00269; times √1.5 = 1.2247 this is 0.5354(33) μB. The result agrees with the abstract. Using the Table II amplitudes instead (0.4372(33) for H3, from the restricted fit) gives 0.4391(25) and 0.5378(31) μB; the abstract uses the S6B values. H4 gives 0.533(8) μB, consistent. The paper states that the quoted errors are "conditional statistical errors, excluding nuclear-scale, profile-calibration and subtraction uncertainties" (S6B). I made an independent estimate of the magnitude. A circular helix of moment M gives satellites at G ± k with amplitude M/2 per site, polarization factor ⟨1 + (Q̂·k̂)²⟩ = 4/3 for the {110} family, and the Mn structure factors at the refined positions. Using the neutron lengths b_Mn = −3.73 fm and b_Si = 4.149 fm, p = 0.2695 × 10⁻¹² cm per μB, a Mn²⁺ form factor (f = 0.77, 0.68, 0.54, 0.49 at Q = 1.95, 2.39, 3.09, 3.38 Å⁻¹) and the area ratios of Table S6 (1.60, 1.27, 1.95, 8.1 %; the {111} and {211} figures are means), I find M = 0.57, 0.58, 0.55 and 0.52 μB for {110}, {111}, {210} and {211}. The paper's 0.535 μB is within this scatter (about ±10 %, mostly from the unknown form factor), so the refinement is a faithful result of the area ratios. Three problems remain with the claim as written. (i) The ±0.003 μB (0.6 %) is a counting error on three HRPT datasets with fixed profile, scale and k; the DMC amplitude, 0.4729(56), corresponds to M = 0.579 μB, 8 % higher (A-05), and the form factor (not stated in the paper) changes the value by several per cent. (ii) The paper notes in Sec. I that the earlier moment, about 0.4 μB per Mn, "came from magnetization". The opened muSR study [11] (C-001) reports m = 0.4 μB per Mn from earlier work and a fitted 0.385(1) μB. The new value is 34–39 % larger than these, a factor of about 1.8 in intensity, and no comparison or explanation is given anywhere in the paper. (iii) The conversion to a "moment" depends on the normalization of FullProf's magnetic scale for an incommensurate helix, which is not stated.

**Literature.** [7] (C-005), to which the paper attributes the 0.4 μB (Sec. I, p. 1), was not opened. [11] (C-001) was opened: it quotes "m = 0.4 µB per Mn atom" (citing a 1966 magnetization study) and fits 0.385(1) μB in its muSR analysis, which it describes as compatible with neutron diffraction.

**Alternatives.** A larger apparent moment can come from the choice of form factor (itinerant MnSi has spin density that is less localized than a Mn²⁺ ion, which changes f(Q)), from the nuclear normalisation (Mn occupancy 0.965(14), impurity phases, grain statistics), or from a real difference between the magnetization-derived moment and the neutron-visible Fourier amplitude. The paper tests none of these.

**Standard practice.** P-24, P-25, P-15: compare with independent determinations of the same moment and give an uncertainty that includes the dominant systematic.

**Strongest reading.** The satellite-to-nuclear intensity ratios correspond to a constant-magnitude circular helix of 0.535 μB per Mn under FullProf's normalisation and an unstated form factor, with a counting uncertainty of 0.003 μB on the HRPT data and an instrument-to-instrument spread of at least 0.04 μB; this is about 35 % above the earlier 0.4 μB, which the paper leaves unexplained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6B; Table II; Sec. I p. 1; C-001
- **Would settle it:** the moment recomputed with a stated form factor and with the systematic spread between HRPT and DMC included, set beside the bulk magnetization and the muSR value for the same sample.
- **Summary:** The value follows from the intensities (my check gives 0.52–0.58 μB), but ±0.003 μB is statistical only, DMC is 8 % higher, and the value is 35 % above the earlier 0.4 μB.

### E-02: The three HRPT amplitudes agree

**Check.** Recomputed from Table II: the weighted mean of 0.4410(56), 0.4426(57), 0.4372(33) is 0.4391(25); the deviations are 0.3σ, 0.6σ and −0.6σ, so χ² = 0.82 for 2 degrees of freedom. They agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three amplitudes agree (χ² = 0.82 for 2 degrees of freedom).

### E-03: Identical powder profiles for the one-arm and four-arm models

**Claim (verbatim).** "Their identical powder profiles prevent the present measurements from distinguishing them." (Abstract)

**Internal evidence.** S6B argues that intensities of different arms add, cross terms average to zero in an incommensurate structure, and m4k = m1k/2 gives the same mean-square moment. I checked the equivalence numerically. First, Eq. 6 equals the sum of four ideal helices with the sign pattern of Eqs. S21–S23 to 4 × 10⁻¹⁵ for random points and two values of α0. Second, over the unit cell of the field the mean of |m|² is 5.99 (the paper has 6), so ⟨|M|²⟩ = 6 m4k², and the maximum of |m| is 3.999 (the paper's bound is 4). Third, a counting argument: at G ± k_i the intensity of four equal domains of a single-arm structure with amplitude m1k is m1k² times the mean over arms of the geometric factor, and that of the four-arm structure is 4 m4k² times the same mean; they are equal for m4k = m1k/2. The identity of the profiles holds only for the first harmonic and the ideal-helix amplitudes; the paper says this.

**Literature.** None needed.

**Alternatives.** Polarised neutrons or single-crystal data at a resolved satellite would distinguish the two only through relative phases (Sec. I), as the paper says.

**Standard practice.** Standard for powder data of multi-k structures; it is the same limitation as in the MnGe paper [C-002].

**Strongest reading.** As stated: the powder data cannot separate the two models.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S6B; Eq. 6; C-002
- **Summary:** I reproduced the mean-square moment, the maximum and the field identity numerically; the equivalence follows from the powder average.

### E-04: Four-arm moments from zero to 0.874(5) μB

**Check.** With the numerical check of E-03: max |M| = 4 m4k = 2 m1k = 2 × 0.4371 = 0.8742 μB with σ = 2 × 0.0027 = 0.0054, so "0.874(5)"; the rms is √6 m4k = 0.5353 μB. The sentence follows from E-01 and is stated for the illustrated phase; the zero minimum and the maximum are attained in the continuum limit (S6B). The same statistical-only caveat as in E-01 applies to the digits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic and the model values reproduce; the uncertainty carries the E-01 caveat.

### E-05: Exploratory fits suggest unequal amplitudes

**Check.** Table S8: the matched seven-variable H2 solution has phases Δφ = −10.4 ± 13.6°, −66.7 ± 8.8° and 51.3 ± 9.7° against the ideal 0, −60, +60 (each within 1σ), and amplitudes 0.515(32), 0.367(38), 0.546(54), 0.377(58) μB. A χ² of the four amplitudes about their mean, 0.45, is about 14 for 3 degrees of freedom (my estimate, ignoring correlations), so "unequal" is suggested at roughly the 3σ level. The paper says this "suggests" departures and calls them non-robust (E-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Phases are near ideal, amplitudes differ at about 3σ in one solution; the wording is hedged.

### E-06: No robust distortion of the ideal helix

**Check.** S7: 32 random starts converge to two minima (18 and 14 runs) with χ² = 1.1693 and 1.1701 and nearly identical profiles; FullProf from the same starts recovers both. The paper concludes that this "does not establish a unique nonideal magnetic structure". The ideal χ² is 1.1785. The improvement is 0.0092 × 1692 = 15.6 in S for six extra parameters (about 2.7σ by the χ² mean and sd, my estimate), which is not large given systematics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two near-degenerate minima and a small improvement: no unique distortion is established.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
