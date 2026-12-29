# Group D: Point-contact spectroscopy and junction model

### D-01: Zero-bias peak emerges

**Claim (verbatim).** "a zero-bias conductance peak emerges inside the superconducting gap with further increasing GN" (Results, p. 6; Abstract; Fig. 4b,c)

**Internal evidence.** In Fig. 4c the in-gap feature first appears near GN ≈ 0.2 (2e²/h) at about +0.2 to +0.3 mV, with a fainter branch at about -0.2 mV in the d³I/dV³ map, and moves to zero bias only by GN ≈ 0.35-0.4. The low-conductance curves of Fig. 4b show the same maximum at positive bias. Above about 0.4 it stays at zero (Fig. 4e: a maximum of about 0.37 at both 0.57 and 0.73). The text reports only emergence of a zero-bias peak. In absolute terms the maximum lies below the high-bias conductance: it is a peak within a dip.

**Literature.** Not needed for the observation.

**Alternatives.** Stated under D-07.

**Standard practice.** Repeat on several contacts and tips, with approach and retraction (P-20). Data for one approach sequence are shown, with no statement of how many were measured.

**Strongest reading.** As written: with increasing GN a zero-bias peak emerges (Fig. 4c,e). It does so from a sub-gap maximum that first appears at finite bias; that history, which the text does not mention, bears on the origin of the peak and is judged under D-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** A zero-bias peak does emerge with increasing GN; its finite-bias onset counts against D-07, not this observation.

### D-02: Saturation and plateau

**Check.** Fig. 4e gives about 0.37 (2e²/h) at zero bias for both contact spectra, and Fig. 4d shows a flat ridge. The height above the surrounding dip shrinks as the background rises.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Summary:** The zero-bias conductance is about the same at 0.57 and 0.73.

### D-03: Choice of the p_z state

**Claim (verbatim).** "The strongly quasi-one-dimensional electronic structure, the observed V-shaped tunneling spectrum (Fig. 2), and previous microscopic calculations favor a line-nodal pz-wave state as a natural candidate" (Results, p. 6; Table 1)

**Internal evidence.** Table 1 lists the D3h representations correctly, including E'' (kxkz, kykz), whose members are also odd in kz.

**Literature.** RPA calculations find p_z leading for realistic parameters, with f-wave leading at strong Hund coupling [C-003, C-004].

**Alternatives.** Bulk band structure includes a three-dimensional band that carries much of the density of states [C-001], weakening the one-dimensionality argument; the V shape does not select p_z (B-03).

**Standard practice.** Compare all symmetry-allowed states against the data (P-17).

**Strongest reading.** p_z is a well-motivated theoretical candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; paper: Fig. 2b
- **Would settle it:** Calculated spectra for every representation in Table 1 compared with the data.
- **Summary:** The calculations favour p_z; the V shape and one-dimensionality do not add much.

### D-04: p_z gives a zero-bias peak along the chains

**Check.** A pair potential odd along the reflected trajectory gives a midgap state and a zero-bias peak [C-005], and Fig. 4f shows it in mixtures containing the 90° term. The same theory places the peak in the tunnelling regime as well, which bears on D-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; paper: Fig. 4f
- **Summary:** Standard Andreev bound-state theory gives this; the specific curves were not supplied.

### D-05: BTK fits quantitative

**Claim (verbatim).** "The BTK fits not only reproduce the zero-bias conductance peak, but also capture the experimental line shapes well (Fig. 4f), demonstrating that the observed spectra are quantitatively captured by the pz-wave pairing model" (Results, p. 6; Fig. 4e,f)

**Internal evidence.** Read from the panels at ±1.5 mV (reading uncertainty about 0.01, in 2e²/h): red, measured 0.73-0.78, calculated 0.535; black, 0.555-0.575 against 0.42; blue, 0.10 against 0.058. Zero-bias values agree (0.37 against 0.365). The calculated red and black curves have clear maxima at ±0.75 mV (0.61 and 0.47) where the measured contact curves have none. No parameters (Z, broadening, gap, temperature, band model), residuals or uncertainties are given.

**Literature.** Not needed.

**Alternatives.** A parallel channel or series resistance not in the model could account for the offset, but none is described.

**Standard practice.** Overlay data and fit on one axis, list parameters, report residuals (P-21).

**Strongest reading.** The model reproduces the zero-bias value and the qualitative dip-with-central-maximum shape, not the spectra quantitatively.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e, Fig. 4f
- **Would settle it:** Overlaid fits with all parameters, a single parameter set evolving with GN, and residuals.
- **Summary:** The calculated curves miss the high-bias conductance by about 25-45 % and have gap-edge peaks the contact data lack.

