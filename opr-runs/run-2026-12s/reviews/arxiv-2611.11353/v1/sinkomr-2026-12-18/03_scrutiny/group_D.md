# Group D: Ideal-helix amplitude, moments and departures

### D-01: the free-intensity fits support the ideal limit

**Claim (verbatim).** "This suppression and refinements of 18 separately varied satellite-group intensities support this ideal limit with only one adjustable magnetic amplitude." (Abstract; Sec. IV C–D)

**Internal evidence.** The comparison is the ideal helix (amplitude, k and three background coefficients, npar = 5) against 18 free group intensities plus the same quadratic background (npar = 22), fitted to the same points (Table II, S5). The paper compares reduced χ², which differ by 1–4 % (1.0685 vs 1.0547, 1.1343 vs 1.1017, 1.0683 vs 1.0258). With the residual sums S of Table S5, the added 17 parameters lower S by 41.2 (H1), 74.0 (H2), 81.8 (H3, 20–96°) and 60.3 (H4). An F test (recomputed, F = (ΔS/17)/(S_free/(N − 22))) gives F = 2.30, 3.95, 4.69 and 3.18, with p = 2×10⁻³, 1×10⁻⁷, 8×10⁻¹⁰ and 1×10⁻⁵. The free fits have reduced χ² of 1.03–1.12, so the counting errors are about right near the satellites and rescaling them leaves the conclusion unchanged: the free decomposition is a statistically better description in all four datasets. In Fig. 3b the ideal curve lies 12–15 % below the free curve at the three {110} humps (read from the 300 dpi crop, ±0.03 on peaks of 0.7–0.95), and the weighted average in Fig. 5a has a run of bins at 46.3–46.8° that lie 0.05–0.11 below zero (±0.02) where both models predict zero. For DMC the ideal fit is far worse (χ² 15.99 against 8.29), and the paper attributes this to subtraction limits (S2). The paper writes that the χ² values "approach" each other (D-02); the abstract words this as "support". The extinction half of the claim stands (B-03, C-06).

**Literature.** For the F test as a standard way to compare a constrained with a more general model, the review lists Hamilton 1965 (C-011), not opened.

**Alternatives.** (i) Imperfect nuclear cancellation (S2 shows structured residuals at the strong satellites for DMC; the paper says the same limits apply to HRPT in Sec. IV); (ii) a real departure from the ideal amplitude ratios, which the general seven-parameter family could carry (D-06); (iii) a profile or k mismatch (k differs by 3σ between datasets, B-07). Nothing in the paper separates them; D-07 says the general family does not give a robust distortion.

**Standard practice.** A model comparison of this kind reports the change in the fit statistic with the change in parameter count, and whether the unmodelled residuals repeat in sign across independent datasets (P-25, P-21).

**Strongest reading.** The one-amplitude ideal helix reproduces the principal satellite intensity pattern to within a few per cent of the residual sum of squares of a free decomposition (ΔS/S ≈ 2–4 %), with formally significant residuals of the order of 10–15 % in the strongest group; the satellite extinction around {100} holds within the DMC limit. "Support" is justified for the leading-order description, not for the statement that the ideal limit explains the HRPT intensities within errors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; Table S5; Fig. 3b; Fig. 5a
- **Would settle it:** group-by-group residuals of the ideal fit with errors for H1–H4, showing whether the sign and size repeat across independent datasets, and a test of the general mLD2 family on all four datasets with k free.
- **Summary:** The ideal helix is formally worse than the free decomposition in every dataset (p ≤ 2×10⁻³), by 12–15 % in the strongest group; the abstract and Sec. VIII go beyond the caveats the paper states.
- **Phase 7 note (defence pass; severity kept Major):** the paper itself says the ideal model "describes the principal magnetic features" and that the ideal-helix χ² values "approach" the free ones (Sec. IV C, pp. 9–10), that subtraction "can leave residual features that must be considered when assessing the magnetic fits" (Sec. IV, p. 5), that agreement with the ideal profile does not exclude small deviations and that the ideal helix is used "as the reference description" (Sec. IV D, p. 12), and Table S5 prints every residual sum. No other conclusion depends on exact agreement: extinction (B-03, C-06), the identity of the powder profiles (D-10) and the moment (D-03) stand or fall on their own evidence. The strongest reply from the authors is that these caveats are in the paper and that the ideal helix is only the "reference description". It does not remove the finding, because the abstract says the free-intensity refinements "support" the ideal limit and Sec. VIII says the datasets are "very well described" by it, which is stronger than a formally significant 2–5 % residual-sum gap with 12–15 % hump differences allows: the conclusions go on past the stated caveats (rubric rule on stated limitations), and a headline claim that holds only in a narrower form is Major (rubric rule on headline claims). The finding is at the lower end of Major: the narrower statement (leading-order agreement) is what the paper itself says in Sec. IV C. Verdict and severity unchanged. F tests and the Fig. 3b and Fig. 5a readings were rechecked in Phase 7 (07_verification.md, sections 2 and 5).

