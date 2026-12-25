# Group A: Films, strain and Hall response

### A-01: Crystalline CrSb films

**Check.** Fig. 2(a) shows atomic contrast and 2(b) streaks. Which film (pristine or strained) is imaged is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** A lattice image and streaky RHEED are shown, though the paper does not say which film they come from.

### A-02: XRD shift and c-axis expansion

**Claim (verbatim).** "the lattice constant along the c-axis increases from ∼ 0.2784 nm to ∼ 0.2851 nm calculated using Bragg’s law" (p. 2, Fig. 2c)

**Internal evidence.** Bragg with Cu K-alpha (0.15406 nm, assumed; the paper does not state it): d = 0.15406/(2 sin 16.065 deg) = 0.2784 nm; d = 0.15406/(2 sin 15.675 deg) = 0.2851 nm; ratio 1.024. The reflection is (0002), so c = 2d = 0.557 and 0.570 nm. The peaks are several degrees wide and no fit or uncertainty is given.

**Literature.** The reported bulk CrSb c is about 0.547 nm, and the relaxed or strained sputtered films of [C-011] have 0.549-0.551 nm. The film called pristine (0.557 nm) is therefore about 1.8% above bulk and the other about 4.2%.

**Alternatives.** A sample-height offset would move both film and substrate peaks; the Al2O3 peaks coincide, which argues against it.

**Standard practice.** Fitted peak positions with uncertainty would be normal (P-8).

**Strongest reading.** The interplanar spacing d(0002) differs by about 2.4% between the two films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2c; C-011
- **Would settle it:** Report c = 2d with fitted uncertainties and compare with bulk CrSb.
- **Summary:** The spacings and 2.4% ratio follow from the peaks, but they are d(0002) = c/2, not the lattice constant.

### A-03: Meaning of strained and pristine

**Claim (verbatim).** "lattice mismatch between them introduces a uniform yet substantial strain into the CrSb lattice" (p. 2)

**Internal evidence.** Fig. 2(c) shows Al2O3(0006) under both the pristine and the strained trace, and the text places the films on Al2O3. Nothing says what differs (buffer, temperature, thickness, composition). Substrate mismatch alone would act on both. No off-axis XRD or reciprocal-space map measures in-plane strain or its uniformity; the text itself says lateral strain is only "possible" from XRD.

**Literature.** The preprint related to [21] determines strain from conventional and off-axis XRD [C-003].

**Alternatives.** A difference in stoichiometry, defects, secondary phase or growth temperature would also move the peak and change transport; nothing excludes it.

**Standard practice.** Growth recipes for both films and in-plane lattice parameters (P-9, P-12).

**Strongest reading.** The two films have different out-of-plane spacings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2c
- **Would settle it:** Growth parameters of both films plus reciprocal-space maps.
- **Summary:** Both films are on Al2O3, no growth difference is given, and no in-plane lattice parameter or strain uniformity is measured.

### A-04: Strain tunes symmetry, keeps order

**Claim (verbatim).** "This strain engineering provides an effective approach to modify the crystal symmetry and spin-dependent electronic structure of CrSb while preserving its compensated antiferromagnetic order [21]" (p. 2)

**Internal evidence.** No magnetometry, neutron, XMCD or off-axis diffraction is shown. Out-of-plane expansion of a (0001) film does not by itself break any mirror.

**Literature.** Zhou et al. report crystal-symmetry control of CrSb order in films of other orientations and buffers [C-012]; the related preprint states that (0001) symmetry needs a distortion that breaks glide and magnetic mirrors [C-003]. A result on other films is not a measurement of these.

**Alternatives.** Uncompensated moments from defects would mimic the Hall signal.

**Standard practice.** Magnetization and in-plane structure on the same films.

**Strongest reading.** The cited work shows that suitable distortions of CrSb films can change their symmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003; C-012
- **Would settle it:** Off-axis XRD and magnetometry on both films.
- **Summary:** Neither a change of symmetry nor preserved compensation is measured for these films.

### A-05: Hall loop only in strained film

**Claim (verbatim).** "In pristine CrSb, the anomalous Hall resistance Rxy vanishes completely, consistent with the compensated nature of the altermagnetic state. In contrast, the strained CrSb exhibits a finite anomalous Hall response" (p. 2, Fig. 2d)

**Internal evidence.** Read from Fig. 2(d): the strained film goes from about -0.37 to +0.33 ohm with hysteresis near zero field; the pristine film is 0 within about 0.01 ohm. Temperature, current and subtraction of the linear Hall term are not stated.

**Literature.** Spontaneous AHE in symmetry-modified CrSb films has been reported [C-012].

**Alternatives.** A ferromagnetic secondary phase could give a similar loop; it is not tested. That concerns the interpretation (A-06), not the observation.

**Standard practice.** State temperature and processing (P-6).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Fig. 2d shows a flat trace for one film and a hysteretic step of about 0.35 ohm for the other.

### A-06: AHE taken to show lateral strain and SOC

**Claim (verbatim).** "the non-vanishing Rxy thus indicates the existence of lateral lattice strain and also the emergence of spin-orbit coupling" (p. 3)

**Internal evidence.** Uniform biaxial strain of a (0001) film keeps the sixfold-related mirrors, so anisotropic or shear distortion, or tilt, would be needed; none is measured. CrSb contains Sb and has spin-orbit coupling without strain; AHE shows that symmetry permits a Hall vector, not that the coupling has appeared.

**Literature.** The related preprint ties AHE to distortions that break glide and magnetic mirrors in specific orientations and reports no loop where a mirror survives [C-003].

**Alternatives.** Ferromagnetic or ferrimagnetic inclusions (Cr-rich phase), anisotropic defects, or a tilted Néel vector. None is excluded.

**Standard practice.** Magnetometry and in-plane XRD (P-12).

**Strongest reading.** The strained film has a time-reversal-odd Hall response that the other film lacks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3; C-003; C-012
- **Would settle it:** Off-axis XRD for anisotropic distortion, and magnetometry to bound ferromagnetic phases.
- **Summary:** A Hall loop does not measure strain, spin-orbit coupling does not newly emerge, and a secondary phase is not excluded.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06
- Registry changes made in this phase: none
