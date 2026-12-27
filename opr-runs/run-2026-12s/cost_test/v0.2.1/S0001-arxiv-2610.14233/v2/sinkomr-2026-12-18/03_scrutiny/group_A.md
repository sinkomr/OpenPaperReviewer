# Group A: Samples, structure and composition

Fig. 1 re-read at 300 dpi (p. 4). Reference files: `04_references/ref_38.md`, `ref_39.md`, `ref_41.md` and the extra Raman sources (C-004 to C-006, C-021 to C-024).

Recomputed for this group:
- Lattice mismatch (A-01): SnTe (111) in-plane spacing a/sqrt(2) = 6.31 A/1.414 = 4.462 A (a = 0.631 nm is the paper's value, p. 4). Sapphire a = 4.759 A and Bi2Te3 a = 4.386 A are from recollection and were not opened in this run. Sapphire: (4.759 - 4.462)/4.759 = 6.2 %. Bi2Te3: (4.462 - 4.386)/4.462 = 1.7 %. These agree with "approximately 6% to 2%".
- Raman: the paper's peaks, 91, 119.3 and 139.2 cm-1, against trigonal Te measured in opened sources: 92, 123 and 140 cm-1 (C-005), about 92, 120 and 140 cm-1 (C-006), 91, 120, 140 cm-1 (C-004). Differences 1-4 cm-1, comparable to the +-2 cm-1 reading uncertainty of the printed positions.

### A-01: Bi2Te3 buffer reduces the mismatch from about 6 % to 2 %

**Check.** Recomputed above from the paper's lattice constant and recalled literature values: 6.2 % and 1.7 %. Standard crystallography; the Bi2Te3 and sapphire constants are recalled, not opened. The Bi2Te3/SnTe(111) match is independently put at about 1.5 % in [17] (C-011, full text, MBE films), in line with the 1.7 % computed here; no opened source gives the sapphire value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 4; C-011
- **Summary:** Recomputed mismatch 6.2 % and 1.7 % agree (reference lattice constants recalled; [17] gives about 1.5 % for Bi2Te3/SnTe).

### A-02: room-temperature deposition, nominal 50 nm, annealed in argon

**Check.** A description of the preparation, worded as "nominal"; Methods p. 3. The thickness is not measured (Q-4); the consequences for n_3D are handled in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A statement of procedure, correctly worded as nominal; thickness measurement is addressed under B-04.

### A-03: phase-pure SnTe without detectable secondary phases

**Claim (verbatim).** "confirming the successful growth of phase-pure SnTe without detectable secondary phases" (p. 5)

**Internal evidence.** Fig. 1b shows out-of-plane omega-2theta scans from 10 to 80 degrees. Peaks are indexed to SnTe (200), (220), (222), (422), to Bi2Te3 (006), (101), (015), (0015) in the 100 C pattern, and to Al2O3. A coupled out-of-plane scan sees only planes parallel to the surface: it does not exclude a randomly oriented minority phase, nor an amorphous one, nor a phase with weak reflections. Against it, the same paper reports EDS for the 100 C film of a Te:Sn ratio of "approximately 2:1" (p. 5; Fig. S2, not available), which a single rock-salt phase with a vacancy-level departure from stoichiometry cannot hold (a Te:Sn ratio of 2:1 is 67 at.% Te and 33 at.% Sn, about 17 at.% more Te than stoichiometric SnTe), so either a Te-rich second phase is present or the EDS value is dominated by something else (the Bi2Te3 buffer, Q-2). The Raman spectra of Fig. 1c, offered as a second line of evidence ("complement the XRD analysis"), have the three first-order peak positions of elemental trigonal Te (recomputed above), so they do not exclude Te. The 100 C XRD pattern also shows an unlabelled peak near 63.5 degrees and weak features that are not assigned.

**Literature.** [C-004] reports that bands between 119 and 145 cm-1 in many tellurides, including SnTe and PbTe, have been traced to trigonal Te precipitates (abstract); [C-005], [C-006] give the Te peak positions. [C-021], [C-022] report SnTe bands at about 118-122 and 135-140 cm-1. Position alone does not discriminate.

**Alternatives.** Te or Te-rich phase (with the Raman and EDS data above); Bi2Te3 buffer contribution to EDS; an amorphous fraction invisible to XRD. The paper does not exclude any of them by a measurement (no grazing-incidence XRD, no Raman Te/SnTe intensity analysis, no depth profile).

**Standard practice.** Phase purity in a film series with a possible elemental secondary phase is shown by a scan that includes random orientations (grazing incidence or 2theta/chi mapping) and a compositional method calibrated for a film on a Te-containing buffer (P-23).

**Strongest reading.** The out-of-plane scans show only reflections of SnTe, Bi2Te3 and Al2O3 within 10-80 degrees; the data do not establish that no other phase is present, and the paper's own composition for the 100 C film points to excess Te.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1b, Fig. 1c; C-004; C-005; C-006
- **Would settle it:** grazing-incidence XRD and Raman or XPS depth profiling of the 100 C film, with the Fig. S2 EDS spectra and standards.
- **Summary:** XRD out-of-plane shows only SnTe, Bi2Te3 and Al2O3 reflections, but cannot exclude Te, and the paper's own EDS gives Te:Sn of 2:1 for the 100 C film.

### A-04: (111) intensity rises progressively with annealing temperature

**Claim (verbatim).** "the intensity of the (111) reflection increases progressively with annealing temperature, indicating the development of a stronger (111) preferred orientation" (p. 5)

**Internal evidence.** Fig. 1b: the 200 C film has one dominant (222) reflection near 50 degrees and no other SnTe reflection; the 100 C film has (200), (220) and a double-structured (222); the 150 C film shows (200), (220), (222) and (422). The (222) peak of the 150 C film is smaller than that of the 100 C film in the plot, so the increase is not progressive in the figure as drawn (reading of a small panel, +-0.5 degrees and intensity by eye; intensities are normalized differently and not quantified). The text calls the reflection (111) while the figure labels the second order (222); the (111) first order near 24.5 degrees is not marked. No peak areas, no (222)/(200)/(220) ratios and no Lotgering factor are given.

**Alternatives.** Differences in scan normalization or film volume.

**Strongest reading.** The 200 C film is the most strongly (111) textured in the out-of-plane scan; the 150 C film is not intermediate between 100 C and 200 C in the plot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** integrated intensities of the (222) and the other reflections for each film on a common scale, or a Lotgering factor.
- **Summary:** The 200 C film is clearly most (111)-textured, but the 150 C film's (222) peak is weaker than the 100 C film's in Fig. 1b.

### A-05: sharper and more intense peaks suggest improved crystallinity

**Claim (verbatim).** "the diffraction peaks become sharper and more intense, suggesting improved crystallinity" (p. 5)

**Internal evidence.** The (222) peak of the 200 C film is narrow and strong in Fig. 1b; the 100 C (222) is broad and double. No widths are quantified, and intensity depends on texture fraction and thickness as well as on crystallinity. The wording is hedged ("suggesting"). Rocking curves, the usual measure of crystalline quality of a textured film, are absent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** FWHM of the (222) peak and rocking curves for each film.
- **Summary:** Peak sharpening is visible for the 200 C film, but no widths or rocking curves are given.

### A-06: improved crystallinity and enhanced epitaxial alignment along [111] (headline)

**Claim (verbatim).** "A post deposition annealing protocol was implemented to control the crystallographic texture, which reveals improved crystallinity and enhanced epitaxial alignment along the [111] direction in films annealed at elevated temperatures." (Abstract)

**Internal evidence.** The only structural evidence is the out-of-plane scan of Fig. 1b. An out-of-plane (222) peak shows a preferred orientation with the (111) planes parallel to the surface, a fibre texture; it says nothing about in-plane alignment to the substrate or buffer, which is what "epitaxial" means. No phi scan, pole figure, rocking curve or microscopy is shown. The films are deposited at room temperature and annealed at 100-200 C (p. 3), conditions under which an as-deposited film crystallizes in place; the Introduction nonetheless calls them "epitaxial SnTe thin films" (p. 3). The abstract itself says "textured".

**Literature.** None needed; this is a matter of structural characterization practice.

**Alternatives.** Fibre-textured polycrystal with random in-plane orientation.

**Standard practice.** Epitaxy is shown by in-plane (phi) scans or reciprocal-space maps, rocking-curve widths and an interface image (P-12, P-23).

**Strongest reading.** Annealing at 200 C gives a film whose out-of-plane XRD shows a dominant (222) reflection, i.e. a strong (111) fibre texture; improved crystallinity is suggested but not quantified; epitaxial alignment is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 3, Fig. 1b
- **Would settle it:** phi scans and rocking curves of the (222) reflection for each film.
- **Summary:** Out-of-plane XRD shows a (111) fibre texture at 200 C; epitaxy and crystallinity gains are not demonstrated.

### A-07: Raman activity caused by Sn vacancies [38]

**Claim (verbatim).** See the registry (p. 5).

**Check.** The statement is cited to [38] (Sugai et al. 1977). Its full text could not be opened in this run (metadata only, C-001; publisher blocked), so what it reports is unknown to this review. SnTe sources that were opened do not tie the activity to vacancies: [C-024] says rock-salt SnTe is Raman-inactive and activity is seen after slight doping or at low temperature after a structural transformation, crediting other references. The claim is a literature statement that this review could not check.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-024
- **Would settle it:** the text of [38].
- **Summary:** [38] could not be opened; opened SnTe sources do not state the vacancy mechanism.

### A-08: assignment of the 91, 119 and 139 cm-1 peaks to SnTe modes

**Claim (verbatim).** See the registry (p. 5).

**Internal evidence.** Fig. 1c shows peaks at 77, 91, 119.3 and 139.2 cm-1, the same in all three films within the reading uncertainty, with literature tick marks. The peak positions and the A1 and E_TO labels agree with those reported for SnTe (about 118-122 and 135-140 cm-1, [C-021]; 122 cm-1, [C-022]). They also coincide with the three first-order modes of elemental Te (recomputed above; [C-004], [C-005], [C-006]), so position cannot discriminate the two. The text labels 119 cm-1 an "A1 symmetry longitudinal-optical" mode, mixing a symmetry label and a polarization label. [39] and [41], cited for the positions, were read only at abstract level (C-002, C-003: neither abstract gives peak positions; [39] is on exfoliated quantum dots). The 77 cm-1 feature is called possibly defect-related without support.

**Alternatives.** Elemental Te (see A-03); the Bi2Te3 buffer.

**Strongest reading.** The three Raman peaks fall at positions reported for SnTe and are equally the first-order modes of Te; they do not by themselves identify SnTe, and they do not change with annealing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1c; C-004; C-005; C-006; C-021; C-022
- **Would settle it:** polarized or low-frequency Raman that separates SnTe-specific features, or intensity analysis against a Te reference.
- **Summary:** The positions match SnTe reports but equally elemental Te, so Raman does not identify the phase.

### A-09: XPS chemical shift shows a well-formed SnTe compound

**Claim (verbatim).** See the registry (p. 5).

**Check.** The binding energies are given in the text: Sn 3d5/2 485.5 eV, 3d3/2 493.8 eV, Te 3d5/2 571.44 eV and 3d3/2 581.89 eV, with comparison values from [45] (NIST database) and [46] (Shalvoy 1976), neither opened in this run. The Sn 3d5/2 shift from elemental 484.9 eV to 485.5 eV is 0.6 eV; the Te 3d5/2 value is 0.9 eV below the SnTe crystal value the paper quotes (572.3 eV). The energy-scale calibration (C 1s, Au 4f) is not stated, and a 0.6-0.9 eV offset is of the order of charging or referencing error. The spectra themselves are in Fig. S1 (not available).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S1 with the calibration statement and the reference values.
- **Summary:** The XPS spectra are in the missing supplement; the quoted shifts are comparable to referencing uncertainty.

### A-10: EDS composition, Te:Sn of 2:1 for the 100 C film

**Claim (verbatim).** See the registry (p. 5; Abstract; Conclusion).

**Check.** The evidence is Fig. S2, not available. The main text gives the ratios with no uncertainty, no standards statement and no treatment of the 10 nm Bi2Te3 buffer, whose Te (and Bi) would add to the signal of a 15 kV beam probing a depth of the order of a micrometre (the Methods give 15 kV, p. 3). A Te:Sn ratio of 2:1 also conflicts with A-03. A 1:1 value for the 150 and 200 C films cannot be checked, and the 1:1 claim cannot distinguish a composition at the vacancy level (about 1 at.%) from stoichiometry.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. S2 not available
- **Would settle it:** Fig. S2 with spectra, standards and a depth-sensitive method.
- **Summary:** The composition data are only in the missing supplement, and the quoted 2:1 ratio conflicts with phase-pure SnTe.

### A-11: annealing modifies orientation, crystallinity and composition

**Check.** Orientation changes with annealing in Fig. 1b (200 C most textured; A-04). Crystallinity is not quantified (A-05). Composition depends on A-10 (not available). No unannealed (as-deposited) film is shown, so the effect of annealing is read only from three annealed films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** A-04, A-05, A-10
- **Basis:** paper: p. 5, Fig. 1b
- **Would settle it:** as-deposited film and quantified widths and composition.
- **Summary:** The XRD texture changes with annealing; crystallinity and composition changes are not quantified or not available.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate (A-01, A-02 Supported; A-03, A-04, A-05, A-06, A-08, A-11 Partially Supported; A-07, A-09, A-10 Cannot Evaluate)
- Claims that other groups depend on: A-06, A-10, A-11 (F-01, F-02, B-03, F-03)
- Registry changes made in this phase: none
