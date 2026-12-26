# Group D: EBSD check of the solidification interface

### D-01: What the EBSD boundary is

**Claim (verbatim).** "The spatial transition between the re-solidified crystal and the remaining unremelted feed rod delineates the preserved solidification front, which exhibits a convex profile across the ingot radius." (Sec. 3.4, p. 7)

**Internal evidence.** Fig. 5a,b: a red single-crystal region below and blue columnar grains above, with a boundary that rises slightly towards the centre (my reading of a thresholded image: centre-to-edge height ≈ 0.07 mm, with local boundary roughness of ≈ 0.09 mm, and unequal heights at the left and right edges; ±0.1 mm). The maps have no scale bar and no position along the rod; their size, from the width of the 7 mm rod, is about 7 mm × 1.3 mm. The text names the boundary two ways: crystal against "unremelted feed rod" (Sec. 3.4) and "grown crystal and quenched melt" (Sec. 4, p. 8). These are different interfaces (the first is the melting side, the second the growth side). Nothing in the paper argues which one the boundary is, nor how epitaxial growth of the crystal into the melt during the quench is excluded.

**Alternatives.** (i) The boundary is the top of the molten zone, the former feed/melt interface (the wording of Sec. 3.4). This is unlikely for the boundary imaged: the region below it is one orientation across the whole 7 mm width (Fig. 5b), which cannot be unmelted drop-cast feed, so the wording "unremelted feed rod" is a loose description of the quenched melt above the grown crystal (Sec. 4 is the correct one); this is a cosmetic inconsistency. (ii) The substantive question: during the quench the crystal continues to grow into the cooling melt (epitaxially, until the columnar grains nucleate), so the preserved boundary records the front shape at some time after lamp-off, in a cooling field, not the in-growth field; the paper says the quench "preserv[es] the approximate position and shape of the interface" but gives no cooling rate or argument. A convex sign is expected in both cases.

**Standard practice.** An interrupted-growth experiment identifies the front by the composition or microstructure contrast between crystal and quenched melt, and shows the whole zone; here only a thin strip is shown (P-30).

**Strongest reading.** A slightly convex boundary between a single-crystal region and columnar grains is seen near the interface of a quenched ingot. Its identity as the solid–liquid front is stated, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; Sec. 3.4, p. 7; Sec. 4, p. 8
- **Would settle it:** a larger EBSD map (with scale) of the whole quenched zone, with composition contrast (EDS) across the boundary and the lamp-off cooling rate.
- **Summary:** a single-crystal to columnar boundary is shown; that it records the in-growth front, not the front during the quench, is stated but not argued, and the maps have no scale or position.

### D-02: Model solidus consistent with the EBSD interface

**Claim (verbatim).** "The calculated solidus profile shown in Fig. 5c exhibits a convex curvature consistent with the experimentally preserved interface." (Sec. 3.4, p. 8)

**Internal evidence.** Fig. 5c: a smooth arc, sag ≈ 0.2 mm over 7 mm with a 1 mm bar; Fig. 5a,b have no common axes. The sign (convex towards the melt) is the same as in 5a within my reading; the measured amplitude is not clear (≈ 0.07 ± 0.1 mm from my reading, against 0.198 mm). A convex front is what almost any surface-heated rod gives (the surface is hotter than the centre), so the sign is expected from any reasonable model.

**Strongest reading.** The sign of the curvature is the same; the amplitude agreement is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–c; Sec. 3.4
- **Would settle it:** the same comparison with the EBSD boundary measured with a stated step size and an uncertainty.
- **Summary:** both are convex; the amplitude agreement is not shown and the sign is not discriminating.

### D-03: R_exp = 31.1 mm against R_mod = 30.7 mm

**Claim (verbatim).** "for the calculated solidus profile, a relative difference of approximately 1.3 %" (Sec. 3.4, p. 8)

**Internal evidence.** Recomputed: (31.1 − 30.7)/30.7 = 1.30 %; with a = 3.5 mm, h = R − √(R² − a²) = 0.1974 mm (R = 31.1) and 0.2002 mm (R = 30.7), h/a = 0.0564 and 0.0572, as stated. So the arithmetic is right. Sensitivity: for a shallow arc R ≈ a²/(2h), so ΔR/R = −Δh/h. A 1.3 % agreement therefore needs the sag to agree to 0.0026 mm. The calculation uses a 0.1 mm mesh (App. A) and a 0.5 mm mesh for the identification (App. A.7), so the whole sag is ≈ 2 elements (or less than one), and the apparent-heat-capacity interface is smeared over ΔT_m = 20 K. On the EBSD side two readings of Fig. 5a by this review disagree in the direction of the paper's value and both are rough: a visual reading gives a centre-to-edge height of ≈ 0.05 to 0.15 mm and a tooth-like boundary roughness of ≈ 0.09 mm; a thresholded boundary with a quadratic fit gives a sag of 0.18 mm but with an rms residual of 0.16 mm and a left–right asymmetry (the boundary at the left edge lies ≈ 0.1 to 0.5 mm lower than at the right, depending on how the grey edge zone is treated). So the paper's 0.198 mm is neither confirmed nor excluded: the roughness and fit residual are as large as the sag, and a sag of 0.2 ± 0.09 mm gives R between ≈ 21 and ≈ 57 mm. The caption of Fig. 5 itself reads "Qualitative comparison". No uncertainty is given on either R. The mesh itself is not the main limit: an isotherm is interpolated within elements and may be better than one element; but no convergence test or sensitivity (power, ε, the tube) is given, and the 20 K mushy zone is ≈ 2 mm long axially at the ≈ 9 K/mm of the kinks that mark its edges in Fig. 8 (z ≈ 33 and 39 mm), ten times the sag (a radial temperature difference of only ≈ 2 K across the 0.2 mm sag).

