# Group B: Method and model

### B-01: Joint inference shares intensity information across the ring

**Claim (verbatim).** "Joint inference enables intensity information to be shared across the diffraction ring, meaning well-resolved spots can help constrain intensity distribution to inform decomposition in areas with high spot crowding [20, 21]." (p. 2)

**Internal evidence.** The model structure (Sec. 6.3, Eqs. 2-3) does share one lognormal-mixture intensity prior across all components in a ring, so the sharing itself is as described. That it helps crowded regions is asserted; no experiment compares the joint model with a per-region prior, a fixed oracle prior or a prior calibrated on a separate well-resolved pattern. Figs. 2-4 show recovery with the joint model only. The paper itself notes the model assumes "sparsely populated and densely populated regions are populated by spots with a common intensity distribution" (p. 7).

**Literature.** [21] (joint fitting for source deblending in astronomy; record matches, abstract read through Crossref in Phase 7, article not opened) is a plausible precedent (C-012). [20] is a chapter on mapping plastic deformation by EBSD in the Crossref record; it was not opened, and I could not see how it addresses joint inference over an intensity distribution. [18] (opened) estimates the intensity prior as a separate step from the data (C-004), which the paper says it extends.

**Alternatives.** Recovery in Figs. 2-4 could come from the spatial prior (ρ, α_c), the fixed Gaussian response widths, or the supplied intensity bounds, with the sharing contributing little; nothing excludes this.

**Standard practice.** An ablation (shared prior vs none) is normal for a stated mechanism (P-25). Not needed for the numerical results.

**Strongest reading.** A model with a shared intensity prior is implemented and recovers the true intensity histogram in the tested synthetic cases; the specific benefit of sharing is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 7, Figs. 2-4, Sec. 6.3; C-004, C-008
- **Would settle it:** the same synthetic patterns analysed with the shared prior replaced by a fixed oracle prior and by a per-sector prior.
- **Summary:** Sharing is implemented; its benefit is asserted, not isolated.

### B-02: Joint inference removes the need to prescribe intensity or grain-size expectation

**Claim (verbatim).** "Joint inference removes the need to prescribe fixed intensity or grain-size expectation before running analysis." (p. 6)

**Internal evidence.** The paper states that each population mean is uniform "over explicitly supplied bounds (m_min, m_max)" in log counts, the log-σ is bounded between log 0.24 and log 4.5, the spatial density uses "the supplied whole-ring recipe" ρ = 0.005 components per pixel with α_c = 1, and the background prior has fixed constants (Sec. 6.3, p. 10). The mean bounds "constrain population centers" (p. 10). Because intensity maps monotonically onto grain volume through C_h (Eq. 7), bounds on intensity populations are, in effect, bounds on the grain sizes that can be assigned. Which bounds were used for the synthetic or the experimental fits is not stated, and no test of sensitivity to them, to ρ or to α_c is shown. In the synthetic tests the true intensity range is known to the authors, so bounds chosen with that knowledge would favour recovery. The Discussion's companion claim that the framework reduces "the need for preliminary spot fitting or calibration scans" (p. 7) is likewise not tested.

**Literature.** [18] calibrates the intensity prior from a separate step and the paper says it removes that step; [18] does allow any prior information (C-004). [22] provides the unknown-number-of-components machinery (C-006, abstract).

**Alternatives.** The need for a *fixed* expectation is removed in that no single intensity value is imposed; a bounded, sampled expectation remains. The recovered results may depend on the bounds.

**Standard practice.** Sensitivity of results to priors and their bounds (P-10, P-8).

