# Group B: Surface terminations and surface registry

Re-read: pp. 3–4, Fig. 2 (page 11 rendered at 110, 300 and 600 dpi; panels (d), (e), (f) cropped and enlarged). Distances in reciprocal space were measured by hand on the 300 dpi render against the printed 5 nm⁻¹ scale bars (≈148 px each); real-space spacings in Fig. 2(d) against the 2 nm bar.

**Geometry used below.** For a square lattice of period d, the first Bragg peaks sit at |q| = 1/d (the scale bars are in nm⁻¹ without 2π, since 1/0.33 nm ≈ 3.0 nm⁻¹ matches the square peaks). For a hexagonal lattice of constant a, the first Bragg peaks sit at |q| = 2/(√3 a); for NbS2 with a = 0.332 nm that is 3.48 nm⁻¹, i.e. a row spacing of 0.288 nm. Bulk values from [15]: SnS a = 0.5673, b = 0.5750 nm; NbS2 a = 0.3321, b = 0.5752 nm [C-001].

### B-01: Two regions with distinct heights and morphologies

**Check.** Fig. 2(a) shows a brighter, flatter region with vacancy-like pits and a lower region densely covered with protrusions; the line profile shows a step of ≈0.6 nm, about half the c repeat (≈1.17 nm), as expected between adjacent SnS and NbS2 terminations. Only one large-scale image is shown; how many cleaves or areas showed the same pattern is not stated (P-13), which is optional for this descriptive claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Adsorbate-like features are mobile sulfur atoms

**Claim (verbatim).** "…we speculate that these adsorbate-like features are mobile sulfur atoms due to their chemical activeness." (p. 3)

**Internal evidence.** None beyond appearance in Fig. 2(a). No bias-dependent imaging, no spectroscopy of the features, no evidence of mobility (repeated images), and no composition measurement.

**Literature.** None cited.

**Alternatives.** Residual-gas adsorbates, Sn or SnS clusters left by cleaving, or tip-induced debris would look the same. Nothing in the paper distinguishes them.

**Standard practice.** Identifying adsorbates by STM normally uses bias-dependent contrast, comparison with deliberate dosing, or calculations of simulated images. The paper labels the statement as speculation.

**Strongest reading.** The NbS2 termination carries a high density of adsorbate-like features of unknown identity.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2(a)
- **Would settle it:** bias-dependent imaging and time series of the same area, with tip-manipulation or dosing tests.

### B-03: Lower termination is NbS2, with lattice parameter ≈0.33 nm

**Claim (verbatim).** "…exhibits a well-defined sixfold-symmetric set of Bragg peaks, with a lattice parameter of approximately 0.33 nm. The periodicity and the sixfold symmetry are consistent with the lattice constant of the NbS2 sublayer. We therefore assign the lower termination to NbS2." (p. 3)

