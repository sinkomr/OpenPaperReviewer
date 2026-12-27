# Group C: Depth structure of the type 1 bubble at D = 0

Re-read before writing: Sec. II D (p. 4), Sec. III B (pp. 6–7), Fig. 4 (page 7 rendered at 250 dpi); Lemesh and Beach (C-004), Legrand et al. (C-005).

### C-01: R between about 64 and 65 nm, varying by less than 1 nm

**Check.** Fig. 4(d) shows R from about 63.95 nm (outermost layers) to about 64.75 nm (central layers), a span of about 0.8 nm. Matches the text. No fit uncertainty is given (P-17), but for a noise-free simulated profile the fit error is expected to be well below this span.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: the core is an almost cylindrical tube

**Check.** A radial variation of about 0.8 nm on R ≈ 64 nm (1.2%) is cylindrical for practical purposes, and Fig. 1(a–c) agrees. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: w "varies only slightly with depth"

**Claim (verbatim).** "The domain-wall width w, shown in Fig. 4(e), also varies only slightly with depth." (Sec. III B, p. 7)

**Internal evidence.** Fig. 4(e), read at 250 dpi, shows w ≈ 6.0 nm in the two central layers, rising through about 6.5, 7.6 and 9.0 nm to about 10.2 nm in the outermost layers. The span is about 4 nm, a factor of about 1.7, or about ±25% around the layer average of 7.8 nm (Fig. 5c at D = 0). That is a larger relative variation than any other fitted quantity except γ, and five times the absolute variation of R, which the text describes as "varying by less than 1 nm". The word "also" groups w with R as nearly constant, and the figure does not support that grouping. The paper's own next sentence calls it a "small modulation".

**Literature.** For a dipolar-twisted wall, Legrand et al. find that the Néel parts at top and bottom "extend over a larger width" than the central Bloch part, with widths that "vary significantly, by more than a factor of 2" [C-005]. Lemesh and Beach report the same pattern: Néel surface walls with "larger ∆" and Bloch middle layers "with smaller ∆" [C-004]. The simulated variation is therefore physical and expected, and it is of the size those works call significant.

**Alternatives.** Part of the surface-layer increase could come from fitting a constant-helicity, axisymmetric ansatz in layers where γ is far from π/2 (see C-08). That would make the variation an artefact rather than smaller, and does not rescue "slightly".

**Standard practice.** Stating the range of w(z) numerically would have avoided the issue (P-3).

**Strongest reading.** w(z) varies smoothly and symmetrically, by a factor of about 1.7 between the central and the surface layers, much more than R does.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e), Fig. 5(c); C-005; C-004
- **Would settle it:** a table of fitted w(z) with fit uncertainties, and a statement of the range in the text.

### C-04: the w(z) modulation comes from surface charges modifying the effective anisotropy

**Claim (verbatim).** "The small modulation arises because the demagnetizing field is depth-dependent: near the film surfaces the perpendicular magnetization generates magnetic surface charges whose stray field slightly modifies the effective anisotropy and hence the wall width" (Sec. III B, p. 7)

**Internal evidence.** The paper gives this mechanism without a calculation, a field map or a test (e.g. comparing w(z) with the local demagnetising field, or a run with the surface charges suppressed). That the variation is magnetostatic in origin follows from the model: at D = 0 the exchange, anisotropy and Zeeman terms do not depend on depth, so only the demagnetising field can produce it. The specific route, through a change in effective anisotropy by surface charges, is not shown.

**Literature.** The cited and established theory gives a different route. Lemesh and Beach: "The stray fields tend to increase (decrease) ∆ when they are parallel (antiparallel) to the DW magnetization, hence leading to the observed thickness-dependent ∆" [C-004]. Legrand et al. tie the width difference to the Néel versus Bloch character of the wall in each layer [C-005]. In both, the width variation goes with the wall's helicity (the volume and surface charges of the wall itself), not with an anisotropy change from the domains' surface charges.

**Alternatives.** (1) The wall-charge mechanism of [C-004]/[C-005], which correlates w with γ(z). (2) A fit artefact in the surface layers (C-08). Neither is excluded.

**Standard practice.** P-23: compare with existing analytical theory of twisted walls. The paper cites [30]–[33] in the introduction but does not compare w(z) with them.

**Strongest reading.** The w(z) variation is magnetostatic in origin. The specific mechanism stated is not demonstrated and is not the one the cited theory gives.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B; C-004; C-005
- **Would settle it:** a plot of the layer-resolved demagnetising field at the wall against w(z) and γ(z), or a comparison with the Lemesh–Beach model for this film.

### C-05: γ changes by about 3π/4 between the surfaces at D = 0