**Strongest reading.** The method does not need a point value for the intensity or size; it still needs bounds on the log-intensity population means, a spot-density recipe and fixed response parameters, whose influence on the result is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.3, p. 10 (bounds, recipe), Sec. 4.2 p. 7; C-004, C-006
- **Would settle it:** results for the Fig. 2 and Fig. 5 patterns with the (m_min, m_max) bounds widened by one and two orders of magnitude and with ρ and α_c varied.
- **Defence pass (Phase 7).** Strongest reply for the authors: the claim says "fixed" intensity or grain-size expectation, and no fixed value is imposed; the bounds are stated in the Methods ("Each m_h is uniform over explicitly supplied bounds (m_min, m_max)", Sec. 6.3, p. 10) and are described as constraining population centres, and the Discussion itself softens the related statement to "reducing the need for preliminary spot fitting or calibration scans" (p. 7). The review already conceded the literal point ("no single value is imposed"). Re-rated on the rubric's tests alone: the claim as written stands, the bounds are disclosed in the paper's own text, and what is missing (the bound values used and a sensitivity test) calls for a caveat and a missing uncertainty, after which the conclusion stands as written. The registry defines headline claims as those the title and abstract depend on; this sentence is in the Discussion (p. 6) and Sec. 3 (p. 7), and the abstract does not make it, so it is marked not headline (registry and block). Severity lowered from Major to Minor; passages: Sec. 6.3, p. 10 and Sec. 3, p. 7. The verdict stays Partially Supported because independence from the supplied bounds is not shown.
- **Summary:** No fixed value is prescribed, but supplied bounds and recipe constants remain and their influence is not shown.

### B-03: Convergence defined by the Monte Carlo standard error of the GSD

**Check.** The statement is a definition and is true as stated (Sec. 6.4). The criterion measures the sampling precision of the posterior-mean histogram from the draws taken (Jones et al. [28] is the source of fixed-width MCSE stopping, confirmed in C-005). It does not by itself show that the chain has explored the posterior: with two chains started from an empty and a non-empty catalog, a between-chain diagnostic (potential scale reduction, [Gelman & Rubin 1992; Vehtari et al. 2021], C-009, C-010) would be the standard complement, and none is reported. This is a limitation to note, not an error in the definition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True as a definition; it measures sampling precision, not between-chain agreement (noted for the synthesis).

### B-04: Intensity-to-volume-to-diameter conversion

**Claim (verbatim).** "The inferred full integrated intensities are converted to apparent component volumes using a reflection-specific volume/count coefficient, and then to spherical-equivalent diameters." (p. 8)

**Internal evidence.** The conversion is specified (Eqs. 7-8, a lookup table of C_h(V) from the partiality model of Kroon-Batenburg et al. [27]) and applied to synthetic data generated by the simulator with the same model for relative intensity ("Relative integrated intensity is proportional to equivalent grain volume, squared basis structure factor, polarization and excitation weight [27]", p. 9). Agreement in Figs. 2, 3, 4 and 6 therefore tests the sampler and the decomposition, not the physical validity of the volume-intensity relation: the forward and inverse relations are the same. For real data "the same intensity conversions" are used (p. 8), but the inputs C_h needs for the experiment (absolute flux calibration, structure factor with Ti in solid solution, the angular parameter B, the mosaic or divergence profile, exposure) are not given; the paper states that C_h is "external to component fitting and conditional on the exposure, reflection and calibration convention" (p. 12). The simulated flux (5.10848 × 10^6 photons/s) is not the nominal instrument flux given in [23] (about 10^8 photons/s at maximum source power, C-001), and the origin of the "calibrated response" is not described. The sensitivity of the diameter to these inputs is mild (D ∝ V^1/3: a 30 % volume error changes D by 9 %, a factor 2 by 26 %; calculation), so ordinary calibration errors cannot account for the 0.7 at.% discrepancy (a factor of roughly 7 in D is a factor of about 340 in V), but they would shift the whole distribution of a well-matched sample by several per cent. The only test against independent size data is the EBSD comparison in Fig. 5, where two of four samples agree qualitatively.

**Literature.** The partiality model of [27] is used in a regime the original paper (serial protein crystallography) was not built for; only the abstract of the source (Crossref record, C-002) could be read in this run; it confirms that [27] models partialities for still serial-crystallography data (lysozyme test) from mosaicity, beam divergence, wavelength dispersion and crystal size, but the equations were not read, so I cannot say whether they apply to stationary metal grains with a Kα doublet and a convergent beam. [23] describes the instrument, including the convergent beam (C-001).

**Alternatives.** Disagreement between XRD and EBSD sizes could come from the conversion (partiality, absorption, extinction in larger grains, grains that diffract at several excitation offsets), from component merging, or from the EBSD definition of a grain; the paper does not separate them.

**Standard practice.** An independent test of the volume-intensity relation: a sample with known, well-separated grains, or comparison with 3D grain volumes (HEDM/DCT), plus a propagated calibration uncertainty (P-4, P-15).

