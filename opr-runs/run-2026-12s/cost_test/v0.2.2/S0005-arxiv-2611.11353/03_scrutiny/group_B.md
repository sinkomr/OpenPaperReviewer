# Group B: Crystal structure and lattice parameter

### B-01: Structural parameters

**Check.** Fig. 1a shows a good fit (Rwp = 4.32 %, χ² = 3.93) with correlated residuals the paper itself notes (p. 4). The parameters are the usual B20 values for this compound as far as I can judge, but I did not open a source to confirm this, so I do not use it as a basis. Errors are formal (Table S3 note), and Table S4 shows B_Mn moves from 0.103(9) to 0.065(17) Å² when the Mn occupancy is varied, which shows how correlated the two are. Nothing later depends on these values to better than a few parts in 10³.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard refinement with formal errors and acknowledged correlated residuals.

### B-02: No resolved peak splitting

**Check.** Fig. 1b (55 K, HR) shows a good fit including the high-angle inset; the 1.8 K HR pattern is not shown, only its entries in Table S3 (Rwp 5.66 %, χ² = 3.33, U = −0.00382(35) deg²). The statement is a visual and fit-quality statement at the instrumental resolution (Δd/d ≈ 1.05 × 10⁻³ minimum FWHM, S3A), which the paper gives.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit quality and negative U support no resolved splitting; the 1.8 K pattern itself is not shown.

### B-03: Formal precision of the mean lattice parameter

**Check.** Recomputed: σ_a/a = 0.000025/4.552745 = 5.5 × 10⁻⁶, as stated. The claim is explicitly about the formal fit error, and S3A says that these errors "exclude uncertainties in the fixed wavelength and instrumental parameters". The absolute value differs between the two settings: a = 4.55109(7) Å (λ = 1.155 Å, HI) and 4.552745(25) Å (λ = 1.494 Å, HR), a difference of 1.65 × 10⁻³ Å, i.e. 3.6 × 10⁻⁴ relative and 66 times the HR formal error (66 = 0.001655/0.000025). The paper does not comment on this difference. This affects how a reader should take "precision": it is a statement about the repeatability of one setting, not the accuracy of the cell. Relative changes with temperature, as in Fig. 2, are not affected by a constant offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The formal figure is correct as a formal figure; the absolute accuracy is about 66 times worse and is not discussed.

### B-04: Expected rhombohedral distortion for a single arm

**Check.** A symmetry statement: a single ⟨111⟩ arm reduces the cubic point group to the trigonal subgroup, and the quadratic magnetoelastic coupling to ⟨M_iM_j⟩ is anisotropic for a single helix. This is a general consequence of symmetry. The size is not predicted. The cited framework [36] could not be opened (C-009, metadata only), so the statement is accepted on the symmetry argument alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3, Sec. VII p. 16; C-009
- **Summary:** A symmetry-allowed effect of unknown size; the framework reference was not opened.

### B-05: No rhombohedral distortion detected

**Claim (verbatim).** "No such distortion is detected in our HR data." (Sec. III, p. 3)

**Internal evidence.** The statement rests on Fig. 1b, on the refined Gaussian-width corrections U (negative at both temperatures, Table S3) and on a strain sensitivity ε_sens = 6.9 × 10⁻⁵ (S3A, Eq. S3). I recomputed ε_sens from σ_U = 3.4 × 10⁻⁴ deg² and the formula given: (π/180)·√(σ_U/(32 ln 2)) = 6.8 × 10⁻⁵, which agrees. The paper states that this "is not a confidence bound on rhombohedral strain: the fitted correction is negative, width parameters are correlated, and no symmetry-lowered profile was fitted". No R3 cell was refined, so no limit on the rhombohedral angle or on the splitting is given. In the MnGe study the same group refined a lower-symmetry model and also tested R3 [C-002]; the orthorhombic spread there is 1.6 × 10⁻³ (recomputed from a, b, c = 4.7776, 4.7823, 4.7854 Å: 0.0078/4.7818 = 1.63 × 10⁻³), 23 times ε_sens here. The statement is true as "no distortion was resolved by eye or required in the width"; there is no number against which "no distortion" can be compared with a prediction.

**Literature.** [C-002] shows the method that would settle it (refine a symmetry-lowered metric and report the limit).

**Alternatives.** A distortion could be present below the sensitivity; domain averaging of four equally populated trigonal domains would broaden rather than split peaks, and U < 0 indicates narrower peaks than the calibration profile, which constrains broadening only if the calibration and sample profiles are comparable.

**Standard practice.** P-28 and P-11: a detection limit stated as a limit on the quantity of interest.

