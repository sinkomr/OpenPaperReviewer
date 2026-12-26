# Group B: Rietveld refinement and symmetry test

### B-01: Phase purity

**Check.** Fig. 1 shows no unexplained peaks at the plotted scale; no detection limit is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Summary:** No unindexed peaks are visible at the plotted scale.

### B-02: Quality of the trigonal fit

**Claim (verbatim).** "The trigonal structural model provides an optimal fitting of the experimental data (Figure 1, on the left)." (§3.1, p. 4)

**Internal evidence.** Fig. 1 shows a close fit with small residuals at the strongest peaks; Table 1 gives Bragg R = 2.28 %, Rf = 1.34 %. The text on p. 5 gives Bragg R = 1.74 %, Rf = 1.04 % for the same model without anisotropic broadening. A model with extra strain parameters contains the model without them, so at convergence the profile fit cannot be worse. Bragg R and Rf are derived quantities and need not be monotonic, but a change of this size (2.28/1.74 = 1.31) is not explained and may indicate that the two runs differ in something else or that one did not converge.

**Literature.** Rietveld error indices are not interchangeable and Rwp, the expected R and difference plots are what judge a profile fit [C-013].

**Alternatives.** Transposed numbers, different background or profile functions (the text says 'a conventional pseudo-Voigt' was used without broadening, whereas Methods give Thompson-Cox-Hastings), or non-convergence. The paper does not say.

**Standard practice.** Rp, Rwp, Rexp or χ², and the refined strain parameters with uncertainties, for every model compared (P-22). None are given.

**Strongest reading.** R-3c reproduces the pattern well by eye and with low Bragg R.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Table 1, §3.1 p. 5; C-013
- **Would settle it:** Rwp, χ² and all refined parameters for the four refinements (both models, with and without anisotropic strain), with one common profile function.
- **Summary:** The fit looks good, but no profile R factor or χ² is given and removing the anisotropic broadening improves the quoted R factors.

### B-03: False minimum with all strain terms

**Check.** Fig. 2 shows misfit of order the peak height at Q ≈ 2.32 and 2.49 Å⁻¹. Because the larger model contains the smaller, this is a failure of the optimisation and says nothing about the structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows gross misfit at the two strongest peaks.

### B-04: Agreement with ref. 4 parameters

**Claim (verbatim).** "The structural parameters obtained using the monoclinic structural model are in very good agreement with those reported by Fabrykiewicz et al. [4]." (§3.1, p. 4)

**Internal evidence.** No ref. 4 values are printed.

**Literature.** Only the abstract of ref. 4 could be read [C-002]; the publisher's site refused the automated download.

**Alternatives.** Not applicable.

**Standard practice.** Print the compared values side by side.

**Strongest reading.** The authors report agreement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A side-by-side table of the two monoclinic structures.
- **Summary:** Ref. 4's values are not reproduced in the paper and its full text was not reached.

### B-05: Convergence without anisotropic broadening

**Claim (verbatim).** "Remarkably, the trigonal model converges successfully and provides a satisfactory fit to the experimental data (Bragg R-factor = 1.74%; Rf-factor = 1.04%), whereas, conversely, the monoclinic model fails to converge under the same conditions." (§3.1, p. 5)

**Internal evidence.** Two R factors are quoted; no plot or parameter table.

**Literature.** Not applicable.

**Alternatives.** Non-convergence can follow from starting values or from correlated parameters in the oblique cell (see B-15).

**Standard practice.** Show the fit and say how convergence was attempted.

**Strongest reading.** The authors could not converge the monoclinic run.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1 p. 5
- **Would settle it:** The refinement files for both runs.
- **Summary:** No pattern, residuals or parameters are shown for either run.

### B-06: What non-convergence shows

**Claim (verbatim).** "This result further supports the trigonal structural model and provides no evidence that the observed anisotropic line broadening originates from a monoclinic distortion." (§3.1, p. 5)

**Internal evidence.** The inference rests on one model converging and the other not. C2/c contains R-3c as a special case, so a monoclinic run started at the trigonal-equivalent values has a solution at least as good as the trigonal one.

**Literature.** None needed: logic of nested models.

**Alternatives.** Starting values, parameter correlation (β = 162.4° setting, B-15), or removing the broadening model that absorbs the line widths.

