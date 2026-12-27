# Phase 3: Group E, Interpretation

### E-01: Partial re-entrant reorientation

**Claim (verbatim).** "Comparison with the experimental Raman profiles favors a partial, re-entrant rotation of the N´eel vector in both compositions, centered near 290 K" (Abstract; §3.6; §4)

**Internal evidence.** No measurement of spin direction is made; the paper itself proposes neutron diffraction as further examination. The case is by exclusion from phonon profiles. The exclusion of a complete rotation fails (E-02) and that of wobbling rests partly on an ambiguous anomaly match (E-03). Complete and incipient forms are not fitted to the broad response and no goodness of fit is compared. Eq. (8) has free T0, Δ, b1, b2 and offset, and can be a bump, flat, double-peaked or sign-changing.

**Literature.** LaFeO3 single crystals at 300 K show Γ4-type spin waves with a finite anisotropy gap [C-001], inside the claimed 214–350 K window, although the paper attributes its effect to ceramic disorder. NdFeO3-family phonon anomalies occur through magnetostructural coupling also where no phase transition occurs [C-005].

**Alternatives.** Magnetostructural coupling without rotation [C-005], a change of canting, peak-fitting or baseline artefacts (C-04, C-06), instrumental origin of the χ features (B-03), and hematite-related effects. The paper lists several in §3.3 and tests none directly after the Raman data.

**Standard practice.** Neutron diffraction, single-crystal torque or magnetization, Mössbauer quadrupole shift, or magnon Raman/THz across the window (P-12). A tier-3 claim needs at least one direct probe. The paper words the result cautiously ("favors", "indirect probe") and proposes neutron diffraction (§4), but its abstract and conclusions still draw implications from the reorientation.

**Strongest reading.** Phonon fits and ZFC χ show features near room temperature; a partial reorientation is one hypothesis compatible with them. The data do not prefer it over the alternatives.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §3.6, App. A.1; C-001
- **Would settle it:** Temperature-dependent neutron diffraction (the (011)/(101)-type magnetic intensity ratio) or 57Fe Mössbauer on the same powders, 200–400 K.
- **Summary:** No direct probe; the exclusion argument for alternatives does not hold

### E-02: No step, so no complete rotation

**Claim (verbatim).** "No step is observed: in both samples I(T ) and PC1 return to their baseline below the window (Fig. 9). The spins thus return to Γ4 , which excludes a complete rotation" (§3.6, pp. 9–10)

**Internal evidence.** The baseline ω0 + C·f(T) has two free parameters per mode and is fitted to data below and above the window, so much of a step is absorbed. Two independent noiseless simulations of Eq. (7) with a 10 cm−1 step and no κ term (modes at 143–630 cm−1; 27-point and 5 K grids) leave residuals of at most 3.0 cm−1 (x = 0.1 windows) and 2.3 cm−1 (x = 0), with no visible step. With κ equal to or larger than Λ, the residuals form a bump that the partial-rotation form of Eq. (8) fits to 0.3–0.7 cm−1 (noiseless) or to the added noise (1.5 cm−1). These are simulations on assumed parameters, not fits of the authors' data.

**Literature.** Not applicable.

**Alternatives.** A complete rotation with |κ| comparable to or above |Λ|, its step hidden in the fitted slope. A step-dominated rotation is unlikely to give the large bump seen, since it leaves mainly a small sawtooth; this is in the paper's favour, but rests on |Λ| > |κ| (§3.5), a heuristic (D-03) that the paper itself does not apply to the 262 K component (§3.6, a κ-dominated complete rotation).

**Standard practice.** Fit baseline and step jointly, or fit the baseline on one side only (P-6).

**Strongest reading.** If |Λ| clearly exceeds |κ|, the localized bump disfavours a complete rotation. The absence of a step in these residuals does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. A.1, Eq. (10); §3.5; §3.6
- **Would settle it:** Joint fit of raw frequencies with anharmonic baseline plus Eq. (7) or (8), with Δχ² between them.
- **Summary:** Two-sided baseline fit removes most of a step; exclusion then rests on an untested coupling hierarchy

### E-03: Wobbling excluded for doped sample

**Check.** The x = 0.1 χ data also have a dip at about 288 K (Fig. 5c), coincident with the phonon extremum, and the 323 K spike is of doubtful origin (B-03). Which feature marks T* is chosen, not determined. The paper's size argument (§3.6, Eq. (28); D-05), given for x = 0, applies to x = 0.1 too, whose bump is larger; it still disfavours wobbling, though it depends on assumed couplings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Establish which χ features are intrinsic.
- **Summary:** A second dip at 288 K undercuts the position argument; the size argument still stands

### E-04: Partial rotation describes both

