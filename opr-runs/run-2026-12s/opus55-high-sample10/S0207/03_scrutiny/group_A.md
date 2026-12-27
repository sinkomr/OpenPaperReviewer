# Phase 3: Group A — Samples and characterization

Passages re-read: p. 3 (sample preparation, Fig. 1 discussion), Fig. 1 and caption (p. 4), at 300 dpi.

### A-01: Py(20 nm)/NiO(200 nm) deposition

**Check.** Standard dc and rf magnetron sputtering is described; thicknesses are nominal and their calibration (rate, XRR, profilometry) is not stated (P-5). The NiO thickness matters to the C-08 argument only through an exponential with a decay length of ~10 nm, so a nominal value is sufficient there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard deposition is described; thicknesses are nominal, with calibration unstated, which no conclusion depends on.

### A-02: native SiO2 "approximately 200 nm thick"

**Claim (verbatim).** "Due to natural oxidation, the substrates possess a native SiO 2 surface layer approximately 200 nm thick." (p. 3)

**Internal evidence.** No measurement (ellipsometry, XRR, cross-section) is shown or cited. The Si peak in Fig. 1b and the Si signal in Fig. 1c say nothing about oxide thickness.

**Literature.** No source is cited. A native oxide grown by natural oxidation at room temperature is usually reported at the nanometre scale, far below 200 nm; that is the reviewer's recollection of the field, not verified in this run, and is not the basis of the verdict.

**Alternatives.** The substrate may be a thermally oxidised wafer, for which 200 nm is a common thickness; then the value may be right and "natural oxidation" the wrong description.

**Standard practice.** Substrate oxide thickness is normally given from the wafer specification or measured (P-3).

**Strongest reading.** The substrate carries an SiO2 layer of unstated origin whose thickness is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, asserted without measurement or source
- **Would settle it:** the wafer specification or an ellipsometry measurement of the oxide thickness.
- **Summary:** A 200 nm oxide attributed to natural oxidation is asserted without measurement or source; no conclusion depends on it.

### A-03: polycrystalline NiO with preferred (111) orientation

**Check.** Fig. 1b shows NiO (111), (200), (220), (311), (222) and (400) reflections at the expected 2θ positions, with (111) the strongest (≈33 counts/s) and (200) next (≈24 counts/s). Several reflections present means polycrystalline; (111) dominance indicates a (111) preference. The degree of texture (rocking curve, pole figure, comparison with a powder intensity ratio) is not quantified, so "preferred" is as far as the data go. XRD geometry and instrument are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1b shows multiple NiO reflections with (111) strongest, consistent with polycrystalline NiO with a (111) preference.

### A-04: strong O and Ni peaks

**Check.** The Fig. 1c inset table, legible at 300 dpi, lists Ni ≈46.1, O ≈25.7, Si ≈24.6, C ≈3.6 and Fe ≈0.1 weight %, and the Ni and O peaks are labelled. The perspective rendering makes the spectrum axes unreadable, but the statement about Ni and O stands on the table.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The EDS table in Fig. 1c shows Ni and O as the main film elements.

### A-05: weak Fe attributed to EDS sensitivity below ~10%

**Claim (verbatim).** "The iron signal is weak and barely detectable, consistent with the limited sensitivity of EDS for elements with concentrations below approximately 10%." (p. 3)

**Internal evidence.** The observation (Fe ≈0.1 wt%) is in Fig. 1c. The explanation is asserted without source. Estimate from the nominal stack (reviewer's calculation, with assumed densities ρ(Py) ≈ 8.7 g/cm³, ρ(NiO) ≈ 6.7 g/cm³ and Py ≈ 19 wt% Fe, and assuming the beam samples the whole film): Fe areal mass ∝ 8.7 × 20 nm × 0.19 ≈ 33; Ni ∝ 6.7 × 200 × 0.79 + 8.7 × 20 × 0.81 ≈ 1200; Fe/Ni ≈ 2.8%, so Fe ≈ 1.3 wt% if Ni ≈ 46 wt%. The reported 0.1 wt% is about ten times lower; with a beam that does not reach the buried Py fully it could be lower still. The estimate depends on beam energy, which is not stated.

**Literature.** No source is cited for a ~10% sensitivity limit.

**Alternatives.** The Fe signal is attenuated because the Py lies 200 nm below the surface, a geometric effect, not a concentration threshold.

**Standard practice.** An EDS of a Py-only reference, or a thin-film quantification, would show whether the Fe signal is what the stack predicts.

**Strongest reading.** Fe is weak in the EDS of the bilayer, as expected for a buried 20 nm layer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 1c inset table
- **Would settle it:** an EDS spectrum of the Py-only film under the same beam conditions.
- **Summary:** Weak Fe is observed, but the ~10% EDS sensitivity limit offered to explain it is asserted without source.

### A-06: exchange-bias loop shift

**Check.** Fig. 1d, read at 300 dpi: the Py loop switches at ≈ −0.016 and +0.016 kOe (centred at zero within ±0.003 kOe); the Py/NiO loop switches at ≈ +0.037 and +0.067 kOe, a shift H_EB ≈ +0.052 ± 0.004 kOe with similar coercivity. A loop shift relative to a single Py film is the standard signature of exchange bias, which requires antiferromagnetic order in NiO at least near the interface at room temperature. No uncertainty or training effect is reported (P-3), which the claim does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1d shows a ≈50 Oe loop shift of Py/NiO against a centred Py loop, the standard exchange-bias signature.

### A-07: NiO "well textured" with "robust antiferromagnetic behavior"

**Claim (verbatim).** "Together, the structural, compositional, and magneto-optical measurements presented in Fig. 1 confirm that the NiO layers are well textured and exhibit robust antiferromagnetic behavior." (p. 3)

**Internal evidence.** A-03 establishes a (111) preference without quantifying texture; A-06 establishes room-temperature exchange bias of ≈50 Oe. Exchange bias probes AF order at the Py/NiO interface; it does not show that the full 200 nm of NiO is ordered or how its domains are arranged, which is what the later argument (a "macroscopic AF arrangement", p. 3; "well-textured antiferromagnetic NiO", p. 8) needs. EDS (A-04) shows composition, not order.

**Literature.** Not needed beyond the standard reading of exchange bias.

**Alternatives.** None needed for the narrower reading.

**Standard practice.** Texture is usually quantified by rocking curve or pole figure; bulk AF order by neutron diffraction, X-ray magnetic linear dichroism, or the 2M Raman band itself (which the paper does show in Fig. 4a).

**Strongest reading.** The NiO is polycrystalline with a (111) preference, and AF order at the interface is sufficient for ≈50 Oe of exchange bias at room temperature. The 2M band in Fig. 4a is further evidence of AF correlations in the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 1d, Fig. 4a
- **Would settle it:** an XRD rocking curve or pole figure for texture, and a measure of AF order through the NiO thickness.
- **Summary:** Fig. 1 shows (111)-preferred polycrystalline NiO and interfacial AF order; "well textured" and "robust" are not quantified.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (C-08), A-06 (E-01 discussion)
- Registry changes made in this phase: none