**Internal evidence.** Fig. 2(f) shows six clear Bragg peaks; the assignment to NbS2 by sixfold symmetry, together with the different morphology and the ≈0.6 nm step (B-01), is sound: the SnS layer has no sixfold lattice. The quoted lattice parameter does not follow from the figure as plotted: the six peaks sit at |q| ≈ 2.9–3.0 nm⁻¹ (≈87 px from the centre against 148 px per 5 nm⁻¹). For a hexagonal lattice this is a lattice constant of 2/(√3 × 2.95 nm⁻¹) ≈ 0.39 nm, or a row spacing of ≈0.34 nm. The real-space image Fig. 2(d) agrees: nearest-neighbour spacing along the horizontal rows reads ≈0.38 nm and the row separation ≈0.33 nm against the 2 nm bar. NbS2 has a = 0.332 nm [C-001], so either "0.33 nm" is the row spacing (and the lattice constant measured is ≈15% larger than NbS2's), or the image scale is ≈15% too large. The Fourier filter applied to Fig. 2(d) is not described (P-12, P-22), though the FFT is of the unfiltered image.

**Literature.** NbS2 lattice constant 0.3321 nm in this compound [C-001].

**Alternatives.** For the assignment: none plausible. For the number: scanner calibration error at 2 K, thermal drift, or confusion of row spacing with lattice constant. The paper reports no calibration (P-16).

**Standard practice.** STM lattice constants are normally quoted after calibrating the scanner on a reference lattice, or with the measured lattice used as internal calibration, and with an uncertainty (P-15, P-16).

**Strongest reading.** The lower termination is NbS2 (sixfold lattice, distinct morphology and step height); its lattice constant as measured in the paper's own scale is ≈0.38–0.39 nm, not 0.33 nm, so the scale or the reported number is off by ≈15%.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 2(f), p. 3; C-001
- **Would settle it:** the scanner calibration, and the lattice constant obtained from Fig. 2(f) with its uncertainty, stating whether 0.33 nm is a lattice constant or a row spacing.

### B-04: Upper termination is SnS (square lattice)

**Check.** Fig. 2(c) shows a square atomic pattern and Fig. 2(e) a fourfold set of dominant Bragg peaks at 90° to each other; only the rocksalt-type SnS layer has a near-square surface net, and the region is the higher, cleaner one in Fig. 2(a). The assignment is sound regardless of the calibration question in B-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Large SnS- and NbS2-terminated terraces

**Check.** Fig. 2(a) (≈100 nm field) shows terraces tens of nanometres across of both terminations, assigned as in B-03/B-04. One image is shown; "large" is reasonable on that scale.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: SnS-termination FFT: square peaks at 0.33 nm plus weaker NbS2 hexagonal peaks

**Claim (verbatim).** "…shows a dominant square set of Bragg peaks corresponding to a periodicity of 0.33 nm, together with a weaker set of sixfold Bragg peaks. As the latter appears identical to the Bragg peaks in Fig. 2(f), we thus associate them with the underlying NbS2 lattice." (p. 3)

**Internal evidence.** Fig. 2(e) does show four green-marked square peaks and six weaker magenta-marked peaks. Measured on the enlarged panel, both sets lie at the same radius, |q| ≈ 3.0 nm⁻¹ (square peaks ≈88–90 px, hexagonal ≈88–91 px from the centre; 148 px per 5 nm⁻¹), and the paper itself says one hexagonal pair coincides with a square pair. The hexagonal set has the same radius as in Fig. 2(f), so "identical to the Bragg peaks in Fig. 2(f)" holds. In the paper's scale, the square period is 1/3.0 nm⁻¹ ≈ 0.33 nm, as stated. But the same peaks, read as NbS2 (a = 0.332 nm, expected |q| = 3.48 nm⁻¹), imply the scale is ≈15% too large; with the NbS2 lattice as internal calibration the square period becomes ≈0.29 nm (√3/2 × 0.332 nm = 0.288 nm). Fig. 2(b)'s caption describes the 0.33 nm unit as "a characteristic Sn–S spacing"; the in-plane Sn–S distances in bulk are 0.274–0.301 nm [C-001], so 0.33 nm is outside the bulk range while 0.29 nm is inside it.

**Literature.** C-001 for lattice parameters and Sn–S distances.

**Alternatives.** Scanner calibration error (the same factor appears in Figs. 2(d), 2(f) and 2(e)); the paper gives no calibration.

**Standard practice.** Quoting a periodicity that is to be compared with bulk values at the 10–15% level requires a calibrated scale or an internal reference (P-16; T-IMAGE-ANALYSIS item 3).

**Strongest reading.** The SnS termination shows a square net whose Bragg peaks coincide in magnitude with those of the NbS2 lattice seen through it; its period is (√3/2) a_NbS2 ≈ 0.29 nm if NbS2 is used as the reference, and 0.33 nm only in an uncalibrated scale that makes NbS2 ≈15% too large.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e), Fig. 2(f), Fig. 2(b) caption, p. 3; C-001
- **Would settle it:** the ratio of the square-peak radius to the NbS2-peak radius in Fig. 2(e) with its uncertainty, and the scanner calibration.

### B-07: The 0.33 nm square unit is commensurate with the NbS2 lattice constant; the sublattices match along a new direction

**Claim (verbatim).** "We find that the smallest structural unit … with a periodicity of 0.33 nm, is commensurate with the lattice constant of the underlying NbS2 layer. One pair of these NbS2-related Bragg peaks is aligned with the 0.33 nm periodicity of the SnS surface lattice, indicating that the two sublattices match along a direction." (pp. 3–4)

**Internal evidence.** The claim requires the square period and the NbS2 lattice constant to be equal (both 0.33 nm). That is inconsistent with the paper's own Fig. 2(e): there the square peaks and the NbS2 peaks have the same |q|, and for a square lattice |q| = 1/d while for a hexagonal lattice |q| = 2/(√3 a). Equal |q| therefore means d = (√3/2) a ≈ 0.87 a, not d = a. What coincides in reciprocal space is the square period and the NbS2 *row spacing*, not the NbS2 lattice constant. This is exactly the bulk relation: NbS2's row spacing along b is b/2 = 0.2876 nm and SnS's b/2 = 0.2875 nm, so the SnS (0,2) and NbS2 (0,2) reflections coincide in the bulk structure, which is the commensurate b direction [C-001]. The other square pair (SnS a/2 = 0.2837 nm) differs in radius from the NbS2 set by only ≈1.3%, below what Fig. 2(e) can resolve. The Fig. 2(e) pattern is therefore what the bulk registry predicts, once the hexagonal geometry is taken into account.

**Literature.** C-001: lattices "match along the b and c axes"; b(SnS) = 5.750, b(NbS2) = 5.752 Å.

**Alternatives.** If the scale is correct and both peaks sets really correspond to 0.33 nm periodicities in the claimed sense, the hexagonal lattice would have a ≈ 0.38 nm and could not be NbS2, contradicting B-03. Either way the stated picture does not hold.