**Check.** Eq. (8) curves (plus Eq. (7) for the 262 K part) follow I(T) and PC1 inside the window, with scatter above the error bars in places (x = 0.1 above 360 K). The fit is descriptive; windows depend on whether I or PC1 is fitted (Δ 41 vs 48 K; 68 vs 56 K). A description is not a discrimination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Table 3
- **Would settle it:** Report reduced χ² for all three scenarios.
- **Summary:** Curves describe the profiles but are not shown to be preferred

### E-05: Magnetization anomaly positions

**Check.** The model puts magnetization changes at the window edges and the largest deviation at the centre, and the paper accepts an anomaly at τ ≈ 0.7 for one sample and at 0 for the other. No predicted χ(T) curve is given, so almost any position inside the window would count as consistent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.6
- **Would settle it:** Compute χ(T) from the fitted θ(T) and compare.
- **Summary:** No quantitative prediction is tested

### E-06: Width reflects slowly varying K1

**Check.** The argument excludes Ni disorder as the sole source for x = 0, but not other disorder, strain or a fit artefact (the baseline overlaps the window, C-04). The K2 ≈ 3×10⁴ erg cm−3 used for the rate is not measured for LaFeO3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.6
- **Would settle it:** Direct measurement of θ(T).
- **Summary:** Other causes of width are not excluded

### E-07: K1 dips slightly below zero

**Check.** It presupposes the reorientation. The single-ion anisotropy measured in LaFeO3 at 300 K corresponds to about 1.4×10⁶ erg cm−3 (DM terms not included) [C-001]; a sign change requires removing or cancelling the net anisotropy in grains of about 400 nm. No strain or defect measurement is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Measure anisotropy (magnon gap) of the ceramic by neutron or THz spectroscopy.
- **Summary:** Requires a large unexplained loss of anisotropy

### E-08: Narrowing of the interval

**Claim (verbatim).** "Ni substitution narrows the characteristic reorientation interval from approximately 116 to 84 K" (Abstract)

**Internal evidence.** 116 and 84 K appear nowhere else. The body gives Δ = 56–68 K (x = 0) and 41–48 K (x = 0.1), that is full widths 112–136 and 82–97 K; no stated average gives 116 and 84. From the I(T) fits the width difference is 54 ± 21 K; from PC1 it is 15 ± 8 K (standard errors of Table 3, combined in quadrature). The Gaussian widths differ (31.7 vs 19.0 K). "Reorientation interval" presupposes E-01.

**Literature.** Not applicable.

**Alternatives.** Baseline overlap (C-04) affects the two samples differently.

**Standard practice.** State the estimator and uncertainty.

**Strongest reading.** The fitted phonon profile is narrower for x = 0.1 than for x = 0, at about 2–3 standard errors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, Tables 3 and 4
- **Would settle it:** State how 116 and 84 K were obtained, with uncertainties, after a joint baseline fit.
- **Summary:** Direction holds; numbers are not traceable

### E-09: 262 K feature and hematite

**Claim (verbatim).** "An additional feature near 262 K in pristine LaFeO3 is consistent with the Morin transition of trace α-Fe2 O3" (§4, p. 11; Abstract)

**Internal evidence.** The temperature is close to the bulk Morin temperature (recalled, not checked). The claim says only "consistent with", which the temperature and the weak hematite Raman line (A-07) allow. But the feature is carried by perovskite modes (up to about 4 cm−1 in B1g(5), Fig. 7a), and a trace below XRD detection is supposed to strain them that much; no estimate is given. The χ peak is at 272 K. It is also fitted with Eq. (7), a perovskite complete-rotation form.

**Literature.** Hematite phonons show anomalies at its Morin transition [C-009]; this does not show transfer to a host perovskite.

**Alternatives.** A feature of the perovskite itself, or a baseline artefact (the x = 0 baseline uses T < 250 K).

**Standard practice.** A hematite-free control (P-10).

**Strongest reading.** The temperature coincides with the hematite Morin range; the mechanism by which a trace shifts LaFeO3 phonons is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.4, Fig. 7a; C-009
- **Would settle it:** Measure a phase-pure LaFeO3 sample under the same protocol.
- **Summary:** Temperature coincidence only; transfer to host phonons unshown

### E-10: No prior bulk reorientation

**Check.** Consistent with single-crystal neutron results at 1.5 and 300 K [C-001]. The two cited reviews were read at abstract level at most [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with neutron data

### E-11: Ni enlarges the rotation

**Check.** Appendix A.3 states that the fit gives b1 and b2 but not smax separately, so the phonon data give no rotation size. The inference rests on the δχ ratio of B-04, which compares different features and has no model for χ. The abstract and conclusions (§4) do not state a larger rotation, so they do not depend on this sentence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A.3, Eq. (37)
- **Would settle it:** Direct measurement of θmax in both compositions.
- **Summary:** Rotation size is not determined by the paper's own fit

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