**Strongest reading.** Two radii of the order of 30 mm are quoted. Their agreement to 1.3 % is not meaningful at the resolution of the data and the mesh.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.4, p. 8; App. A, p. 10; App. A.7, p. 16; Fig. 5; Fig. 8
- **Would settle it:** R_exp and R_mod with uncertainties (step size, fit residual, mesh convergence of the calculated sag).
- **Summary:** the radii and 1.3 % recompute, but no uncertainty is given, the sag is ≈ 2 mesh elements and the EBSD boundary roughness and fit residual are as large as the sag.

### D-04: The interface shape was not fitted

**Claim (verbatim).** "while the interface shape itself was not fitted" (Sec. 3.4, p. 8)

**Check.** App. A.7 lists the fit targets as composition features (arrows 1 to 5), so the interface shape is not a target. But power and focal position were adjusted, and the interface sag depends on both, so the shape is not independent of the fit. The paper does not say whether Fig. 5c is the run fitted to the long crystal's profile (power 65 W) or a run fitted to the quenched ingot's own (unshown) profile. Fig. 5's caption calls it "an independently grown" ingot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the shape is not a fit target; the parameters that set it were fitted, and which growth Fig. 5c refers to is not stated.

### D-05: The calculated front geometry is independently supported by EBSD

**Claim (verbatim).** "The calculated solidification-front geometry is independently supported by EBSD analysis of a quenched growth interface" (Abstract; Highlights; Sec. 3.4)

**Internal evidence.** The support is one scalar, the curvature of one boundary (Fig. 5; D-01 to D-04). Sign of curvature: the same in model and data. Amplitude: 0.2 mm in the model; 0.07 ± 0.1 mm in my reading, no measurement uncertainty from the authors. Identity of the boundary: unclear (D-01). Independence: the model parameters P and z_init were adjusted to reproduce a composition profile of "this particular growth"; the quenched sample is a different ingot, and the parameters used for it are not given.

**Literature.** [45] and [46] are cited for the preferred shape and for h/a; they do not bear on the validation.

**Possible reply of the authors.** The caption of Fig. 5 reads "Qualitative comparison" and Sec. 4 says the model is "used diagnostically", so the paper claims only agreement of shape. Answer: Sec. 3.4 quotes R to 1.3 % and calls it "validation", the Abstract says "independently supported", the Highlights "confirms" and Sec. 5 "supporting the physical validity of the reconstructed thermal field"; the conclusions go beyond the caption, so the limit is not credited (rubric: stated limitation is Minor only unless the conclusions ignore it).

**Alternatives.** Any heat-flow model with a surface-heated rod gives a front convex towards the melt; the observation would have agreed with the simplest model (a rod with a Gaussian line source and no latent-heat detail). So agreement of sign does not discriminate this model from others (P-31). A model with a different power, emissivity, or with the tube would give a different sag by a factor of the order of one, which the data do not decide at their stated resolution.

**Standard practice.** Validation should use an observable that the model was not tuned to and that is sensitive to the fitted parameters, with a stated uncertainty and a convergence check (P-27, P-28, P-31).

**Strongest reading.** The calculated sign of the interface curvature agrees with a boundary seen in a quenched ingot of a related growth; a quantitative agreement is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 3.4; App. A.7
- **Would settle it:** the quenched ingot's boundary with scale and uncertainty, and the model run for that ingot's own settings, with a sensitivity to P, ε and the tube.
- **Summary:** the sign of the curvature agrees; amplitude, identity of the boundary and discriminating power are not shown.

### D-06: This validates the temperature field and its use for h_w and v_s

**Claim (verbatim).** "This agreement provides an additional validation of the calculated temperature field and supports its use to determine the evolving molten-zone height and local solidification velocity during growth." (Sec. 3.4, p. 8; cf. Sec. 4; Sec. 5)

**Internal evidence.** The quantities the paper then uses, h_w(z_s) and v_s(z_s) (Fig. 6), are set by the axial positions of two fronts through time and by the total heat balance (power, losses, end effects); the interface sag measures radial heat flow near one front at one time. The two are not the same observable, and the paper shows no check on the axial behaviour: no measured zone height (the zone "cannot be reliably monitored", Sec. 3.1), no measured temperature, no lamp-power log. The compared curvature has an uncertainty larger than the difference between plausible models (D-03). The model's start height h_w = 15.2 mm is above the ≈ 10 mm visual zone height at melt-in (Sec. 2.2), though the two measures differ (equivalent height of volume against a visual length).

**Alternatives.** A model with the wrong absorbed power or no tube would still give a convex front; the data on the curvature cannot tell. The composition profile does constrain the axial history at one instant (the kink at z ≈ 46 mm needs a zone ≈ 20 mm long, Fig. 6), which the authors can cite as further support ("additional validation"); but l_bar and P were adjusted to put that kink in place (App. A.7 steps i and ii), so it is a fit target, not a test, and it says nothing about v_s at other times.

**Standard practice.** Validate the quantity used for the conclusion (P-28).

**Strongest reading.** The curvature check is consistent with a plausible radial heat flow in the model. It does not validate the axial time history that gives h_w and v_s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Sec. 3.1, p. 5; Sec. 3.4; Fig. 5; Fig. 6; Sec. 2.2
- **Would settle it:** a time-resolved zone height (video) or two quenched ingots at different times, compared with h_w(z_s) and the interface positions.
- **Summary:** a single radial-shape check cannot validate the axial zone history behind h_w and v_s.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