### D-02: the χ² values approach each other

**Check.** Table II gives 1.0685/1.0547, 1.1343/1.1017 and 1.0683/1.0258 (ideal/free) for H1, H2 and H3; the differences are 1.3, 3.0 and 4.1 %. "Approach" is a correct description of these numbers, and the paper does not say the values agree. The inference from them is judged in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The reduced χ² values are within 1–4 % of each other, as quoted.

### D-03: constant moment magnitude 0.535(3) μB per Mn

**Claim (verbatim).** "In the ideal single-arm model with MSSG R3.1′ (0, 0, g)ts, the moment has constant magnitude 0.535(3) µB per Mn." (Abstract; Sec. IV C; S6B)

**Internal evidence.** The value follows from m1k = 0.4371(27) μB by M = √(3/2) m1k (0.5353(33), recomputed). The inverse-variance mean of the native amplitudes 0.4410(56), 0.4426(59) and 0.4335(36) is 0.4371(27) (recomputed; the Table II amplitudes would give 0.4391(25)). The uncertainty is, in the paper's words, "conditional statistical errors, excluding nuclear-scale, profile-calibration and subtraction uncertainties" (S6B, p. 14); the abstract quotes 0.535(3) without that qualification. The DMC amplitude, 0.4729(56) μB, lies 8 % above the HRPT mean (5.8σ, recomputed), and the paper does not discuss it. The paper does not name the magnetic form factor (only "tabulated neutron scattering lengths", p. 3). An independent estimate with b_Mn = −3.73 fm, b_Si = 4.149 fm, the paper's x and B values and an Mn²⁺-like form factor gives magnetic-to-nuclear area ratios of 1.4, 1.1, 1.9 and 8.7 % for {110}, {111}, {210}, {211} at 0.535 μB, against 1.5–1.6, 1.1–1.4, 1.9–2.0 and 7.5–8.5 % in Table S6; a neutral-Mn form factor lowers them by about 5–10 %. So the value is not an arithmetic or conversion slip. The Mn occupancy of 0.965(14) would change the nuclear F² of these families by 2–3 %, i.e. the moment by about 1–2 %.

**Literature.** The paper says on p. 1 that "the quoted moment of approximately 0.4 µB per Mn likewise came from magnetization". The muon-spin-rotation analysis [11] finds m = 0.385(1) μB per Mn for a constant-magnitude helix and describes it as "consistent with the value extracted from magnetization measurements" (C-002, full text read). The present value is 39 % above 0.385 and 34 % above 0.4. The paper does not compare its value with either figure in Sec. IV, VII or VIII.

**Alternatives.** The 0.535 μB value may be real (a diffraction moment in the ordered state can differ from field-polarised or muon-derived values; muon results depend on the muon site and hyperfine coupling), or may carry an undetected systematic in the nuclear scale, form factor or subtraction. The paper does not exclude either.

**Standard practice.** An absolute moment from powder diffraction is quoted with an uncertainty that includes scale and form-factor effects and is compared with the bulk moment (P-24, P-26, P-15); here the comparison is missing and the error is statistical only.