### D-06: Mixing weight and tilt

**Claim (verbatim).** "The fitted weight of G(V, 90∘) is relatively small, consistent with the modest tilt angle of the sample" (Results, p. 6; Discussion, p. 8; Fig. 4f)

**Internal evidence.** x is stated to be "an independent fitting parameter": 0 for the tunnelling curve and 0.19, 0.21 for two contact curves. No relation between x and a tilt of (9.5°, -3°) relative to the scanner axes is derived; an in-plane rotation relative to scanner axes is also not the same as an inclination of the surface.

**Literature.** The midgap state depends on the sign change along the specularly reflected trajectory [C-005]. At a flat interface parallel to the chains, reflection preserves kz, so the sign does not change.

**Alternatives.** x simply switches the peak on where the data have one.

**Standard practice.** Fix geometry independently or show that one x describes tunnelling and contact (P-21).

**Strongest reading.** A small admixture reproduces the central maximum phenomenologically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,f; C-005
- **Would settle it:** Measurements on a surface or step edge normal to the chains, where the geometry is known.
- **Summary:** x is free per curve, is zero in tunnelling on the same surface, and no calculation links it to the 9.5° tilt.

### D-07: Origin of the zero-energy peak

**Claim (verbatim).** "we demonstrate that this zero-energy peak originates from zero-energy Andreev bound states generated by the sign reversal of a pz-wave order parameter" (Abstract; Discussion, p. 7-8; Eqs. 1-5)

**Internal evidence.** (a) The feature appears at finite bias and moves to zero as the tip approaches (D-01); a midgap state from a sign change is pinned at zero. (b) It is absent in the tunnelling regime, where the theory gives a sharp peak: for a junction with transparency σN, a state from complete sign reversal gives G(0) ≈ 2 against a background σN. With the paper's x ≈ 0.2 at GN = 0.13 this estimate (single channel, no broadening) is G(0)/GN of about 3; the measured blue curve gives about 0.04. The paper's x = 0 there is a fit choice. (c) The tip approaches along the surface normal, perpendicular to the chains (Fig. 4a); specular reflection at that surface does not reverse kz.

**Literature.** Zero-bias peaks from p_x-type sign change are expected in tunnelling into an edge normal to the chains [C-005]. Point-contact zero-bias peaks that appear as tip pressure rises have been warned to be possible artefacts [C-011], and non-ballistic contacts can raise the zero-bias conductance through critical-current effects [C-012]. Sub-gap states that shift as a tip approaches a defect are reported in another system [C-013].

**Alternatives.** Tip-tuned impurity or defect bound states (fits the shift from finite bias); Josephson or multiple Andreev processes if the tip picks up superconducting material; heating or critical current in the contact; Kondo resonance. The paper offers that tip approach settles a stable contact with more chain-direction transport (Discussion), and that the sample tilt and unknown tip shape leave the injection direction open (Results). A side contact along the chains could explain why the peak is absent in tunnelling, but no measurement shows such a contact, and it does not explain the finite-bias onset. None is tested: no temperature or field dependence of the peak, no second tip or location, no normal-state spectrum. A sign change in kz is also shared by E'' singlet states (kxkz, kykz) in Table 1, so even a confirmed midgap state would not single out triplet p_z.

**Standard practice.** P-20, P-22.

**Strongest reading.** A midgap state of a kz-odd order parameter is one possible explanation of the central maximum at high junction conductance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c,e; C-005; C-011; C-012; C-013
- **Would settle it:** Temperature and field dependence of the peak, many contacts and tips, a test for a superconducting tip, and spectra at a surface normal to the chains.
- **Summary:** The peak starts off zero and is absent in tunnelling, and no control excludes impurity, Josephson or contact-regime origins.

### D-08: Similar states in UTe2 and UPt3

**Claim (verbatim).** "Similar zero-bias in-gap states have recently been reported in candidate spin-triplet superconductors UTe2 and UPt3, where they have been associated with unconventional surface Andreev states" (Discussion, p. 6-7)

**Internal evidence.** None; citation.

**Literature.** The UTe2 study used s-wave superconducting tips [C-006]. The UPt3 study concludes from its zero-bias Andreev state that UPt3 is spin-singlet with a chiral order parameter [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Say what each study concluded (P-13).

**Strongest reading.** Zero-energy surface states have been reported in both materials; this does not link them to triplet pairing here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** Restate with the probe and conclusion of each study.
- **Summary:** Both report zero-energy Andreev features, but with a superconducting tip in one and a spin-singlet conclusion in the other.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07
- Registry changes made in this phase: none
