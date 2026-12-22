# Phase 3: Group B

### B-01: skyrmioniums in the disordered states

**Claim (verbatim).** "Disordered skyrmion states reveal metastable skyrmioniums" (Abstract; Results, p.3)

**Internal evidence.** One ring-like object, shown in Fig. 2 over a height of 72 nm and, presumably the same or a similar one, in Fig. 3. No count, survey, data-versus-model fit, second reconstruction or uncertainty is given.

**Literature.** The method's own description says no portion of the sample looks exactly like a reconstruction and many reconstructions fit [C-001]. In its phantom tests, recovered defect densities differ from the true ones by factors up to about 4 at the weight nearest the target magnetization (about 10 across all weights), though it judges agreement reasonable for two of three phantoms. The best reply is its statement that such a reconstruction contains the types of structures common within the sample; its phantoms score branching and segmentation densities only, and no count here shows skyrmioniums to be common.

**Alternatives.** (1) A non-unique solution of an under-determined fit: 128×128×512 voxels × 2 angles ≈ 1.7×10⁷ unknowns, against at most 231 images × 16 384 pixels ≈ 3.8×10⁶ intensities even if the two scans formed a full grid. (2) The regularizer (exchange, DMI, Zeeman) and the DM-curl seed favouring ring and stripe textures. (3) SANS over a 4 mm aperture (about 10⁹ times the reconstructed volume of 27 µm³) constrains statistical correlations, not one object. Nothing in the paper excludes these.

**Standard practice.** A demonstration needs repeated reconstructions from different seeds and weights, the fit to the data, and a phantom test containing and lacking the object (P-4, P-5, P-8, P-18).

**Strongest reading.** A free-energy-regularized reconstruction of the disordered 0.025 T data contains a ring-like texture with Q ≈ 0. That is a property of the model output; it does not show that the sample contains skyrmioniums.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp.3, 11-13, Figs. 2-3; C-001
- **Would settle it:** Repeated reconstructions with independent seeds and weights, plus digital phantoms with and without skyrmioniums at the same angles and noise, giving an occurrence rate that separates the two.
- **Summary:** One object in a non-unique regularized model does not show that the sample contains skyrmioniums.

### B-02: geometry of the reconstructed object

**Check.** Fig. 2a,b show nested mz = −0.5 contours and a ring texture, as described, for the reconstructed volume. The 72 nm height is about one tenth of the depth period that ±10° of rocking can resolve, 2π/(0.0052 Å⁻¹ × sin 10°) ≈ 700 nm, so its depth structure is not data-determined. The figure has no scale bar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p.11
- **Would settle it:** State the depth resolution and show which features survive it.
- **Summary:** Describes the model object; its shape along depth is below the resolution the angles allow.

### B-03: Q = 0

**Check.** A ring texture with the same magnetization at core and far field has Q = 0; the slice value of 0.006 agrees. This holds for the reconstructed object (existence is judged in B-01) and has no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the reconstructed ring geometry.

### B-04: width of the object

**Check.** Fig. 2c spans about 15 to 300 nm, about twice the 140 nm quoted skyrmion size. It is one object and one diameter; the edge of the object is not defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted width matches the statement.

### B-05: energy minima

**Check.** In Fig. 2c (300 dpi crop) the lowest free energy is about −0.47 near 172 nm, with shallower minima near 28, 86 and 257 nm (±0.02). The global minimum is visible. No mz profile is overlaid, so the link to polarity reversal cannot be checked; the axis has no unit. The free energy is also the regularizer used to build the reconstruction [C-001], so it is not independent evidence (P-20).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** Overlay mz(x) and give units.
- **Summary:** Minima are visible; their link to reversal is not shown and the energy is the fit's own prior.

### B-06: symmetric double peaks

**Check.** Maxima read at about 57, 129 and 228 nm (−0.18, −0.16, −0.15) around the minimum at 172 nm: offsets of −115, −43 and +56 nm. The profile has three maxima and is not evidently symmetric about the core.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Plot against distance from the core, averaged over azimuth.
- **Summary:** The peaks exist but are not evidently symmetric.

### B-07: only in the 0.025 T disordered state

**Check.** No survey of the other states, count or search criterion is shown. The introduction says bundles are observed throughout the reconstructions (p.2), which reads differently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp.2, 7
- **Would settle it:** A table of occurrences per state per volume.
- **Summary:** No counts across states support uniqueness, and p.2 reads differently.

### B-08: bound meron-antimeron pairs as a new object

**Claim (verbatim).** "bound meron-antimeron pairs (Supplementary Fig. 2)—structures which have not yet been observed in three dimensions, nor simulated for bulk systems." (Results, p.3)

**Internal evidence.** Supp. Fig. 2 shows one reconstructed example with blobs of emergent charge; no Q of the bundle or of its halves is given.

**Literature.** [21] already reports bimerons and elongated structures in bulk reconstructions of this material class [C-001]; whether a bound Q = 0 pair was reported there is not stated.

**Alternatives.** The same non-uniqueness, regularizer and resolution explanations as B-01; an elongated, bent skyrmion cross-section can look like two half textures.

**Standard practice.** Needs quantified half charges, phantom recovery and repeated reconstructions (P-4, P-17, P-19).

**Strongest reading.** A reconstruction contains a hairpin-like texture that can be read as a meron pair.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: p.3, Supp. Fig. 2; C-001
- **Would settle it:** The tests of B-01, with the charge of each half computed over a stated region.
- **Summary:** The object is not shown to exist in the sample, so neither is its novelty.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: B-01 reworded to the abstract's statement about the states