**Standard practice.** Converge both, for example by damping, by symmetry-mode parameters starting at zero amplitude, or by a better-conditioned cell setting (P-10).

**Strongest reading.** Without a broadening model the monoclinic refinement was numerically unstable in the authors' setup.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.1 p. 5
- **Would settle it:** A converged C2/c refinement parametrised by symmetry modes, with and without strain broadening.
- **Summary:** A failed optimisation of a model that contains the trigonal one is not evidence about the structure.

### B-07: Size of the Γ3+ distortion

**Claim (verbatim).** "After Rietveld refinement, the global amplitude of the symmetry-breaking Γ3+ mode is found to be very small, 0.0281(7) (Å), with the largest atomic displacements involving the O atoms (Figure 3). This suggests that the deviation from trigonal symmetry is minimal, if present." (§3.1, p. 5–6)

**Internal evidence.** Recomputed from Table 1: the nearest trigonal-equivalent sites differ by 0.002 Å (Fe), 0.008 Å (O1) and 0.013 Å (O2); the root-sum-square over the primitive cell is 0.0288 Å, in agreement with 0.0281 Å. 0.0281/0.0007 = 40.

**Literature.** Ref. 3 reports lattice-constant differences of order 1e-4 [C-001]; the metric in Table 1 differs from trigonal by the same order (about 1.5e-4).

**Alternatives.** The uncertainty may be badly underestimated (Rietveld e.s.d.s ignore correlation and systematic error, and Table 3 shows strong correlations), or the O shifts absorb intensity effects of anisotropic broadening. Neither is tested.

**Standard practice.** State whether a fitted distortion differs from zero once realistic uncertainties are used (P-3, P-4).

**Strongest reading.** The fitted distortion is small; its significance is undetermined. The paper's own hedge ('if present', §3.1 p. 6) and its call to assess the improvement critically (p. 6) leave that open, so what is missing is an uncertainty caveat; the stronger 'no evidence' wording is judged in D-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 6
- **Would settle it:** Uncertainty on the mode amplitude from resampling or multiple starting points and data sets.
- **Summary:** The amplitude is small and reproducible from Table 1, but as quoted it is 40 standard uncertainties from zero, which the text does not address.

### B-08: No splitting or forbidden reflections

**Claim (verbatim).** "None of these features can be observed in our synchrotron high-resolution XRPD data or in the difference curve obtained after Rietveld refinement using the trigonal structural model." (§4, p. 8)

**Internal evidence.** Fig. 1 plots the whole pattern; no peak is enlarged enough to judge widths at the 0.001° level.

**Calculation.** Back-transforming the Table 1 C2/c cell to hexagonal axes gives two edges of 5.0357 Å and one of 5.0363 Å, c = 13.7489 Å, γ = 119.99°. Over all reflections to Q = 7 Å⁻¹ the d-spacing spread within a trigonal-equivalent set is at most 1.9 × 10⁻⁴, that is Δ2θ = 2 tanθ Δd/d ≤ 0.0043° at λ = 0.35465 Å, and 0.0006° to 0.0021° for the strong low-angle peaks (012, 104, 110, 113, 024, 116). The paper states no FWHM or instrumental width, so whether this is resolvable cannot be read from it; it would more likely appear as broadening than as splitting.

**Literature.** Ref. 4 reports broadening, not visible splitting [C-002].

**Alternatives.** Splitting hidden under sample broadening.

**Standard practice.** A sensitivity statement: peak widths, the smallest detectable splitting, and the calculated forbidden intensity against the noise (P-6).

**Strongest reading.** Any monoclinic distortion is below what visual inspection of this pattern detects. The observation is as stated, and the paper itself says the 1̄11 reflection could not be identified and that a demonstration therefore has to come from refinement (§4 p. 8), so the missing detection limit is a caveat here; the conclusions drawn from it are judged in D-06 and D-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4 p. 8, Table 1; C-002
- **Would settle it:** Enlarged high-multiplicity peaks with both model profiles, and the measured FWHM against 2θ.
- **Summary:** None is visible, but the splitting expected from the paper's own cell is only about 0.004° at most, and no peak widths or detection limit are given.

### B-09: No unexplained intensities

