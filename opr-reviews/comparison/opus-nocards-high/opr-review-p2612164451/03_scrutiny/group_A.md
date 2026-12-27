# Group A: Films: structure and composition

Re-read: Sec. III.A (pp. 2-4), Fig. 1 (rendered at 100 and 300 dpi), Fig. 2, Figs. S1-S6.

### A-01: Phase-pure c-axis growth

**Check.** Fig. 1(a) shows only STA (00l) shoulders next to the STO (00l) peaks over 10-80 deg; Fig. S3 shows the same for the thickness, pO2 and Td series. Lab XRD cannot exclude a small amorphous or minority phase, but nothing beyond (00l) is visible (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Coherent strain from the RSM

**Claim (verbatim).** "Reciprocal space mapping (RSM) around the STO/STA (103) reflection [Fig. 1(e)] reveals that the film and substrate share an identical in-plane wavevector component (Qx), verifying coherent strain." (Sec. III.A, p. 4)

**Internal evidence.** At 300 dpi the film signal in Fig. 1(e) is a faint streak at Qx/2pi = 2.56 nm^-1, the same as STO (103), centred near Qz/2pi = 7.42 nm^-1, i.e. c = 3/7.42 = 4.04 A, in line with the quoted 4.046 A. Which film the map is from is not stated; one map is shown. The thickness-independent c in Fig. S4(a) (4.02-4.04 A, 8.3-56.8 nm) is consistent with no relaxation across the series.

**Literature.** STA on LSAT relaxes (a = 0.402-0.405 nm on a 0.3868 nm substrate) [C-001]; on STO the paper's map shows no relaxation. No conflict: different substrate and mismatch.

**Alternatives.** A partly relaxed component would appear at smaller Qx; none is visible above the noise, though the film signal is weak.

**Standard practice.** One RSM per series and no Qx line profile; maps for the thinnest and thickest films would close it (P-20). Optional.

**Strongest reading.** The film shown is coherently strained in-plane; c-invariance makes this likely for the whole series.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e); Fig. S4(a)

### A-03: Strain value and expanded c

**Claim (verbatim).** "...the substrate imparts epitaxial compressive strain (ϵ = (as−a)/a × 100 ≈ −2.5%), resulting in an expanded out-of-plane lattice parameter." (p. 3)

**Internal evidence.** Recomputed: (3.905 - 4.007)/4.007 = -2.55 %, as stated. With RSM values (a = 3.908, c = 4.046 A) and the same reference, e_xx = -2.47 %, e_zz = +0.97 %, giving a Poisson ratio of 0.16, low for a perovskite. No experimental bulk value is used.

**Literature.** The 4.007 A reference [33] is a calculation (its title is "Theoretical studies of the paramagnetic perovskites MTaO3"; C-001 calls it a DFT prediction) [C-015, C-001]. The paper cites it as "Previous structural studies". Relaxed STA films measured in [C-001] have a ~ c ~ 4.05 A; against that value the strain would be about -3.6 % and c would not be expanded.

**Alternatives.** The small c expansion could reflect a different bulk reference or the film's non-stoichiometry (A-10, A-11).

**Standard practice.** State the reference lattice constant as calculated and give the measured tetragonality.

**Strongest reading.** The films are under roughly -2.5 % to -3.6 % compressive strain, depending on the bulk reference; whether c is "expanded" depends on that reference.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. 1(e); C-015; C-001
- **Would settle it:** the c/a of a relaxed thick STA film measured on the same system, or the reference stated as calculated.

### A-04: c falls with increasing pO2

**Check.** Fig. S4(d): 4.025, 4.018, 4.012 A at 3e-5, 3e-4, 3e-3 Torr. Monotonic, as stated; three points, error bars smaller than symbols.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Direction of the Td trend

**Claim (verbatim).** "or as Td decreases from 750 ◦C to 600 ◦C [Fig. S4(b)]" (p. 3)

**Internal evidence.** Fig. S4(b) shows c = 4.063 A at 600 C, 4.045 at 675 C and 4.025 at 750 C: c increases as Td decreases. The caption of Fig. S4(b) says the same ("A slight monotonic decrease in the c-axis parameter is observed as the deposition temperature increases"). The main-text sentence states the opposite (P-16, P-18).

**Strongest reading.** c decreases as Td increases.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(b) and its caption
- **Would settle it:** correction of the sentence.

### A-06: c trends reflect better stoichiometry at low pO2

**Claim (verbatim).** "reflecting improved crystallinity and stoichiometry at higher deposition temperatures and reduced oxygen pressures." (p. 3)

**Internal evidence.** No composition measurement accompanies the c trends. Lower pO2 gives larger c (A-04) and more Ta4+ (Fig. 2(d)), i.e. more oxygen deficiency, which is the opposite of improved oxygen stoichiometry. Rocking-curve width is shown only for the thickness series, not vs pO2 or Td.

**Alternatives.** Oxygen vacancies and cation non-stoichiometry both expand perovskite lattices; the trend fits either, not specifically "improved stoichiometry".

**Strongest reading.** c rises as pO2 falls and as Td falls; the cause is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(b,d), Fig. 2(d)
- **Would settle it:** cation ratio (e.g. RBS) and oxygen content vs growth condition.

