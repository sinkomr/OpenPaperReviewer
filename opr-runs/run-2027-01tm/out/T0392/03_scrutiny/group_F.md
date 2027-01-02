# Group F: Calculations, conclusions and data

### F-01: The rendered surface shows these elements; inputs needed to reproduce it are only partly stated.

**Claim (verbatim).** "the calculated Fermi surface consists of strongly warped 2D sheets, an interconnected tubular pocket with open orbits along both the c and b directions, and ellipsoidal 3D pockets." (Sec. III, p. 5; Fig. 4(b))

**Internal evidence.** Fig. 4(b) shows open warped sheets, a connected pocket and lens-shaped pockets. Structure (experimental or relaxed) is not stated and no inputs are deposited; the calculation was not rerun here.

**Literature.** Refs. [3] and [8] report calculated surfaces with flat sheets and pockets [C-001, C-005].

**Alternatives.** Small pockets are sensitive to functional and EF.

**Standard practice.** State the structure used and deposit inputs (P-10).

**Strongest reading.** As written, as a calculation result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The rendered surface shows these elements; inputs needed to reproduce it are only partly stated.

### F-02: Peak positions and overall level of the interband response agree well for this kind of calculation.

**Claim (verbatim).** "Ab initio calculations closely match the experimental optical data" (Abstract)

**Internal evidence.** Read from Fig. 4(c),(d): main features line up. Amplitudes differ by about 20% at several places (c axis near 6 000 and 25 000 cm⁻¹) and by up to about 50% along a near 2 000-3 000 cm⁻¹. The temperature of the experimental curve, the Drude parameters added to the calculation and any scissor or scaling are not stated; no calculated ωp is compared.

**Literature.** Agreement at this level is usual for DFT optics.

**Alternatives.** The added Drude term cannot be counted as agreement, since its parameters are not given.

**Standard practice.** Report calculated ωp and the broadening and Drude inputs (P-10).

**Strongest reading.** As written for the interband spectrum; the low-energy part is not a test.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** Peak positions and overall level of the interband response agree well for this kind of calculation.

### F-03: Agreement of a and c optics with band theory supports the calculated structure but does not by itself fix its dimensionality.

**Claim (verbatim).** "and confirm a three-dimensional electronic structure." (Abstract; Sec. I)

**Internal evidence.** Only E∥a and E∥c and currents along a and c are measured; the stacking direction b, which separates 2D from 3D, is not probed. The agreement test is not shown to discriminate: no 2D or weakly coupled calculation is compared. The calculated surface (F-01) has open sheets and also 3D pockets.

**Literature.** Quantum oscillations find 3D pockets [C-005]; others report quasi-1D or quasi-2D character, including little ky dispersion of surface bands and a large b-axis resistivity [C-001, C-003].

**Alternatives.** The paper's calculation has a tubular pocket with open orbits along b and ellipsoidal pockets (p. 5), which supports three-dimensional dispersion in the model. The measurements do not test it: a strongly anisotropic, layered metal might reproduce in-plane spectra equally well.

**Standard practice.** b-axis transport or optics, or a calculation showing sensitivity of the a-c spectra to interlayer coupling (P-5).

**Strongest reading.** The calculated (three-dimensionally dispersing) band structure is compatible with the a-c optical data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Secs. II-III; C-001; C-003; C-005
- **Would settle it:** b-axis resistivity and reflectivity on the same crystals, or calculations with interlayer hopping switched off showing a visible difference in the a-c spectra.
- **Summary:** Agreement of a and c optics with band theory supports the calculated structure but does not by itself fix its dimensionality.

### F-04: The calculation the paper shows has open warped sheets normal to the chain axis, a usual signature of quasi-one-dimensional bands.

**Claim (verbatim).** "Neither in the calculation nor in the infrared measurements can one see any clear signatures of reduced dimensionality." (Sec. IV, pp. 5-6)

**Internal evidence.** The paper calls them 'strongly warped 2D sheets' that 'reflect a structural motif of tantalum and nickel polymer chains running along the a direction' (p. 5). Sheets roughly normal to ka are what chain-like (quasi-1D) bands give; warping measures the interchain coupling.

**Literature.** Xu et al. read the flatness of their calculated sheets as quasi-1D character [C-001].

**Alternatives.** Strong warping and additional 3D pockets do weaken the quasi-1D description; 'clear' is then a matter of degree that the paper does not quantify.

**Standard practice.** Quantify warping or velocity anisotropy (P-10).

**Strongest reading.** The infrared data show no distinct low-dimensional signature; the calculation shows mixed character.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4b; C-001
- **Would settle it:** Report calculated ωp² tensor (a, b, c) and the warping of the sheets.
- **Summary:** The calculation the paper shows has open warped sheets normal to the chain axis, a usual signature of quasi-one-dimensional bands.

### F-05: The data establish an anisotropic metal in the a-c plane with semimetal-like bands in calculation; three-dimensionality is not demonstrated.

**Claim (verbatim).** "Our results demonstrate that TaNiTe5 behaves as a three-dimensional anisotropic semimetal in its electronic and optical properties." (Abstract)

**Internal evidence.** Anisotropic metallic behaviour along a and c is shown. 'Three-dimensional' rests on F-03; no property along b is measured.

**Literature.** Semimetal character is supported by multiband Hall and quantum-oscillation work [C-005, C-008]; dimensionality is disputed across the cited literature [C-001, C-005].

**Alternatives.** As F-03.

**Standard practice.** b-axis data (P-5).

**Strongest reading.** TaNiTe5 behaves as an anisotropic (semi)metal for fields and currents in the a-c plane.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-4; C-001; C-005
- **Would settle it:** As F-03.
- **Summary:** The data establish an anisotropic metal in the a-c plane with semimetal-like bands in calculation; three-dimensionality is not demonstrated.

### F-06: Resistivity, Hall, reflectivity, σ1 and DFT curves are deposited; the 300 K c-axis optical data and the fit parameters are not.

**Claim (verbatim).** "The data that support the findings of this article are openly available [23]." (Data availability, p. 6)

**Internal evidence.** 31 files: ρ(T) for a and c, RH(T), reflectivity and σ1 for seven a-axis and six c-axis temperatures, and two DFT conductivity files without stated units [C-016]. Absent: 300 K c-axis spectra (Fig. 2(b) shows them), Drude-Lorentz parameters and 1/τ values, calculation inputs.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Deposit what each figure plots (P-12).

**Strongest reading.** Most of the measured curves are openly available.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-016
- **Would settle it:** Add the c-axis 300 K files, fit parameters and calculation inputs.
- **Summary:** Resistivity, Hall, reflectivity, σ1 and DFT curves are deposited; the 300 K c-axis optical data and the fit parameters are not.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: splits or merges, or none: none
