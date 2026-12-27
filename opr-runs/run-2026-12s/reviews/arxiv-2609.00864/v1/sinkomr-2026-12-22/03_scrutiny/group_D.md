# Phase 3: Group D, surface acoustic waves and FEM

### D-01: SAW modes observed

**Check.** Figs. 7 and 8 show two or three peaks that follow dispersive branches below the bulk continuum, as expected for a slow layer on fast MgO.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8
- **Summary:** Branches are clear and follow FEM dispersion.

### D-02: Fig. 7 spectra at one wavevector

**Check.** Fig. 7a and 7b peaks match Fig. 8a,b at q=13.1. Fig. 7c peaks (≈7.15 and ≈10.15 GHz, ±0.15) do not: Fig. 8c has no point at 13.1, and at 12.9 µm⁻¹ the S3 frequencies are ≈7.75, 9.6 and 11.3 GHz. The 7c peaks coincide with Fig. 8c's q≈11.7 µm⁻¹ points (7.15, 10.2 GHz).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Fig. 8c
- **Would settle it:** State the incidence angle of the Fig. 7c spectrum.
- **Summary:** The S3 spectrum matches the q≈11.7 µm⁻¹ data, not the stated 13.1 µm⁻¹.

### D-03: 16% Rayleigh shift

**Claim (verbatim).** "W-buffered films exhibit a pronounced 16% reduction in Rayleigh SAW frequency compared to buffer-free films" (Abstract; Sec. 3.4; Conclusion)

**Internal evidence.** Lowest-branch marker centres from the embedded Fig. 8 images (±0.1 GHz), S3 against S1 interpolated to the S3 q: 7.9 µm⁻¹, 9%; 8.7, 8%; 9.6, 7%; 10.5, 12%; 11.7, 12%; 12.9, 13%; 14.5, 11% (mean about 10%). FEM curves give 10.5% (q=10), 12% (16.6), 13% (23). No q or pair is stated for 16%. Near 13 µm⁻¹, S1 exceeds S3 by about 15% of the S3 value, so 16% may be a percentage of the wrong base; as a reduction from S1 it is about 13%. Fig. 7a against 7c gives 22%, but 7c is not at 13.1 µm⁻¹ (D-02).

**Literature.** No outside source is needed.

**Alternatives.** A difference in q between the two samples changes the apparent reduction: ∂ln f/∂ln q is near 1, so 1 µm⁻¹ at 13 µm⁻¹ is about 7%. S3 was measured at different q values from S1.

**Standard practice.** Percentages between samples should be taken at the same q, with an uncertainty (P-3, P-16).

**Strongest reading.** W lowers the Rayleigh frequency clearly, by about 10% on average and 13% near 13 µm⁻¹ (7-13% over the measured range).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a,c; Figs. 7, 9
- **Would settle it:** Tabulate R-SAW frequencies of S1 and S3 at identical q, with the percentage at each.
- **Summary:** At matched q the reduction is 7-13% in data (about 13% near 13 µm⁻¹) and 10.5-13% in FEM; 16% is not reached as a reduction from S1.

### D-04: 3% Cr shift

**Check.** FEM curves give 3-4%, as the paper says. Matched data give 1-4% at 10.7-14.4 µm⁻¹ and about 0.5-11% over the whole range (median about 5%). No q is stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a,b
- **Would settle it:** State q and uncertainty for the percentage.
- **Summary:** 3% matches the FEM and the data near 13 µm⁻¹; data at other q range from about 0.5% to 11%.

### D-05: Velocity ordering