### A-07: Critical thickness ~80 nm from [30]

**Claim (verbatim).** "indicating that the films remain fully strained below the critical thickness for relaxation ∼ 80 nm as demonstrated in earlier studies [30]." (p. 3)

**Internal evidence.** Thickness-independent c (Fig. S4(a)) supports no relaxation up to 56.8 nm, but RSM is shown for one film only.

**Literature.** [30] grew STA on LSAT and found relaxed films (a = 0.402 +/- 0.002 nm, c = 0.406 nm) and crystalline degradation above ~25-38 nm; it reports no critical thickness of ~80 nm [C-001]. See `04_references/ref_30.md`.

**Strongest reading.** Fig. S4(a) suggests no relaxation below 56.8 nm in this work; the ~80 nm figure has no source.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(a); C-001
- **Would settle it:** RSMs across the thickness series, or the correct source for the critical thickness.

### A-08: Rocking-curve width "comparable to best values" in [30]

**Claim (verbatim).** "an exceptionally narrow full width at half maximum (FWHM) of 0.08◦, reflecting high crystalline quality and strong c-axis orientation comparable to best values in the literature [30]." (p. 3)

**Internal evidence.** Fig. 1(c) shows a Lorentzian fit with FWHM 0.08 deg; Fig. 1(f) and Fig. S4(c) give 0.078-0.086 deg over the series (the two panels are the same data plotted twice, labelled as the same quantity; not an issue, P-19). No substrate rocking curve is shown for comparison.

**Literature.** [30]'s Fig. 1(f) shows FWHM of about 0.5-2 deg for STA on LSAT [C-001], an order of magnitude broader, so the comparison with [30] does not hold: the present value is much narrower.

**Strongest reading.** The films have a narrow rocking curve (0.08 deg), much narrower than in [30]; "comparable to [30]" is wrong, in the direction that understates the paper's own result.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,f); C-001
- **Would settle it:** a correct benchmark and the substrate rocking width.

### A-09: Smooth, pinhole-free, homogeneous films

**Claim (verbatim).** "Surface morphology examined via AFM and SEM reveals smooth, highly uniform films devoid of microstructural defects and pinholes, with homogeneous elemental distribution." (p. 4)

**Internal evidence.** AFM: Fig. S5 gives roughness 0.31-0.54 nm vs Td and 0.4-0.7 nm vs thickness; terraces are visible at 600 and 675 C. No SEM image, no elemental map, and no defect or pinhole analysis appear anywhere in the paper or supplement. Fig. S5 caption calls the value "RMS roughness (Rq)" while the images say Ra. The Fig. 1(b) inset is said to correspond to the film of Fig. 1(a) (41.2 nm) while panel (b) is the 11.4 nm film.

**Strongest reading.** AFM shows sub-nanometre roughness; pinhole-free and homogeneous composition are asserted without data.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; Sec. III.A
- **Would settle it:** the SEM and EDS maps referred to.

### A-10: XPS survey "confirms stoichiometric" STA

**Claim (verbatim).** "Survey spectra (shown in the Supplementary Material Section S4) confirm the presence of stoichiometric Sr, Ta, and O without extraneous secondary phases." (p. 4)

**Internal evidence.** Fig. S6(a) identifies Sr, Ta and O lines and no foreign elements. No quantification (sensitivity-factor ratios) is given, so stoichiometry is not tested. Moreover Fig. 2 shows 89-94 % Ta5+; nominal SrTaO3 is all Ta4+ (5d1). If representative of the film, 10.7 % Ta4+ corresponds to roughly SrTaO3.45, not SrTaO3. The likelier reading, ex-situ surface oxidation, is not discussed. XPS cannot detect "secondary phases" from a survey.

**Strongest reading.** No foreign elements are detected at the surface; stoichiometry is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6(a), Fig. 2
- **Would settle it:** quantified XPS with depth profile or in-situ transfer, or RBS/EDS composition.

### A-11: Ta4+ fraction falls with pO2

**Check.** Fig. 2(d): 10.7, 7.9, 5.6 % at 3e-5, 3e-4, 3e-3 Torr, monotonic. Fitting constraints are stated (equal FWHM, 4:3 area ratio); background type and uncertainty are not (P-3, P-9). One film per pressure. The trend is shown; "governs oxygen stoichiometry" is a reasonable reading of a valence trend, at the surface.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-12: pO2 as a precise control of carrier density

**Claim (verbatim).** "Consequently, tuning the deposition oxygen pressure offers a precise method to control the Ta4+/Ta5+ ratio and modulate carrier density in STA thin films." (p. 4)

**Internal evidence.** Carrier density is reported only for films at the optimum condition (Fig. S9); no n vs pO2. Three XPS points without uncertainty do not establish "precise" control. The 10.7 % Ta4+ at the optimum corresponds to 0.107 x 1.55e22 = 1.7e21 cm^-3, close to the Hall value 2e21 cm^-3, an agreement the paper does not draw.

**Strongest reading.** pO2 changes the surface Ta4+ fraction; its effect on carrier density is not measured.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. S9
- **Would settle it:** Hall carrier density for each pO2.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (headline "coherently strained")
- Registry changes made in this phase: none