**Strongest reading.** No peak splitting or excess broadening is resolved at the HR instrumental resolution (about 10⁻³ in d/d), and the rms strain sensitivity is about 7 × 10⁻⁵; no limit on a rhombohedral angle is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3; S3A; C-002
- **Would settle it:** refine the HR patterns in the R3 metric (rhombohedral angle free) and report its limit with its uncertainty.
- **Summary:** Nothing is resolved, but no limit on the rhombohedral angle is given, and the paper says its sensitivity figure is not a bound.

### B-06: Cubic metric as structural argument for the cubic 3+4D description

**Claim (verbatim).** "The retained cubic metric provides a structural argument in favour of the cubic 3+4D description among models giving comparable diffraction fits." (Sec. VIII, p. 17; abstract: "providing structural motivation for the cubic magnetic model")

**Internal evidence.** The argument has three parts. (i) B-04: a single arm gives a trigonal state and an expected rhombohedral distortion. (ii) B-05: none is resolved. (iii) The four-arm state is called cubic. For (iii) the paper's own results say less. The cubic operations of Table I that change the phase sum (all threefold operations, ΔΣ = 2/3 or 1/3, which I recomputed from Table I and which agree with S9C) are not symmetries of any single four-arm configuration with a fixed Σ. Because Σ cannot be changed by a translation (S9C, Eq. S30), the symmetry of one four-arm configuration is the tabulated orthorhombic group No. 19.3.146.7.m26.2 with basic group P2₁2₁2₁ (Tables S10, S11; D-06), which allows orthorhombic strain, as observed in the isostructural MnGe [C-002]. So the "cubic" description is a family of configurations (Sec. IV B), and its cubic symmetry does not by itself imply a cubic lattice for one configuration. What does give a cubic lattice at the quadratic level is the isotropy of ⟨M_iM_j⟩ for four equal arms (Sec. VII, p. 16), but the paper states there that "an equal population of single-arm domains also gives an isotropic domain-averaged tensor", so the cubic metric does not separate the two. In Sec. III the paper says that distinguishing them "requires comparing the theoretically predicted magnetostrictive distortion with a quantitative experimental detection limit" and that the MnGe case "does not provide a quantitative prediction". Neither is given.

**Literature.** [36] (Plumer and Walker), the cited magnetoelastic framework, was not opened (C-009). [C-002] shows that a lower-symmetry description was tested against the metric in MnGe and a rhombohedral alternative was excluded by fit.

**Alternatives.** (a) Equal populations of single-arm domains, which the paper concedes give the same isotropic average. (b) A magnetoelastic coupling too weak to produce a resolved distortion in any model. (c) A four-arm state at fixed Σ, which by the paper's own tables is orthorhombic and allows a distortion that is simply small. Nothing in the paper excludes any of these.

**Strongest reading.** No lattice distortion is resolved. That is expected to quadratic order for four equal arms and for equally populated single-arm domains; the absence therefore does not favour the four-arm description over the single-arm description, and the paper's own caveats (Sec. III, Sec. VII) say so.

**Phase 7 defence check.** The authors can reply that Sec. III (p. 3) and Sec. VII (p. 16) state the limit ("requires comparing the theoretically predicted magnetostrictive distortion with a quantitative experimental detection limit"), and that the abstract says only "structural motivation". Major is kept: the conclusion (Sec. VIII, p. 17) gives the argument without the limit, for "models giving comparable diffraction fits" that include equally populated single-arm domains, for which Sec. VII says the metric does not discriminate. The conclusion thus ignores a limit the paper states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3; Sec. VII p. 16; Tables S10 and S11; C-002
- **Would settle it:** a calculation of the magnetoelastic strain expected for a single-domain single-arm state with the measured moment and known elastic constants, compared with the strain limit from an R3 refinement of the HR data.
- **Summary:** Absence of a resolved distortion does not separate the four-arm model from equal single-arm domains, and a fixed-phase four-arm state is orthorhombic by the paper's own tables.

### B-07: Mn occupancy

**Check.** Table S4: g_Mn = 0.965(14), which is 2.5σ below 1, with Rwp 4.32 → 4.31 % and χ² 3.9281 → 3.9247. The paper itself says the correlated residuals mean that this does not establish vacancies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A formal 0.965(14) as reported, with the paper's own caveat.

### B-08: Near-stoichiometric description

**Check.** The statement is hedged and the paper gives its reason. The cited [25] (opened, C-004) reports that Mn antisite disorder suppresses the transition temperatures and broadens the transition, and that vacancies and antisites arise even for compositions that look stoichiometric. The paper does not report this sample's TN; its temperature scans (Fig. 8) are consistent with 29 K within their scatter. The description as "near-stoichiometric" is a description, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 4; Table S4; C-004
- **Summary:** A hedged description consistent with the refinement and with the cited defect work.