**Claim (verbatim).** "Despite D = 0, γ varies smoothly across the film and changes by approximately 3π/4 between the two surfaces." (Sec. III B, p. 7)

**Internal evidence.** Fig. 4(f) shows γ rising monotonically from about 0.12π (z = 2.5 nm) to about 0.9π (z = 47.5 nm), passing π/2 near the centre. The span is about 0.78π, consistent with "approximately 3π/4". The profile is antisymmetric about the centre, as symmetry requires at D = 0. No fit uncertainty is given, and the span depends on how well the outermost 5 nm layers are resolved (A-05).

**Literature.** The pattern, opposite-chirality Néel-like surfaces and a Bloch-like centre at D = 0, is what Lemesh and Beach find: "When the DMI constant D = 0, the DWs in the top and the bottom layers have Néel profile with opposite chiralities" [C-004]; Legrand et al. agree [C-005]. The span below π fits a 50 nm film whose outer layer centres sit 2.5 nm inside the surfaces.

**Alternatives.** Mesh coarseness along z could change the surface values and hence the span. It would not remove the twist, which is required by symmetry and magnetostatics.

**Standard practice.** P-17, P-19: fit uncertainties and a z-refinement check would fix the number. Optional for the qualitative claim, needed for the 3π/4 value. The claim says "approximately", which fits the evidence.

**Strongest reading.** As written, for this mesh.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); C-004; C-005

### C-06: Bloch-like interior, increasingly radial towards the surfaces

**Check.** Fig. 4(f) shows γ ≈ π/2 at the centre, approaching 0 and π at the two surfaces. This is the established hybrid-wall structure [C-004], [C-005]. Ref. [58] [C-012, unverified], cited for the radial Néel component, was not opened; the verdict does not rest on it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: the helicity twist is driven by the depth-dependent demagnetising field

**Claim (verbatim).** "Layer-resolved fitting shows that the type 1 bubble has an almost cylindrical core but a helicity that twists through the film thickness, driven by the depth-dependent demagnetising field." (Abstract)

**Internal evidence.** With D = 0, the only energy term in Eq. (2) that couples the in-plane wall direction to depth is the demagnetising field. Exchange, uniaxial anisotropy and the perpendicular Zeeman field are invariant under a uniform rotation of the in-plane wall moment. Any depth dependence of γ in the model must therefore come from magnetostatics. The single-cell model, which cannot vary through z, shows γ ≈ π/2 at D = 0 (Fig. 7c), a useful null.

**Literature.** Lemesh and Beach show that surface–volume stray fields act as "a chiral magnetostatic interaction that promotes homochiral textures within each individual layer, even in the absence of DMI" and produce exactly this twist [C-004]. Legrand et al. find the same in multilayers [C-005].

**Alternatives.** A numerical artefact (mesh along z) could change the amount of twist but not its existence or cause.

**Standard practice.** Adequate. The cause is fixed by the structure of the model, and the result agrees with established theory.

**Strongest reading.** As written (cylindrical core: C-02; twist: C-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 4(d,f), Fig. 7(c); C-004; C-005

### C-08: the ansatz is adequate and supports extraction of γ

**Claim (verbatim).** "the ansatz provides an adequate description of the simulated texture. In particular, the nonzero my component in Fig. 4(b) is reproduced well, supporting the extraction of the helicity γ from the fit." (Sec. III B, p. 7)

**Internal evidence.** The fit is shown only for the central layer (z = 22.5 nm) in Fig. 4(a–c): my and mz agree closely, and mx shows the visible deviation the paper notes (sim peak ≈ ±0.18, fit narrower near the wall). Fits for the surface layers are not shown, although there γ is far from π/2, the wall is widest, and a twisted wall is least like the constant-helicity ansatz within a layer. No residuals, fit uncertainties or parameter correlations are given (P-16, P-17). The fit uses one line, y = 0, so it relies on axisymmetry, which is reasonable for the type 1 state (Fig. 1).

**Literature.** Not needed.

**Alternatives.** In the outer layers the ansatz could bias w and γ (C-03, C-05). The mx ∝ cos γ, my ∝ sin γ structure of Eq. (7) does make γ well determined wherever both components are clearly non-zero, which is the case off-centre.

**Standard practice.** P-15 to P-17: show fits and residuals for representative layers, including the surfaces, and give parameter uncertainties.

**Strongest reading.** The ansatz describes the central layer well, and γ is well determined there. Adequacy in the surface layers is plausible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a–c)
- **Would settle it:** fit overlays and residuals for the z = 2.5 nm and 47.5 nm layers, with parameter uncertainties.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-07 (H-03 via the abstract)
- Registry changes made in this phase: none
