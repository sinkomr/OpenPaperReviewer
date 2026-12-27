# Group C: Satellite extinction and the ideal helix

### C-01: The {100} satellites are not seen

**Claim (verbatim).** "a local weighted fit gives I100 /I110 = 0.0064(39), consistent with zero." (Sec. IV A, p. 5)

**Internal evidence.** The DMC base-minus-54 K data in the inset of Fig. 3a show scatter about zero with no peak at the two marked positions. Fig. S2 gives the fitted areas I− = 12.7 ± 19.0 and I+ = 34.2 ± 19.1 (counts × degrees, normalised), with sum 46.9 ± 28.3, "1.66σ above zero", and χ² = 0.960 for 52 bins with four parameters. Recomputed: 46.9/28.3 = 1.66; 0.0064/0.0039 = 1.64, consistent. The 2σ upper limit is I100 ≲ (0.0064 + 2 × 0.0039) = 0.014 times I110. The region has no nuclear Bragg peak because the (h00) reflections with h odd are forbidden in P2₁3 by the 2₁ screw axes, so the measurement is not exposed to the subtraction residuals that limit the other groups. The measurement is shown as a plot and as an area with errors, not only asserted. The paper's text says the HRPT data also include the {100} bins; the HRPT free fits set these two groups to zero rather than fit them, so the HRPT data do not give an independent number.

**Literature.** None needed; this is the paper's own measurement.

**Alternatives.** A real but weak signal below 1.4 % of I110 is not excluded (the paper says so, C-06). A background error at 31° could hide or mimic a signal; the fit includes a linear background correction.

**Standard practice.** An absence is reported as an upper limit; this is done (P-3).

**Strongest reading.** The paper's reading is correct: the first satellites near {100} are not detected, with an upper limit of about 1.4 % of the {110} satellite area at 2σ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset; Fig. S2; S2
- **Summary:** The {100} satellites are absent to 1.4 % of {110} (2σ), in a region free of nuclear peaks.

### C-02: Exclusion of mLD1

**Check.** The symmetry argument (S5B) is straightforward: for the character +1 of the threefold rotation at Q = k1, the structure factor is invariant and so parallel to [111]; the part perpendicular to Q then vanishes. The observation that small-angle magnetic satellites exist rests on [7] and [9] (not opened, C-005, C-007); that SANS spots near the origin occur in zero-field MnSi is widely known, but I did not read it in a source in this run. The fit comparison is a DMC result only (χ² = 23.78 for seven free parameters against 15.99 for the one-parameter mLD2 ideal helix); DMC fits are poor for all models (free-intensity χ² 8.29), so the comparison is weak by itself, and no HRPT comparison is given. The two arguments are independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S5B; Table II; C-005; C-007
- **Summary:** A symmetry argument supported by a weaker DMC fit comparison; the SANS premise is not opened.

### C-03: Extinction dictates a transverse circular helix

**Claim (verbatim).** "Simultaneous extinction of the two satellite groups around {100} dictates a transverse circular-helix model." (Abstract; Sec. IV C, p. 9)

**Internal evidence.** The derivation is in S6A: with the Mn sublattice amplitudes Z0…Z3 of Eq. 3, the two extinction conditions form a complex linear system of rank three with a one-dimensional null space (Eq. S13): all |Z_j| equal and phases (0, −1/6, +1/6). I checked the structure-factor property that makes this work: for G = (100) the four Mn positions give phases a, −a, b, −b (b = a*), so the unit-weight sum vanishes for any x, and any state in which all four sublattices carry the same transverse circular modulation has zero intensity at {100} ± k. "Dictates" is valid within the model class of Eq. 3 (a first-harmonic, single-irrep mLD2 family with eight parameters) and for exact zero intensity. The data do not show exact zero: I100/I110 = 0.0064(39), 1.6σ above zero (C-01). The general seven-parameter fit (S7, Table S8) has unequal amplitudes (0.515(32), 0.367(38), 0.546(54), 0.377(58) μB), phases within about 1σ of ideal and the {100} intensities left free; because the null space is one-dimensional, unequal amplitudes give nonzero {100} intensity, but the paper does not state how large, so the DMC limit is not turned into a bound on departures (this is the content of H-02). Its χ² is 1.1693 against 1.1785 for the ideal helix on H2. Other irreps, higher harmonics and domain effects are outside the family.

**Literature.** None needed; I could follow the derivation. I could not run ISODISTORT.

**Alternatives.** Departures at the 10–25 % level in amplitudes with {100} below the DMC limit; other irreps or harmonics.

**Strongest reading.** Within the eight-parameter mLD2 family, exact extinction of both {100} groups selects the ideal transverse circular helix, and the measured limit makes it the natural description.