### B-09: Temperature dependence of the lattice parameter

**Claim (verbatim).** "The lattice constant has a broad maximum near 10 K (Fig. 2), decreases on warming towards the magnetic transition, and has a shallow minimum in the 30–40 K range before increasing again." (Sec. III, p. 4; abstract: "nonmonotonic temperature dependence below the Néel temperature")

**Internal evidence.** I read Fig. 2 at 300 dpi (Phase 0) and, in Phase 7, located markers and error-bar caps against the axis ticks (1 px = 7 × 10⁻⁷ Å): a ≈ 4.55110 ± 0.00001 Å at 2.7 K, 4.55108 ± 0.00001 at 3.8 K, 4.55112 ± 0.00002 at 4.8 K, 4.55117 ± 0.00001 at 9.7 K, a plateau ≈ 4.55105 between 17.5 and 24.5 K, a steep fall to ≈ 4.55086 at 29 K, a shallow minimum ≈ 4.55083 at 36–39 K and a rise above 40 K. The fall from 10 K to 29 K is 3.1 × 10⁻⁴ Å (6.9 × 10⁻⁵ relative; 3.4 × 10⁻⁴ Å, 7.5 × 10⁻⁵, to the minimum at 36–39 K) against bin errors of 1–3 × 10⁻⁵ Å; the rise above 40 K is larger. The rise from 2.7–3.8 K to 9.7 K is 7–9 × 10⁻⁵ Å (1.5–2 × 10⁻⁵ relative), 5–8 combined bin errors (0.6–2 × 10⁻⁵ Å in 3–13 K). Phase 3 had written "2–3 bin errors" and "±0.00003 Å near 10 K"; both were misreadings. There is a step of about 6 × 10⁻⁵ Å between the 17 K and 18 K bins. The paper says "Small variations of instrumental wavelength can also affect changes of this size and are not included in the pointwise refinement errors"; scan order, thermometry and equilibration are not stated (Phase 0, unstated item 5).

**Literature.** The paper cites [27] for the contraction on warming and [2], [28] for dilatometry. The opened [28] (C-003) reports a very small discontinuity at TN (ΔV/V ≈ 10⁻⁶); its Fig. 1 (20–40 K only) shows the length falling on warming to about 31 K and rising above, as in Fig. 2, and shows nothing below 20 K. [27] was not opened.

**Alternatives.** Wavelength drift, a sample–sensor temperature offset, scan order and thermal lag can each produce humps of 10⁻⁵ relative; the paper does not test them (P-29, benchmark unverified judgement).

**Strongest reading.** The refined lattice parameter rises from 3 K to about 10 K, falls by 6.9 × 10⁻⁵ (relative) to TN, has a shallow minimum at 30–40 K and rises above. The paper limits the reading itself: Sec. III, p. 4, says the scan "is consistent with a nonmonotonic lattice response, but does not resolve this small discontinuity or establish a separate transition near 10 K", and that wavelength variations are not in the pointwise errors; the abstract quotes only the formal precision.

**Phase 7 re-rating.** Phase 3 judged this Partially Supported, Major, on the "2–3 bin errors" reading. With the corrected reading what remains is the systematic caveat the paper states in the passage quoted above; a limitation the paper states is at most Minor (rubric), and a headline claim cannot carry Minor, so the verdict is Supported. The missing scan-order and wavelength controls stay under "Would settle it".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. III p. 4; S1B; C-003
- **Would settle it:** a repeat of the scan over 2–35 K in warming and cooling order with a reference lattice standard measured at each temperature.
- **Summary:** The 3–10 K rise (5–8 bin errors), the fall to TN and the rise above 40 K are resolved; wavelength drift, stated by the paper, is not excluded.

### B-10: Comparison with Matsunaga et al.

**Check.** The statement is qualitative. [27] was not opened (C-008, metadata only), so the agreement cannot be judged. The opened [28] (C-003) describes the transition as a very small discontinuity on a steep slope; its Fig. 1 (20–40 K only) shows the length falling on warming to about 31 K and rising above, which has the same qualitative shape as Fig. 2 above 20 K but is not the source the paper cites here and says nothing below 20 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III p. 4; C-008
- **Would settle it:** the thermal-expansion curve of Matsunaga et al. [27] read against Fig. 2.
- **Summary:** The cited source could not be opened; the qualitative comparison is not checked.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-09
- Registry changes made in this phase: none
