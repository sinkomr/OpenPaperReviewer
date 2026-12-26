# Phase 3: Group A: Samples and characterization

### A-01: NbN lattice parameters

**Check.** Peaks near 35.1° and 34.7° with Cu Kα give d = 0.2562 and 0.2583 nm, so a = d·√3 = 0.444 and 0.447 nm. Agrees within reading error. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Peak positions read from Fig. 1 reproduce both values by Bragg's law.

### A-02: NbN coherent thickness

**Check.** D = 0.9 × 0.15406 nm / (0.01309 rad × cos 17.5°) = 11.1 nm. The neglected terms are stated in the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Scherrer estimate reproduces to about 11 nm, consistent with the nominal 10 nm.

### A-03: Surface roughness

**Check.** Fig. 2a and its profile are consistent with sub-nanometre roughness. Only the NbN/I/FePt surface is shown, and the claim is made for that image.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** AFM image and line profile show a smooth surface with isolated 3 nm defects.

### A-04: Stripe period

**Check.** The phase profile in Fig. 2b has four to five periods in 500 nm. Shown for NbN/I/FePt at room temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The MFM line profile shows peaks spaced by about 100 nm.

### A-05: Matching field

**Check.** B = 2Φ0/(√3 a²) = 2 × 2.07e-15 Wb / (1.732 × (1e-7 m)²) = 0.239 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Recomputed as 0.239 T.

### A-06: Critical temperatures

**Check.** Fig. 4a shows midpoints at 9.7 K and 15.5 K. The comparison with uncapped films rests on [41], whose abstract was read but states no Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** R(T) curves show both transitions at the stated midpoints.

### A-07: Proximity attribution and effective thickness

**Claim (verbatim).** "Comparison with single films suggests an effective superconducting thickness below 5 nm [38, 45]." (Sec. III A, p. 6)

**Internal evidence.** No data in this paper determine a superconducting thickness.

**Literature.** [38] and [45] are paywalled; OpenAlex and an arXiv title search gave no open copy [C-014, C-015].

**Alternatives.** Tc suppression can also come from interdiffusion or growth changes at the interface, which the different NbN lattice parameters (A-01) would allow.

**Standard practice.** A thickness series or cross-section TEM would fix this (P-12).

**Strongest reading.** NbN/FePt has a much lower Tc than NbN/AlN/FePt.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-014; C-015
- **Would settle it:** The data of [38, 45], or a thickness-dependent Tc series.
- **Summary:** The two sources were not reachable; no measurement here fixes the effective thickness.

### A-08: Role of the AlN spacer

**Claim (verbatim).** "NbN films 10 nm thick are capped either directly with FePt or through a thin AlN spacer, which reduces electronic proximity effects while preserving magnetic coupling through stray fields." (Abstract)

**Internal evidence.** Tc rises from 9.7 to 15.5 K (Fig. 4a) and nonreciprocity that tracks stripe angle remains (Fig. 7c).

**Literature.** Consistent with standard S/F proximity physics; [11] was not opened.

**Alternatives.** The spacer also changes FePt texture, remanence (0.65 to 0.5 Ms) and the NbN lattice parameter, so the two stacks differ in more than proximity coupling; the paper says so (p. 6).

**Standard practice.** A spacer thickness series would isolate the effect (P-12); optional for this statement.

**Strongest reading.** Proximity suppression is much reduced and magnetic coupling is still present.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 7c
- **Summary:** Tc recovers with the spacer and the diode effect persists.

### A-09: Saturation magnetization

**Check.** Fig. 4b shows overlapping saturation branches. No uncertainty on volume is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Both loops saturate near 1100 emu/cm³.

### A-10: Remanence and coercivity

**Check.** Read from Fig. 4b within reading error. Measured on macroscopic pieces, not the bridges, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Values match the plotted loops.

### A-11: Coherent reversal

**Claim (verbatim).** "Both samples exhibit a sharp magnetization reversal at the coercive field, consistent with a largely coherent in-plane reorientation of the magnetization." (Sec. III A, p. 6)

**Internal evidence.** Fig. 4b shows a steep step at Hc in both loops.

**Literature.** Not cited.

**Alternatives.** A steep step also results from domain-wall nucleation and propagation, which is not coherent rotation.

**Standard practice.** Angle-dependent coercivity or imaging during reversal would separate them (P-14).

**Strongest reading.** The in-plane magnetization reverses abruptly at Hc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Angular dependence of Hc, or in-field MFM during reversal.
- **Summary:** The sharp reversal is shown; it does not by itself indicate coherent reorientation.

### A-12: Programmable stripe angle

**Check.** Stripes are clear in Fig. 5b and 5c and faint in 5a, where horizontal scan lines run parallel to them. No scale bar is given. Cosmetic only for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 5b; Fig. 5c
- **Summary:** MFM shows rotated stripes; the 90° image is faint.

## Group A summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06
- Registry changes made in this phase: none