**Phase 7 defence check.** Phase 3 rated this Partially Supported, Major, because the abstract states "dictates" without the scope. The authors' reply is in the paper: Sec. IV C (p. 9) says "Within the model of Sec. IV B, simultaneous extinction of both groups selects an ideal transverse circular helix" and "The measurements are consistent with the exact extinction predicted by the ideal helix, but cannot exclude small departures that produce intensities below our detection limit"; S6A ends "Finite experimental sensitivity defines a bound about this ideal limit, not a proof of exact zero intensity"; Sec. IV D (p. 12) repeats that a finite upper limit on {100} does not exclude a small deviation. The abstract's next sentence says the suppression and the fits "support this ideal limit", not that the helix is proved. The scope is stated by the paper and the conclusions do not ignore it, so the finding is at most Minor; a headline claim cannot carry Minor, and the claim as worded is a correct conditional, so the verdict is Supported. The missing translation of the limit into a bound on departures is recorded under H-02 (Minor).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6A, Eq. 4, Eq. S13; Sec. IV C p. 9; Table S8; Fig. S2
- **Would settle it:** the predicted {100}/{110} intensity ratio of the best general seven-parameter solution set against the measured 0.0064(39).
- **Summary:** The derivation holds within the eight-parameter family for exact extinction; the paper states the scope and the detection limit itself.

### C-04: The ideal limit is supported by the 18 free intensities

**Claim (verbatim).** "This suppression and refinements of 18 separately varied satellite-group intensities support this ideal limit with only one adjustable magnetic amplitude." (Abstract)

**Internal evidence.** Table II: weighted χ² (ideal, free) is 1.0685/1.0547 (H1), 1.1343/1.1017 (H2), 1.0683/1.0258 (H3), 1.1423/1.1179 (H4, S5), at 5 and 22 nominal parameters. I recomputed from the S values of Table S5 the excess of the ideal fit over the free fit: ΔS = 41.2 (H1), 74.0 (H2), 81.8 (H3, 20–96°) and 60.3 (H4), for 17 extra parameters. That is 2.3 %, 3.9 %, 5.1 % and 3.1 % of S. In a null model where the ideal helix is true and the errors are right, ΔS/χ²_free would be about χ² with 17 degrees of freedom (mean 17, sd 5.8); the values are 39, 67, 80 and 54, i.e. about 4σ, 9σ, 11σ and 6σ above the mean (my estimate from the χ² mean and sd). The ideal helix is therefore formally disfavoured against free intensities in every dataset. The paper does not give this test; it says the χ² values "approach" each other (C-05), and in Fig. 3b the ideal curve lies below the free curve at the {110} maxima by about 10 % (read from the plot, ±0.05 in units of the nuclear scale). The free fit has structured residuals itself (S2 for DMC, derivative-like residuals at the strong groups in Fig. 3a), which the paper attributes to imperfect nuclear cancellation. Because χ² ≈ 1.03–1.14 for the free fit, such systematics are at most a few per cent of S, the same size as ΔS, so the data cannot say whether the 2–5 % excess is magnetic or subtraction.

**Literature.** None needed.

**Alternatives.** The 18-group fit gives the best attainable fit under the adopted subtraction; the ideal helix differs from it by an amount comparable to the subtraction systematics. Other models (for example the general seven-parameter one) fit about as well.

**Standard practice.** P-31: a stated criterion for the model comparison. The paper reports the χ² values and the S5 residual sums, from which the comparison can be made, but it gives no test or systematic-error allowance.

**Strongest reading.** The ideal one-amplitude helix reproduces all satellite groups to within a residual that is 2–5 % of the total, comparable to the subtraction systematics. The data are consistent with the ideal limit and support it as a description; they do not rule out the small departures the free fit hints at.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II; Table S5; Fig. 3; Fig. 5; S2
- **Summary:** A one-amplitude model gives χ² within 2–5 % of the free fit in four datasets; the difference is formally significant but at the subtraction-systematics level.

### C-05: Reported χ² values approach each other

**Check.** Recomputed from S and N in Table S5: H1 1810.00/(1699 − 5) = 1.0685 and 1768.77/(1699 − 22) = 1.0547; H3 (N = 1519) 1617.44/1514 = 1.0683 and 1535.62/1497 = 1.0258. These agree with Table II. The word "approach" is accurate for χ² but hides the ΔS discussed in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The reported values are reproduced from Table S5.

### C-06: Consistent with exact extinction, small departures not excluded

**Check.** The statement is correct and is the paper's own limitation; it agrees with C-01 (upper limit 1.4 % of I110) and S6A ("Finite experimental sensitivity defines a bound about this ideal limit, not a proof of exact zero intensity").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated limitation is what C-01 shows.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
