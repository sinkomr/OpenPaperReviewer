# Phase 3: Group A, samples and structure

### A-01: Flux-grown crystals

**Claim (verbatim).** "Single crystals of the half-Heusler antimonide HoNiSb were synthesized via the flux method" (Abstract; Sec. 2, p. 3)

**Internal evidence.** Fig. 1b shows a faceted crystal and an EDS spectrum near 1:1:1; Fig. 1c a Laue pattern with four-fold symmetry. A half-Heusler phase is also indicated by the weak 331 line of Fig. 1d and the lower-angle shoulders of the strong lines, which sit near the lattice spacing expected for HoNiSb.

**Literature.** The same route was used for DyNiSb [C-005].

**Alternatives.** A secondary phase in some crystals (A-04) does not remove the half-Heusler crystals.

**Standard practice.** EDS, Laue and powder XRD are the usual set (P-11).

**Strongest reading.** Single crystals with the HoNiSb composition were grown. Their phase purity is a separate question (A-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c
- **Summary:** Crystal SEM image, EDS and Laue pattern show flux-grown crystals containing Ho, Ni and Sb near 1:1:1.

### A-02: EDS stoichiometry

**Claim (verbatim).** "The average chemical stoichiometry of single crystals were Ho:Ni:Sb 1.0:0.98:0.96 which is close to the ideal 1:1:1 composition" (Sec. 2, p. 3)

**Internal evidence.** Fig. 1b: Ho 35.14, Ni 33.46, Sb 31.40 at.%, so Ni/Ho = 33.46/35.14 = 0.952 and Sb/Ho = 31.40/35.14 = 0.894. The text gives 0.98 and 0.96. The text value may be an average over several points and the figure one spectrum; the paper does not say.

**Literature.** None needed.

**Alternatives.** Point-to-point variation or EDS quantification error of a few percent could explain the difference.

**Standard practice.** Number of points, spread and uncertainty are normally given (P-21).

**Strongest reading.** The crystals are within a few to about ten percent of 1:1:1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b table
- **Would settle it:** Report the number of EDS points, mean and standard deviation, and say what Fig. 1b is.
- **Summary:** The table in Fig. 1b gives 1:0.95:0.89; no point count or uncertainty is stated.

### A-03: Laue quality

**Claim (verbatim).** "The Laue pattern, as shown in Fig. 1 (c), clearly depicts a four-fold symmetry with sharp circular spots, indicating a good quality of the single crystals" (Sec. 2, p. 3; Fig. 1c)

**Check.** Fig. 1c shows discrete spots in a four-fold arrangement for the face examined. It speaks to the orientation and crystallinity of that face, not to phase purity of the batch (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** The pattern shows sharp spots in a four-fold arrangement.

### A-04: XRD indexing

**Claim (verbatim).** "All diffraction peaks, except those marked with asterisk and originating from residual Bi-flux, can be indexed to the MgAgAs-type crystal structure." (Sec. 2, pp. 3-4; Fig. 1d)

**Internal evidence.** Read from the embedded image of Fig. 1d (16.5 px per degree, about ±0.1° per position): the main maxima of 200, 220 and 400 are near 28.9°, 41.3° and 59.8°, each with a lower-angle shoulder near 28.6°, 40.8° and 59.1°; 420 and 422 are also broad or double. With Cu Kα (not stated; assumed) the main components give a = 6.18 ± 0.02 Å, and the shoulders, with the weak 331 line, a ≈ 6.25-6.29 Å. The weak 311 line (about 48.7°, a ≈ 6.20 Å) does not follow the shoulders, and 111 is too broad to decide. The starred Bi lines fall within about 0.1° of their expected places, so the angle scale is not the cause. The separation grows with angle, as for two lattice spacings; a Kα1/Kα2 doublet would be about a quarter of the splitting seen at 59°. In height the 200 line is about 4-5 times the 220 line. For ordered HoNiSb (structure factors with f ∝ Z, Lorentz-polarisation factor) I(200)/I(220) ≈ 0.4.

**Literature.** HoNiSb is reported with a = 6.262 Å [C-018] and about 6.29 Å, the latter noted as about 0.5% above earlier values [C-017]. HoSb has a = 6.130 Å [C-018] and HoBi 6.229 Å [C-014]. Refinement with a stated lattice parameter and fit indices is the usual standard [C-019].

**Alternatives.** (i) Preferred orientation of cleaved {100} fragments raises h00 lines: it can explain part of the 200 strength but not two spacings. (ii) Two half-Heusler compositions, for example with different Ni content. (iii) A second cubic phase with strong even reflections, such as an NaCl-type Ho(Sb,Bi), which would have 200 as its strongest line (hypothesis; no measurement here identifies it). (iv) An instrumental doubling from uneven specimen height. Nothing in the paper excludes (ii)-(iv).

**Standard practice.** A two-phase Rietveld fit, lattice parameters and the wavelength would be expected (P-24). This claim needs them.

**Strongest reading.** A MgAgAs-type phase is present. The pattern does not show that it is the only phase, or that the strongest intensity belongs to it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-017; C-018; C-019
- **Would settle it:** Two-phase Rietveld refinement of the raw powder data with lattice parameters, plus backscattered-electron imaging and EDS maps of polished sections of the measured crystals.
- **Summary:** The strong reflections are split, with the main component at a smaller cell (about 6.18 Å) than HoNiSb; no lattice parameter or refinement is given.

### A-05: Site occupancy from 200/111

**Claim (verbatim).** "the intensity of [200] reflection in the PXRD pattern (see Fig. 1(d)) is substantially stronger than that of the [111] reflection, which is consistent with the proposed atomic arrangement" (Sec. 3.1, p. 6)

**Internal evidence.** Calculated (f ∝ Z): Ni on 4c gives I(111):I(200):I(220) ≈ 10:42:100; Ho on 4c gives 47:1:100; Sb on 4c gives 38:10:100. So in an ideal random powder I(200) > I(111) does favour Ni on 4c. In the observed pattern 200 is about ten times too strong against 220, so whatever produces that excess (A-04) also controls the 200/111 ratio.

**Literature.** The Ni-on-4c arrangement is the accepted one for RENiSb [C-005, C-017].

**Alternatives.** Texture, or a second phase whose strongest line overlaps 200.

**Standard practice.** A refinement of site occupancies would settle it (P-24).

**Strongest reading.** The arrangement is very probably right, on literature grounds; this pattern does not demonstrate it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; A-04
- **Would settle it:** Rietveld refinement of site occupancies with a texture term and, if needed, a second phase.
- **Summary:** The 200 intensity is far above what HoNiSb predicts relative to 220, so it cannot be used to fix the site assignment.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