**Claim (verbatim).** "Moreover, no significant intensity mismatches are detected that cannot be accounted for by the trigonal model." (§4, p. 8)

**Internal evidence.** Fig. 1 residuals are small. Table 1 shows that C2/c lowers Rf from 1.34 % to 1.07 % and Bragg R from 2.28 % to 2.19 %.

**Literature.** Not applicable.

**Alternatives.** The improvement may be from the extra parameters.

**Standard practice.** Quantify with profile residuals (P-22).

**Strongest reading.** No mismatch visible by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Difference curves for both models on a common, enlarged scale.
- **Summary:** No large mismatch is visible, but Rf falls from 1.34 to 1.07 % in C2/c.

### B-10: Hamilton critical value

**Claim (verbatim).** "The Bragg R-factor ratio results R = 1.041, significantly lower than the critical value (i.e. ~ 1.074) expected for the addition of 9 parameters at the 95% confidence level." (§4, p. 9)

**Internal evidence / calculation.** Hamilton's ratio is R_crit = sqrt(1 + b/(n−m)·F(b, n−m, α)).
- b = 9, n−m = 161: F(0.95) = 1.938 gives sqrt(1 + 9×1.938/161) = 1.053. F(0.995) = 2.759 gives 1.0744, which is the printed number.
- Parameter count: trigonal = 2 cell + 2 coordinates + 4 Stephens terms (S400, S004, S112, S211; §1) = 8, not 7. Monoclinic = 4 cell + 7 coordinates (§3.2) + 4 free Stephens terms (S400, S040, S220, S121; nine less the five fixed) = 15, not 16. Then b = 7, n−m = 162, F(0.95) = 2.067, R_crit = 1.044.
- Observed 2.28/2.19 = 1.041.

**Literature.** Ref. 20 is the source of the test [C-004]; its tables were not opened, so the values above are computed from the F distribution.

**Alternatives.** Other parameters counted by the authors (not listed) could change b by one or two; no choice makes 1.074 the 5 % value for b = 9.

**Standard practice.** Quote the level that the number belongs to (P-23).

**Strongest reading.** On Bragg R the observed ratio is below the 5 % threshold, by a margin of 0.003. Correcting the threshold or the counts therefore does not by itself reverse the outcome stated in §4 p. 9 (1.041 is below both 1.053 and 1.044); the faults that do are judged in B-11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4 p. 9
- **Would settle it:** The list of parameters counted and the F value used.
- **Summary:** 1.074 is the value for the 0.5 % level; at 5 % it is 1.053, and with the parameter counts the text describes (dimension 7) it is 1.044.

### B-11: Significance of the monoclinic improvement

**Claim (verbatim).** "the Hamilton R-factor ratio test indicates that the monoclinic model does not provide a statistically significant improvement over the trigonal model. Therefore, the trigonal hypothesis cannot be rejected" (§4, p. 9; §5)

**Internal evidence.** Table 1 prints two agreement factors. Bragg R gives 1.041 (threshold 1.044 for b = 7, 1.053 for b = 9; B-10). Rf gives 1.34/1.07 = 1.25, which exceeds even the 0.5 % threshold (1.06 to 1.07). The paper gives a reason for preferring Bragg R to Rp and Rwp (integrated intensities, §4 p. 9) but not for leaving out Rf, which rests on integrated intensities too. Against the trigonal run without strain broadening (1.74 %, 1.04 %), C2/c is worse on both. The verdict of the test therefore depends on which of the paper's numbers is used.

**Literature.** Hamilton's test is formulated for a weighted R factor and for a restricted model that is a linear constraint of the general one [C-004, not opened; recalled]. Here the monoclinic model has S004, S202, S022, S301, S103 fixed at zero while the trigonal model refines S004 and S112, so the trigonal model is not a special case of it.

**Alternatives.** Bragg R and Rf from a Rietveld fit use intensities partitioned with the model's own profile, so neither is a sound input; reflections in a powder pattern also overlap. This removes support for significance in either direction.

**Standard practice.** Weighted profile residuals or a likelihood-based criterion on the same data points, between nested, converged models (P-23).

**Strongest reading.** The paper has not shown that the monoclinic model is significantly better, and has not shown that it is not.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1, §4 p. 9
- **Would settle it:** Rwp and χ² for nested, converged R-3c and C2/c refinements sharing one broadening description, or a single-crystal or higher-resolution test.
- **Summary:** The test was run on one R factor only; the other, Rf, gives a ratio of 1.25 against a threshold near 1.04, and the models compared are not nested.