**Strongest reading.** In data generated with the same intensity model, the conversion returns the generating volumes to within the sampler's error for modes ≥ 6 µm; its validity for real foils is not tested independently of the EBSD comparison, and the experimental inputs are not stated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3 p. 8, Sec. 6.1 p. 9, Sec. 6.6 pp. 12-13, Fig. 5; C-001, C-002
- **Would settle it:** a measurement on a specimen with independently known grain volumes (3D HEDM or DCT map) analysed with the same C_h inputs, and an uncertainty propagation for flux, structure factor and B.
- **Defence pass (Phase 7).** Strongest reply for the authors: the conversion is specified (Eqs. 7-8) from a published partiality model, the synthetic study is meant to test the inference and not the physics, the physics is tested against EBSD in Fig. 5 where two foils agree, and D ∝ V^1/3 makes the diameter insensitive to calibration. The review already answers each point (same model in both directions; EBSD is the only independent test and agrees on two of four foils; the 9 % sensitivity calculation; inputs for the experimental conversion are not stated). The paper does not state the circularity as a limitation (p. 8 says the same conversions are reused). Severity re-rated on the rubric's tests: the conclusion that the method gives grain sizes in physical units needs an independent test and stated inputs it lacks, but survives in a narrower, qualitative form. Major retained; no change.
- **Summary:** Synthetic recovery uses the same model in both directions; no independent test of the real-data conversion, inputs unstated.

### B-05: Kα1:Kα2 flux 2:1

**Check.** A 2:1 intensity ratio is the usual approximation for a Kα doublet (from my recollection; no source is given in the paper). The doublet separation at the {1 1 1} ring is Δ(2θ) = 2 tan θ × Δλ/λ (≈ 2θ × Δλ/λ at this angle): with a = 0.3613 nm, d_111 = 0.2086 nm, θ = 7.05°, Δλ/λ = 0.866 % (0.51213 and 0.51656 Å), the splitting is 2.14 mrad, or 0.30 mm = 3.97 pixels at 138.98 mm in the small-angle form (4.2 pixels from R = L tan 2θ; Phase 7 recomputation), so the ratio matters for the shape of each spot pair in the synthetic and the experimental fits. [23] states that the instrument uses In Kα1 radiation (C-001); the paper's statement that the source emits both lines is not contradicted but not documented either.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard 2:1 doublet ratio, unreferenced; the doublet splits by about 4 pixels (4.0-4.2) on the {1 1 1} ring.

### B-06: Simulations match the instrument

**Check.** Against [23]: wavelength (In Kα1 24.21 keV, 0.512 Å: matches), pixel 75 µm (matches), nominal spot 250 µm (matches), specimens ~200 µm (matches). The flux used (5.10848 × 10^6 photons/s, "matching a calibrated response") differs from the nominal flux of about 1 × 10^8 photons/s in [23] by a factor of about 20; whether it is the same quantity (e.g. the flux in the diffracting spot at operating power) is not stated. The simulated 150 s exposure is also outside the "1-10 s" quoted for the instrument in the Discussion (F-02) and the 30 s used in the Cu-Ti study of [23] (C-001). The detector distance of 138.98 mm is not given in [23].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.2 p. 9; C-001
- **Would settle it:** the source of the 5.10848 × 10^6 photons/s value and the simulated count levels compared with those of the real Cu-Ti patterns.
- **Summary:** Geometry and detector match [23]; the flux and exposure differ without explanation.

### B-07: 510 µm is the maximum spot size of the instrument [23]

**Check.** The full text of [23] was read for beam parameters: it gives a nominal 250 µm spot from the 3.15 mrad convergence of the multilayer focusing optics and a calculation at 200 µm; it does not mention 510 µm, a maximum spot size, or a 370 µm spot (C-001). The paper's own experimental patterns use 370 µm (p. 5), so spot sizes above 250 µm are evidently available, but the number and its source are not supported by the cited paper. (The text of the PDF was searched and read, figures are not text-searchable, so this is not a check of every figure.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1 p. 3; C-001
- **Would settle it:** the instrument specification giving the largest spot size.
- **Summary:** The cited paper has no 510 µm figure; a simulation-setting detail.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
