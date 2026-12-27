# Phase 3: Group B, Scaling model

### B-01: Weak collective pinning was used to apply scaling to Jc, but the

**Claim (verbatim).** "The theoretical framework of weak collective pinning, which serves as the foundation for this model, is applicable solely for minimal deformations of the vortex lattice" (p.3, scaling method)

**Check.** Wimbush and Long [C-002, full text] note that Blatter et al. apply the scaling rule to Jc for single-vortex weak collective pinning. The 1992 scaling paper's abstract [C-003] states that the rules are obtained at the Ginzburg-Landau or London level. The paper's criticism applies to the Jc application, not to the scaling transformation as such.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; C-002; C-003
- **Would settle it:** Wording that separates the thermodynamic scaling rule from its use for Jc.
- **Summary:** Weak collective pinning was used to apply scaling to Jc, but the scaling rules themselves come from Ginzburg-Landau/London rescaling.

### B-02: Table values agree with the text and are reproduced from digitized

**Claim (verbatim).** "For the YBCO tape, the value of R exceeds 0.95 in all fields … for GdBCO, the parameter R falls below 0.86, while for SmBCO, it drops below 0.78." (p.11, Table 2)

**Check.** Refitting digitized data with Table 2 γ: YBCO R² = 0.97-1.00, GdBCO 0.96, 0.92, 0.89, 0.86, 0.86 (table 0.978-0.852). The GdBCO lowest value 0.852 and SmBCO 0.770 match 'falls below 0.86' and 'below 0.78'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 7
- **Summary:** Table values agree with the text and are reproduced from digitized data for YBCO and GdBCO.

### B-03: The fitted numbers do vary with field, but they are not the Blatter

**Claim (verbatim).** "the coefficient γ depends on the magnitude of the external field and deviates significantly from the predicted limits 5-7" (p.10, scaling model)

**Check.** Eq. (1) is fitted directly to Ic(θ) at each field. The paper's own scaling statement is Ic(H,θ) = Ic(H/f(θ)) with Ic(H̃) unspecified. Fitting Ic ∝ f(θ) is the same only if Ic ∝ 1/H̃. From Fig. 3 data, the local exponent -dlnIc/dlnH for YBCO runs from 0.7 to 1.4 (field normal) and 0.26 to 0.77 (in plane), so a fitted 'γ' changes with field even if the true anisotropy does not. Wimbush and Long [C-002] call direct fits of the mass-anisotropy function to Jc(θ) a misreading of the scaling procedure. A global collapse of the same data (B-04) gives γ ≈ 11.6, which is indeed outside 5-7, so that part stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2, Figs. 7, 8; C-002
- **Would settle it:** A global fit of γ with Ic(H̃) free, over all fields at once.
- **Summary:** The fitted numbers do vary with field, but they are not the Blatter γ: the fit assumes Ic ∝ f(θ), i.e. Ic ∝ 1/H̃.

### B-04: Fig. 8 was evidently drawn with γ ≈ 3.4, not 6.7; the same YBCO data

**Claim (verbatim).** "when rearranging in the coordinates Ic—H/f(θ), no convergence to the scaling curve is observed (Fig. 8)." (pp.10-11, Fig. 8)

**Check.** In Fig. 8 the smallest H/f(θ) for 0.1, 0.3, 0.5, 1, 1.5 T are about 0.030, 0.089, 0.147, 0.29, 0.44; the minimum possible value is H/γ, so these correspond to γ ≈ 3.4 (6.7 would give 0.015, 0.046, 0.077, 0.152, 0.229). Digitized YBCO data (Fig. 11 symbols): RMS scatter of ln Ic about one smooth curve (4th-5th order in ln H̃) is 0.19 at γ = 3.4, 0.09 at γ = 6.7 (where the in-plane points still stand off the curve) and 0.06 at the best γ ≈ 11.6 (0.066 at 11.35 without 0.1 T). At γ ≈ 11.6 the five fields overlap visually over two decades. The residual 6% is not zero, so collapse is close, not exact. For GdBCO the best γ (≈5.5) leaves 9%, and asymmetry remains. The negative conclusion therefore does not follow for YBCO.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8; Table 1
- **Would settle it:** Re-plot Fig. 8 from raw data with γ optimised globally.
- **Summary:** Fig. 8 was evidently drawn with γ ≈ 3.4, not 6.7; the same YBCO data collapse closely onto one curve near γ ≈ 11.6.

### B-05: Holds for the asymmetric, polarity-dependent and multi-peak tapes;

**Claim (verbatim).** "the application of this method to the description of practical superconductors with strong pinning has neither a convincing theoretical justification nor agreement with experimental data." (p.21, Conclusion)

**Check.** Eq. (1) cannot produce asymmetric or extra peaks or polarity dependence, so it disagrees with GdBCO, SmBCO and (Y+Sm)BCO (Table 2; Fig. 6). For YBCO, single-parameter fits give R ≥ 0.96 (Table 2) and a global γ ≈ 11.6 collapses the data (B-04). 'Strong pinning' is asserted, not measured, for these tapes. Theoretical doubts have support in [C-002] but apply to the Jc use.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4-6, 8; C-002
- **Would settle it:** Global scaling test on all four tapes with Ic(H̃) free.
- **Summary:** Holds for the asymmetric, polarity-dependent and multi-peak tapes; not shown for YBCO, whose data nearly scale.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