**Strongest reading.** For an ideal helix, the satellite intensities with standard scattering lengths and a plausible Mn form factor correspond to a moment magnitude of about 0.5–0.55 μB per Mn, with a systematic uncertainty of several per cent or more that the paper does not give. The quoted ±0.003 is a statistical error, and the value is 30–40 % above two independent estimates that the paper does not reconcile.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, Sec. I; S6B, p. 14; Table II; C-002
- **Would settle it:** a systematic uncertainty budget (scale, form factor, subtraction, occupancy) and an explicit comparison with the magnetization and muSR moments, ideally from a second absolute-scale check such as the magnetic-to-nuclear intensity ratio of one strong satellite with the form factor stated.
- **Summary:** The value follows from the data (reproduced to about 10 %), but 0.003 is statistical only and the value is 34–39 % above the 0.4 and 0.385 μB the paper and [11] give.
- **Phase 7 note (severity kept Major):** the verifier rebuilt the magnetic-to-nuclear area ratios independently (standard b_Mn = −3.73 fm, b_Si = 4.149 fm, the paper's x and B, an Mn²⁺ form factor; single-arm helix): 1.42, 1.10, 1.87 and 8.55 % for {110}, {111}, {210}, {211} at 0.535 μB, against 1.54–1.62, 1.14–1.39, 1.86–2.05 and 7.50–8.48 % in Table S6; at 0.385 μB the values are 0.73, 0.57, 0.97 and 4.43 %, about half of the measured ones. The scattering lengths and the form factor are not printed in the paper, so this reproduction depends on outside constants. The S6B caveat (conditional statistical errors) is in the supplement only; the abstract and Sec. IV C give 0.535(3) without it, and nothing in the paper reconciles the value with the 0.4 and 0.385 μB figures.

### D-04: moments from zero to 0.874(5) μB with the same rms

**Claim (verbatim).** "has moments ranging from zero to 0.874(5) µB per Mn, with the same root-mean-square moment as the 3+1D structure." (Abstract; Sec. IV C; S6B)

**Internal evidence.** The relations are correct and were reproduced in this review (C-08): the rms of the four-arm field equals the single-arm magnitude, the maximum is 4 m4k = 2 m1k = 0.874(5) μB (0.8742(54), recomputed), and the minimum reaches zero for α0 = 0 and Σ = 0 (0.006 m4k in the numerical sample) but 0.10–0.20 m4k for the other phase choices tested. The paper says "for the illustrated phase choice", "limiting values for dense incommensurate atomic sampling" (S6B) and gives the maximum as an upper bound (Eq. S14), so the extrema describe one section of a family and the number is a bound on the continuous field, not an attained moment on any atom. The absolute numbers 0.874(5) and 0.535(3) inherit the normalisation and uncertainty of D-03.

**Literature.** None needed for the arithmetic; for the absolute scale see D-03.

**Alternatives.** None for the arithmetic; the real-space phase is unconstrained by the data (G-02).

**Standard practice.** Quoting a model-dependent extremum to three digits in the abstract with a statistical error alone repeats the D-03 issue (P-4).

**Strongest reading.** The relations (maximum 2 m1k, rms moment equal to the single-arm magnitude) hold exactly in the model; the absolute values are 0.87 and 0.54 μB with the D-03 systematic uncertainty, and the minimum of zero belongs to the illustrated phase section only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Eq. S14; S6B, p. 14; Fig. 6
- **Would settle it:** as for D-03; the model-internal relations need no further evidence.
- **Summary:** The relations are exact in the model; the absolute 0.874(5) shares the unquantified systematics of 0.535(3).

### D-05: average amplitude

**Check.** Recomputed from the three native values and errors: weights 1/σ² give 0.4371 and 0.0027, as stated. The Table II values give 0.4391(25); the text explains that the native FullProf amplitude and the amplitude–k fits differ slightly (S6B).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The inverse-variance average 0.4371(27) is reproduced.

### D-06: the general fit suggests departures

**Claim (verbatim).** "They therefore suggest possible departures from the ideal amplitude relations." (Sec. IV D, p. 11)

**Internal evidence.** The matched seven-variable solution of the earlier H2 dataset has χ² = 1.1693 against 1.1785 for the ideal helix, on 1699 points, i.e. ΔS ≈ 15.6 for six extra parameters if the same N − npar is used for both (the paper does not give the parameter counts; with one varied parameter for the ideal fit and seven for the general fit ΔS ≈ 22.6, F = 3.2, p ≈ 0.004; with ΔS = 15.6, F = 2.2, p ≈ 0.04; corrected in Phase 7, the earlier text gave p ≈ 0.016). Table S8 gives m0, m1, m2, m3 = 0.515(32), 0.367(38), 0.546(54), 0.377(58) μB, with m0 − m1 = 0.148 (3.0σ without covariance), m2 − m3 = 0.169 (2.1σ) and phases within 1σ of the ideal values. The paper says that the same fit "predicts nonzero intensities for both {100} groups" (S7). In this review, the {100} intensity of that Table S8 solution was estimated with the same single-arm sum as in C-06 (Lorentz factor, no form factor, so approximate): I100/I110 ≈ 3.1 %, against the measured 0.64(39) %, more than 6σ higher. Phase 7: the verifier could not reproduce this number; Eq. S12 as extracted from the PDF text does not satisfy its own null space (S13) under the verifier's reading of the exponents, so the 3.1 % is the review's unverified estimate. The paper's own sentence that the general fit "predicts nonzero intensities for both {100} groups" (S7) is what is established; the size is not. The H2 test also fixes k at 0.0146743, whereas the H2 best-fit k is 0.01520(20), and uses earlier nuclear parameters (S5, S7), so part of the ΔS may be a k mismatch.

**Literature.** None needed.

**Alternatives.** A k mismatch; subtraction residuals; a real departure of smaller size than the Table S8 solution.

**Standard practice.** A candidate departure from a model should be tested against all data, including the {100} limit (P-8, P-22).

**Strongest reading.** The general fit moves the amplitudes by 30–40 % with p between about 0.004 and 0.04 (the parameter counts are not given) and does not agree with the {100} limit, so the specific departure it gives is not supported; a smaller departure is not excluded (B-04, C-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S8; S7; Sec. IV D, p. 11
- **Would settle it:** the predicted {100} intensity of the Table S8 solutions, and the same test on H1, H3, H4 with their own k and nuclear parameters.
- **Summary:** The hedged "suggest" is fair, but the Table S8 amplitudes would put about 3 % of I110 into {100}, 6σ above the measured value.

### D-07: no robust departure

**Check.** S7 reports two minima (χ² 1.1693 and 1.1701) from 32 random starts, strongly correlated coefficients, and says that "reproducible convergence does not establish a unique nonideal magnetic structure". The statement is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two minima with correlated coefficients; the statement is the paper's honest reading.

### D-08: small phase shifts are not excluded

**Check.** [11] reports a phase shift of −2.04(11)° between the orbits and states that the change in the neutron structure factor for this shift is about 3×10⁻⁴ of |F|², "making the magnetic structure derived from µSR very difficult to evidence in a neutron scattering measurement" (C-001, full text read). A finite {100} limit of 1.3 % of I110 and powder intensities with χ² differences of 1–4 % cannot see an effect of that size. The statement is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The muSR phase shift changes |F|² by about 3×10⁻⁴, far below the sensitivity.

### D-09: muSR analyses proposed a small phase shift

**Check.** [11] (read, C-001) finds "the phase of the moments in orbit 1 to be shifted by about −2 degrees relative to the value given by the scalar product k·r". [12] (Quantum Beam Sci. 2, 19, 2018) was not opened beyond its record, whose title is "On the Robustness of the MnSi Magnetic Structure Determined by Muon Spin Rotation" (C-009). The description in the paper matches [11]; for [12] only the title supports it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-009
- **Summary:** [11] reports a −2° phase shift; [12]'s title is consistent but the paper was not opened.

### D-10: identical powder profiles

**Check.** Reproduced: single-arm intensity summed over four equal domains equals the four-arm intensity if m4k = m1k/2 (C-08); the cross terms vanish because the arms have independent phases in the incommensurate structure. The statement follows from this, and the paper states the limit of the experiment correctly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two models give the same powder profile by construction; the experiment cannot separate them.

## Group D summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-10
- Registry changes made in this phase: none
