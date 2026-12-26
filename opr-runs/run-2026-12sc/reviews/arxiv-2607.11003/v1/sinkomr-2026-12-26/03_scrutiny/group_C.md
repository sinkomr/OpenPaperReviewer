# Phase 3: Group C, Neutron reflectometry

### C-01: NR: epitaxy and sharp interfaces

**Claim (verbatim).** "the NR data confirm high-quality epitaxial growth with sharp interfaces" (Results, p. 5)

**Internal evidence.** Specular reflectivity probes the depth profile of scattering length density; it does not measure crystal registry. Fitted buried roughnesses are 1.9 ± 2.8 and 3.7 ± 0.9 nm.

**Strongest reading.** The trilayer has distinct layers with interface widths of a few nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 6, roughness values
- **Would settle it:** STEM of the interfaces.
- **Summary:** Specular NR resolves a layered structure but says nothing about epitaxy, and one interface is several nm wide.

### C-02: NR thicknesses and SLDs

**Claim (verbatim).** "The thicknesses and SLD values are as expected YBCO (∼ 140 nm, SLD = 4.6 × 10−4 Å−2 ), BTO ~80 nm" (Results, pp. 5-6, Fig. 3b)

**Internal evidence.** In Fig. 3b the BTO layer runs from about 1420 to 1925 Å, about 50 nm; the text says about 80 nm and the growth section 90 nm (p. 3). The text's BTO SLD is 3.2; the plot shows 3.0. Units are printed as 10⁻⁴ Å⁻² (p. 5) and Å⁻² (p. 6) where the axis says 10⁻⁶ Å⁻². The layer labelled STO is fitted at about 2.85 × 10⁻⁶ Å⁻².

**Literature.** From tabulated coherent scattering lengths [C-015] and bulk cell volumes, SrTiO3 has SLD 3.54 × 10⁻⁶, BaTiO3 2.97 × 10⁻⁶ and YBa2Cu3O7 4.71 × 10⁻⁶ Å⁻². The substrate value is therefore 19% low, far outside any density uncertainty of a single crystal.

**Alternatives.** The substrate label or plot could be wrong, or the fit may let the substrate SLD float to absorb a resolution, footprint or normalisation error. The paper describes no fit model, so these cannot be told apart.

**Strongest reading.** The data are fitted by a three-film stack with YBCO layers of roughly 135-150 nm; the BTO thickness is uncertain between 50 and 90 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: p. 3; C-015
- **Would settle it:** Publish the fit table (thickness, SLD, roughness, uncertainties, χ²) with the substrate SLD fixed to 3.54 × 10⁻⁶ Å⁻².
- **Summary:** The plotted BTO layer is about 50 nm, not 80 nm (growth value 90 nm), the units are wrong and the substrate SLD is far from STO.

### C-03: Kiessig fringes and surface roughness

**Claim (verbatim).** "The reflectivity curves exhibit clear Kiessig fringes to 𝑄 ≈ 0.045 Å−1 , indicating low surface roughness (1.2 nm)." (Results, p. 6, Fig. 3a)

**Internal evidence.** Oscillations in Fig. 3a are resolved up to about 0.033 Å⁻¹; above 0.035 Å⁻¹ the points scatter with large error bars. The range ends near 0.044 Å⁻¹. AFM gives 2.31 nm RMS for the trilayer surface; the two probe different lateral scales, but the difference is not discussed.

**Strongest reading.** Fringes are seen to about 0.033 Å⁻¹ and the fit uses a surface roughness of 1.2 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: p. 5, AFM 2.31 nm
- **Would settle it:** Longer counting at a higher-angle setting and a stated roughness uncertainty.
- **Summary:** Fringes are visible to about 0.033 Å⁻¹ only, and the 1.2 nm does not match the AFM value of 2.31 nm.

### C-04: bottom-layer SLD and δ

**Claim (verbatim).** "The fitted SLD values for the bottom YBCO layer is 4.63 ± 0.02 Å−2 , close to the values of optimally doped YBCO (𝛿 ≈ 0.1)." (Results, p. 6)

**Internal evidence.** Stated without the fit model; units omit 10⁻⁶.