**Check.** At matched q in Fig. 8 the order S1 ≥ S2 > S3 holds apart from scatter. Fig. 9, which the sentence cites, plots against qh with undefined h; the points imply h = 50 nm for S1 and 65 nm for S2 and S3. At equal qh, S2 is not below S1 (at qh≈0.86, lowest branch ≈4.2 km/s S1, ≈4.3 km/s S2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Define h and compare velocities at equal q.
- **Summary:** True at matched q; Fig. 9 compares at qh with different h and does not show S2 below S1.

### D-06: FEM agreement

**Claim (verbatim).** "Finite-element simulations show excellent agreement with the experimental acoustic data." (Abstract; Sec. 3.4; Figs. 8, 9)

**Internal evidence.** Figs. 8 and 9 show measured points following three calculated branches, with no fitted parameters stated. Against marker centres and curves read from Fig. 8, the median difference is about 2% for S1 and S3 (largest 5%) and 5% for S2, where the largest are 4-8% at 18.7-20.4 µm⁻¹ (up to about 1.2 GHz, against a stated 0.07 GHz). No measure of fit is given.

**Literature.** Inputs are bulk or calculated constants; see D-09 for density.

**Alternatives.** Agreement within several percent can occur for more than one combination of thickness, density and stiffness, and the effects being compared (Cr, 3-5%) are of the same size as the residuals.

**Standard practice.** A goodness-of-fit measure and input sensitivity (P-4, P-17); mesh convergence is stated only as under 2%.

**Strongest reading.** The FEM reproduces the branches and the W downshift to a few percent for S1 and S3; agreement for S2 is looser, with differences as large as the Cr effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Give per-branch residuals with uncertainties and the sensitivity of the curves to density, elastic constants and thickness.
- **Summary:** Agreement is a few percent for S1 and S3; S2 differs by 5% typically and up to 8%, as large as or larger than the Cr effect, with no metric.

### D-07: Shift mechanism

**Claim (verbatim).** "primarily due to mass loading and acoustic impedance shifts" (Abstract; Conclusion)

**Internal evidence.** The FEM with a 15 nm W layer (ρ 19300 kg/m³, c44 159 GPa, so vT = sqrt(c44/ρ) ≈ 2.9 km/s against 4.0 km/s for the film and 6.6 km/s for MgO) reproduces most of the S3 shift. That attributes the shift to the added W layer. The Conclusion says FEM 'confirmed' mass loading and impedance as the primary cause; no parameter variation is shown.

**Literature.** A slow dense layer lowering surface-wave velocity is standard layered-media behaviour.

**Alternatives.** A buffer's loading (density times thickness) and elastic impedance are what a linear-elastic layer model contains. That model, with literature constants and no interface term, reproduces the S3 downshift (Fig. 8c), so no further mechanism is needed. The paper itself says the effect is not a density effect alone (Sec. 3.4).

**Standard practice.** Ranking density against stiffness would need a sensitivity study (P-7); the claim names both together, so it does not depend on that ranking.

**Strongest reading.** As written for the W shift: the buffer's added inertia and elastic contrast account for the downshift. No sensitivity study separates the two.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Sec. 2.3; Fig. 8c; Sec. 3.4
- **Would settle it:** (optional) Repeat the FEM varying one buffer property at a time.
- **Summary:** A layer model with the buffer's density, stiffness and thickness reproduces the W downshift; the claim names loading and impedance together.

### D-08: Phonons field independent

**Check.** Expected for surface phonons at these fields, but no phonon spectra at different fields are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Show p-p spectra at two fields.
- **Summary:** No field series of phonon spectra is shown.

### D-09: Film density and model inputs

**Claim (verbatim).** "Since an experimental density value for the present Co2FeGe thin films was not available, the Co2FeGe density was estimated using a composition-weighted rule-of-mixtures" (Sec. 2.3, Eq. (7))

**Internal evidence.** Eq. (7) averages element mass densities with 50:25:25 weights, giving 7749 kg/m³. With a = 5.712 Å (S1) and 4 formula units of Co2FeGe (246.3 g/mol) per cell, ρ = 4×246.3/(6.022e23 × (5.712e-8 cm)³) = 8.78 g/cm³. XRR was fitted for S1 and S3, which normally yields density, so the stated unavailability is not explained. The elastic constants are from calculation for ordered L21/XA material [C-005, not opened], while the films are reported as A2 and polycrystalline.

**Literature.** Vovk et al. 2021 [C-002] take 8.66 g/cm³ as the bulk value and fit 8.3 for room-temperature films; Popadiuk et al. [C-001] report 8.26 g/cm³ for a room-temperature film on MgO.

**Alternatives.** Porosity or oxide could lower density, but not to a value set by mixing elements; and neither is measured here.

**Standard practice.** Model inputs should come from the films or bracket them (P-4, P-17).

**Strongest reading.** The density is a rough estimate, which the paper says it is (Sec. 2.3); a 6-12% error changes the film's sound velocities by about 3-6%. The measured W downshift and the general agreement of Fig. 8 do not turn on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (7); Sec. 3.1; C-001; C-002
- **Would settle it:** Fit the XRR density of S1 and S3 (already measured) and rerun the FEM with it.
- **Summary:** 7749 kg/m³ is about 12% below the X-ray density from the paper's lattice parameter and 6-7% below XRR densities of related films.

### D-10: FEM convergence

**Check.** Stated criterion; no convergence data. It is adequate for the W shift but is close to the size of the Cr shift.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Show frequency against mesh size and substrate thickness.
- **Summary:** No convergence data are shown.

### D-11: Wavevector range and uncertainty

**Check.** Eq. (5) has a maximum 4π/(532 nm) = 23.6 µm⁻¹ at grazing incidence, so 24 is not reachable; the data run from about 5.9 to 21 µm⁻¹. The stated δq of 0.001 µm⁻¹ would need about 0.003° angular definition at normal incidence, far below a normal collection aperture.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5); Fig. 8
- **Would settle it:** Quote the measured q range and a δq that includes the collection aperture.
- **Summary:** 24 µm⁻¹ exceeds the geometric limit; the data stop near 21 µm⁻¹.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