**Standard practice.** Registry claims from FFTs normally index every peak with a model and compare predicted and measured peak positions (P-4, P-5).

**Strongest reading.** One SnS square Bragg pair coincides with one NbS2 Bragg pair, which in the bulk structure corresponds to the commensurate b direction with matching row spacings of ≈0.288 nm.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e) (equal radii of square and hexagonal peaks; shared pair), pp. 3–4; C-001
- **Would settle it:** a quantitative indexing of Fig. 2(e) with the bulk model (simulated FFT of the bulk SnS-on-NbS2 surface) compared peak by peak with the measured radii and angles.

### B-08: Surface atomic registry differs from the bulk misfit structure (headline)

**Claim (verbatim).** "This is in stark contrast with the bulk misfit structure in Fig. 1, which shows a commensurate direction along b direction, and with a different matching periodicity of 0.57 nm [14–16]." (p. 4; Abstract: "where the surface atomic registry differs from the bulk misfit structure"; Conclusion: "the observed 0.33 nm square periodicity indicates a different misfit structure from the bulk counterpart")

**Internal evidence.** The contrast rests entirely on B-06 and B-07. The comparison sets a reciprocal-space coincidence of row spacings (≈0.29 nm in the NbS2-calibrated scale, 0.33 nm in the paper's scale) against the bulk lattice parameter b = 0.575 nm. The bulk structure's commensurate b direction itself produces a coinciding SnS/NbS2 Bragg pair at 2/b, i.e. a matching row spacing of b/2 ≈ 0.288 nm (B-07). So "a different matching periodicity" compares a second-order spacing with a first-order lattice parameter of the same commensurate direction. The other observations (square net, NbS2 peaks visible through it, one coincident pair) are all what the bulk registry predicts. The direction of the coincident pair relative to the crystal axes is not determined independently in the paper (no macroscopic orientation, no a-axis signature such as the 1.708 ratio of the a parameters). The ≈15% scale discrepancy (B-03) is the only quantity that differs from bulk, and the paper's own NbS2 lattice indicates it is a calibration matter.

**Literature.** C-001 gives the bulk lattice parameters and matching along b. The incommensurate a-axis ratio 5.673/3.321 = 1.708 would be the direct test: a surface in which SnS is commensurate with NbS2 along a would change this ratio, which the paper does not measure.

**Alternatives.** (i) Bulk-like registry seen with a miscalibrated scanner, which explains all of Fig. 2(c–f). (ii) A genuinely relaxed surface layer. Nothing in the paper distinguishes (ii) from (i).

**Standard practice.** A surface-reconstruction or relaxation claim normally needs calibrated lattice constants with uncertainties, indexing of all FFT peaks against bulk and relaxed models, and preferably a second method (LEED, surface X-ray diffraction, or DFT of the relaxed surface) (P-8, P-10, P-16). None is provided.

**Strongest reading.** The STM data show a square SnS surface net on top of a hexagonal NbS2 lattice with one coincident Bragg pair; these data are consistent with the bulk misfit registry and do not establish a different one.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 2(e), Fig. 2(f), pp. 3–4; C-001
- **Would settle it:** calibrated measurement of the a-axis ratio of the SnS and NbS2 lattices in Fig. 2(e) (bulk 1.708) and of both square periods, compared with a simulated FFT of the bulk surface.

### B-09: The difference is due to surface relaxation (headline)

**Claim (verbatim).** "We attribute the difference in the surface structure in the SnS termination to surface relaxation, because the SnS sublayer … adopts a distorted rocksalt-type configuration, which is energetically unfavorable and dynamically unstable in the absence of stabilizing constraints [19,20]." (p. 4)

**Internal evidence.** No measurement addresses relaxation (no height or bond-length analysis, no calculation of a relaxed surface). The explanation is offered for a difference that B-08 finds not established.

**Literature.** [19] finds bulk rocksalt SnS dynamically unstable [C-004]; this concerns bulk SnS polymorphs, not a SnS bilayer bonded to NbS2. [20] is a DFT study of the stability of (SnS)1+xNbS2 approximants, charge transfer and vacancies [C-003]; its abstract says nothing about surface relaxation of the SnS layer. Neither source, as read, addresses a cleaved SnS termination.

**Alternatives.** No difference from bulk (B-08); a relaxation that the STM data cannot reveal.

**Standard practice.** A relaxation claim would be supported by a slab calculation of the relaxed termination and comparison of predicted and measured lattice and corrugation.

**Strongest reading.** Bulk rocksalt SnS is unstable in isolation, which makes surface relaxation conceivable; nothing in the paper shows that it occurs.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: p. 4; C-003; C-004
- **Would settle it:** a DFT slab calculation of the SnS-terminated surface predicting the FFT pattern, compared with calibrated data.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (D-01), B-08 (F-01)
- Registry changes made in this phase: none