**Literature.** With tabulated scattering lengths [C-015] and a 173.3 Å³ cell, δ = 0.1 gives 4.68 × 10⁻⁶ Å⁻² and 4.63 corresponds to δ ≈ 0.24 (±0.06 from ±0.02 alone).

**Alternatives.** Film density or cation stoichiometry shift SLD as much as oxygen does; the substrate SLD (C-02) suggests an unresolved systematic.

**Strongest reading.** The bottom-layer SLD is within a few per cent of the YBCO value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-015
- **Would settle it:** The fit with a correct substrate SLD and a sensitivity analysis on density.
- **Summary:** 4.63 is below the value computed for δ = 0.1 (4.68) and the fit's absolute scale is in doubt.

### C-05: top-layer δ

**Claim (verbatim).** "For the top layer grown on BTO the SLD is marginally reduced to 4.52 ± 0.03 Å−2 , implying a larger (𝛿 ≈ 0.45), in agreement with the XRD." (Results, p. 6)

**Internal evidence.** No conversion from SLD to δ is given. XRD reports a single c for both YBCO layers (11.713 Å), so it cannot show that only the top layer is deficient.

**Literature.** With the numbers of C-04, 4.52 corresponds to δ ≈ 0.57 (±0.09) at full crystal density, and a 1% lower film density alone gives the same drop as δ ≈ 0.14 [C-015]. In crystals c is 11.763 Å at 6+x = 6.45 and 11.783 Å at 6.35, and c = 11.713 Å gives p ≈ 0.14 by the c-to-p relation of [C-008], near optimal doping.

**Reply from the paper.** Relative to the bottom layer taken as δ = 0.1, the SLD difference of 0.11 × 10⁻⁶ Å⁻² gives δ ≈ 0.43 (0.11/0.335 per unit δ, added to 0.1), close to the quoted 0.45, and a common scale error would cancel. This assumes equal density and cation content in the two layers, which is not shown, and the XRD value still does not correspond to δ = 0.45.

**Alternatives.** Lower density, cation off-stoichiometry or roughness-averaging in the top layer; a fit systematic (C-02).

**Strongest reading.** The fit gives the top YBCO layer an SLD about 2% below the bottom one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: p. 4; C-008; C-015
- **Would settle it:** Oxygen K-edge or Cu L-edge XAS, or EELS, layer by layer; or NR with polarised or isotope-exchanged contrast.
- **Summary:** The δ value rests on an uncalibrated SLD model, and XRD gives one c value that does not correspond to δ = 0.45.

### C-06: buried roughness values

**Claim (verbatim).** "buried FE/SC interface roughnesses of 1.9 ± 2.8 nm and 3.7 ± 0.9 nm were determined for the bottom and top interfaces respectively" (Results, p. 6)

**Check.** The stated uncertainty of the lower interface exceeds its value, so it is not determined. The upper value is resolved at about 4σ. No fit details are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** A fit with stated parameter correlations.
- **Summary:** The first value is consistent with anything from 0 to about 5 nm.

### C-07: low buried-interface roughness

**Claim (verbatim).** "Neutron reflectometry measurements show low roughness parameters for the buried interfaces" (Abstract)

**Internal evidence.** The body gives 1.9 ± 2.8 nm and 3.7 ± 0.9 nm and calls the roughness "moderate" (p. 6). 3.7 nm is about three YBCO unit cells and larger than the top-surface value of 1.2 nm.

**Alternatives.** Not applicable.

**Standard practice.** Fit parameters with correlations (P-13).

**Strongest reading.** Both buried interfaces are resolved, with widths of a few nm; the upper one is about 3.7 nm rough.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** The NR fit table, or cross-sectional STEM.
- **Summary:** One buried roughness is unconstrained and the other, 3.7 nm, is called moderate by the paper itself.

### C-08: film quality close to ideal

**Claim (verbatim).** "The neutron reflectometry shows that the film quality is close to ideal" (Results, p. 6)

**Internal evidence.** "Ideal" is not defined; the substrate SLD anomaly and BTO thickness conflict (C-02) stand against it.

**Strongest reading.** See C-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: p. 6
- **Would settle it:** A stated criterion.
- **Summary:** No criterion for ideal is given and the fit has unexplained values.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