### B-12: Pseudosymmetry check

**Check.** Table 1 gives a = 5.0358(1) Å, c = 13.7490(1) Å; the quoted Pseudo values are 5.0356 and 13.7489. A back-transformation of the Table 1 cell gives in-plane edges of 5.0357, 5.0357 and 5.0363 Å. 'Close' is supported, 'exactly the same' is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Wording.
- **Summary:** The values agree closely but a differs by two standard uncertainties (5.0356 vs 5.0358), not exactly.

### B-13: Lattice parameters linked

**Claim (verbatim).** "Therefore, the refinement cannot independently determine a, c and β, as these parameters are geometrically linked." (§4, p. 10)

**Internal evidence.** Table 1 gives all four parameters with uncertainties of 0.0001 Å and 0.001°. Table 3 correlations are 74 % (a–c), 74 % (a–β), 93 % (c–β).

**Literature.** Not needed.

**Alternatives.** The correlations come from the pseudosymmetry and from the oblique cell (β = 162.4°), where a and c are nearly antiparallel.

**Standard practice.** Re-refine in a better-conditioned setting before drawing the conclusion (P-10).

**Strongest reading.** The three parameters are strongly correlated in this setting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Table 3
- **Would settle it:** The correlation matrix in a setting with β near 90°.
- **Summary:** A C-centred monoclinic lattice has four independent cell parameters; correlation of 74 to 93 % is not a geometric link.

### B-14: Fe x–z correlation

**Claim (verbatim).** "the correlation between the coordinates x and z of Fe is 100%; Fe is located at the 8f Wyckoff site (site symmetry: 1), meaning it has no symmetry constraints. The observed correlation indicates over-parametrization in the refinement, with x and z which are not independent." (§4, p. 10)

**Internal evidence.** Table 3 reports 100 %; the same argument is applied to O(2) (87 %).

**Calculation.** For position information isotropic in Cartesian space, the covariance of fractional coordinates is proportional to the inverse metric, so corr(x,z) = cos β* = −cos β. For β = 162.402° this is 0.95. The same lattice described with a' = a + c, c' = 2a + c (same volume, |a'| = 5.43 Å, |c'| = 7.40 Å, β' = 95.9°, I-centred) gives 0.10. Real powder information is anisotropic, so the numbers are indicative.

**Alternatives.** The remaining gap between 0.95 and 1.00 may reflect the pseudosymmetry itself (the x and z of Fe are tied in R-3c).

**Standard practice.** Choose the conventional cell with β nearest 90°, or refine symmetry-mode amplitudes, before reading correlations as over-parametrisation (P-10).

**Strongest reading.** The fractional x and z of Fe are not separately determined in this setting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Table 3
- **Would settle it:** The same refinement in the I-centred setting, or in symmetry modes, with its correlation matrix.
- **Summary:** A large x–z correlation follows from the chosen cell with β = 162.4° alone, so it does not show that the monoclinic structure has too many parameters.

### B-15: Strain model over-parameterized

**Claim (verbatim).** "anisotropic strain model used for the refinement of the monoclinic model is over-parameterized, that is the structural model contains significantly more free parameters than necessary, leading to unnecessary correlations and a less stable solution." (§4, p. 10)

**Internal evidence.** Fig. 2 and Table 3 (S220–S121 96 %).

**Literature.** Not needed.

**Alternatives.** Conditioning of the oblique setting, in which [00l] terms of the hexagonal cell map onto mixed monoclinic terms.

**Standard practice.** Test stability in another setting.

**Strongest reading.** The monoclinic strain fit is ill-conditioned as set up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3
- **Would settle it:** Strain refinement in the β near 90° setting.
- **Summary:** The full strain model is unstable and two remaining terms correlate at 96 %, which shows poor conditioning, not that fewer monoclinic terms are physical.

### B-16: Trigonal correlations

**Check.** Table 3 lists one R-3c pair at 75 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** Table 3 lists only this pair for R-3c.

## Group B summary

- Verdicts: 3 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06, B-08, B-11, B-14
- Registry changes made in this phase: none
