# Group A: Substrate, defects and coverage scale

### A-01: Clean flat surface with QL steps

**Check.** Fig. 1(f) shows a step labelled about 1 nm; the cited study measures 1.01 nm per quintuple layer [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b,f); C-001
- **Summary:** Step height about 1 nm matches one quintuple layer (c/3 = 1.015 nm) within STM accuracy.

### A-02: Unreconstructed lattice and 0.43 nm spacing

**Claim (verbatim).** "The resulting surface is Te-terminated and retains an unreconstructed (1×1) structure [45, 46], with atoms arranged in a hexagonal lattice and an interatomic distance of approximately 0.43 nm (Fig. 1 panel (g))" (Sec. III, p. 2; Fig. 1(c,g))

**Internal evidence.** LEED shows a sharp hexagonal pattern and Fig. 1(c) a hexagonal lattice. Sampling the printed image (c) along lines parallel to the drawn one gives about 0.45 nm (2 nm bar as scale; a 2D Fourier transform of the crop gives 0.45–0.46 nm), 5–7 % above the reference value. Fig. 1(g), labelled 0.43 nm, has 13 maxima from 0.05 to 5.9 nm on its own axis: 12 periods, 0.49 nm. The arrow labelled 0.43 nm spans about 0.54 nm. The drawn line in (c) is about 5.2 nm long; the profile spans 6.2 nm.

**Literature.** The cited Sb2Te3 study reports a = 0.426 nm [C-001].

**Alternatives.** A rescaled or mismatched profile, or a lateral calibration error of about 15 %. The paper states that the scanner was calibrated on this surface, so (g) should return the reference value.

**Standard practice.** P-9, P-11: the profile used as evidence should reproduce the quoted period.

**Strongest reading.** A Te-terminated hexagonal surface whose known spacing is near 0.43 nm; image (c) gives about 0.45 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,g); C-001
- **Would settle it:** The profile re-extracted from the calibrated image, with its line shown.
- **Summary:** The spacing is known, but image (c) gives about 0.45 nm and the profile in Fig. 1(g) has a 0.49 nm period.

### A-03: No oxide by AES

**Check.** No spectrum is in the paper, and ref. [39] has a placeholder URL.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; ref. [39]
- **Would settle it:** The Auger spectra.
- **Summary:** The Auger spectra are in a supplement that was not available.

### A-04: Defects are Sb antisites and Te vacancies

**Claim (verbatim).** "In our work, two main types of native defects were identified: Sb antisites and Te vacancies." (Sec. III, p. 3; Fig. 1(d,e))

**Internal evidence.** The assignment rests on triangular protrusions in (d) and depressions in (e), in different areas at different bias. No atomic registry or calculation is given.

**Literature.** Jiang et al. [47] identify Sb vacancies, a Te-on-Sb antisite and two Sb-on-Te antisites; they state that Te vacancies are absent, explained by high formation energy. At positive bias their Sb-on-Te antisites appear as depressions, their Te-on-Sb antisite as a protrusion [C-001]. Their samples are MBE films; these are bulk crystals.

**Alternatives.** The depressions may be Sb vacancies and the protrusions Te-on-Sb antisites, or subsurface defects of either kind. Nothing in the paper excludes this.

**Standard practice.** P-13: assignment by registry with the surface lattice and comparison with simulated images.

**Strongest reading.** Two kinds of triangular point-like contrast are seen on the substrate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 1(d,e); C-001
- **Would settle it:** Atomic-resolution, dual-bias images of the same defects with their lattice sites, compared with calculation.
- **Summary:** No registry or calculation supports the species; the cited study, on MBE films, found no Te vacancies.

### A-05: Defect visibility depends on bias

**Claim (verbatim).** "The relative visibility of the two defect types strongly depends on the applied bias: at higher biases (Vb =+0.7 V), Sb antisites are more prominent, while at lower biases (Vb =+0.4 V), Te vacancies become predominant [47]." (Sec. III, p. 3)

**Internal evidence.** The caption says (d) and (e) were "taken not in the same area", so a change between them cannot be assigned to bias.

**Literature.** The cited paper observed no Te vacancies [C-001].

**Alternatives.** Different defect populations in the two areas.

**Standard practice.** P-13: the same area at both biases.

**Strongest reading.** Different contrast was seen in two areas imaged at different bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption; C-001
- **Would settle it:** A bias series on one area.
- **Summary:** The two panels are different areas, and the cited paper does not report Te vacancies.

### A-06: Coverage definition

**Claim (verbatim).** "The nominal coverage was determined by considering a bismuth atom density of 6.54 × 1014 atoms/cm2 that is, 2 Bi atoms per antimony telluride surface unit cell." (Sec. II, p. 2)

**Internal evidence.** Surface cell area with the paper's a = 0.427 nm: (√3/2)(0.427e-7 cm)² = 1.579e-15 cm². Two atoms per cell is 2/1.579e-15 = 1.27e15 cm-2. The quoted 6.54e14 cm-2 is 1.03 atoms per cell. The images point the same way: at a nominal 1 BL, islands cover about 0.4–0.5 of the terrace at RT and about 0.6–0.7 at 200 and 150 K (threshold estimate, including tip broadening; step-edge Bi not counted); at a nominal 0.5 BL about 0.3–0.45.

**Literature.** a = 0.426 nm [C-001].

**Alternatives.** Bi may be lost to step edges, a second layer or incomplete sticking. These could lower the covered area, but not the arithmetic mismatch.

**Standard practice.** P-3, P-12: one stated areal density, checked against imaged area.

**Strongest reading.** Coverages are proportional to the QCM dose; their absolute value in bilayers is not fixed by the text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1(a); Fig. 3; C-001
- **Would settle it:** State which density was used to convert QCM thickness to BL, and report covered area per preparation.
- **Summary:** 6.54e14 cm-2 is one atom per surface cell, not two, so the coverage scale is ambiguous by a factor of two.

### A-07: Rate calibration and uncertainty

**Check.** A 10 % flux uncertainty is a normal figure; it does not cover the definition problem in A-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** A routine QCM uncertainty statement.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
