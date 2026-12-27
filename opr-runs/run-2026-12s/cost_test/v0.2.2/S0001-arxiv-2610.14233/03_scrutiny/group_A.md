# Group A: Samples, growth, structure and composition

### A-01: Films grown at room temperature, annealed at 100, 150, 200 °C

**Check.** A statement of procedure; the paper shows no contradicting evidence. The thickness is "nominal" and is not re-measured after annealing, which matters for the 3D quantities (see B-03, A-10 and Topic 1 of `05_methods.md`), not for this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Procedure stated; the nominal thickness is not verified after annealing (taken up under B-03).

### A-02: Buffer layer reduces the mismatch from about 6 % to 2 %

**Check.** With a(SnTe) = 0.631 nm, the in-plane hexagonal spacing of SnTe(111) is 0.631/√2 = 0.4462 nm. Against sapphire (a ≈ 0.4759 nm) the mismatch is 6.2 % (relative to the substrate); against Bi2Te3 (a ≈ 0.4386 nm) it is 1.7 %. The lattice constants of sapphire and Bi2Te3 are recalled standard values and were not opened in this run; the SnTe value is the paper's. The stated 6 % and 2 % agree with them. The statement that the buffer promotes "improved structural quality" is not tested here (no film grown without the buffer is shown); the claim as written is the purpose of the buffer, and the numbers hold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The 6 % and 2 % mismatches follow from standard lattice constants (recalled, not opened).

### A-03: Film loss at 250 °C, complete evaporation at 300 °C

**Check.** Asserted without data. It is a routine observation and plausible for a volatile telluride film. It bears on the thickness issue: loss that is significant at 250 °C probably starts at lower temperature, and the thickness at 200 °C was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine observation, stated without data and unremarkable.

### A-04: XRD shows phase-pure SnTe without detectable secondary phases

**Claim (verbatim).** "The omega–two theta (ω–2θ) XRD scans of the films presented in Fig. 1(b) can be indexed to the cubic SnTe phase, confirming the successful growth of phase-pure SnTe without detectable secondary phases." (Sec. III, p. 5)

**Internal evidence.** Fig. 1b. The SnTe (220) and (222) lines fall at 40.4° and 50.0° for a = 0.631 nm, as plotted. The 200 °C pattern shows only (222) besides the Al2O3 lines; the 150 °C pattern adds (200), (220) and (422). The 100 °C pattern has SnTe (200), (220), (222), lines labelled (006), (101), (015) and (0015) with Bi2Te3 markers (about 17.3°, 22.8°, 26.7°, 44.8°), and unlabelled sharp lines near 56° and 63.5°. A c-axis Bi2Te3 buffer gives only (00l) lines in a symmetric scan; (101) and (015) are inclined planes (misoriented grains or another phase). The paper does not discuss them or the unlabelled lines. The same film is reported Te-rich, Te:Sn ≈ 2:1 (A-09).

**Strongest reading.** Phase purity is shown for the 200 °C film and less clearly for the 150 °C film; the 100 °C film has SnTe plus additional, partly unassigned lines (a second phase such as Te is not excluded; misoriented Bi2Te3 is not a phase of the SnTe film).

**Severity (Phase 7).** Rated Major in Phases 3–6, lowered to Minor: the conclusion (p. 14) is that XRD "confirmed the formation of the cubic SnTe phase", which Fig. 1b shows for all three films, and Fig. 1b labels the extra lines of the 100 °C film as Bi2Te3. Only the wording "phase-pure" changes for one film; the consequences for the vacancy reading are carried by A-10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 100 °C pattern; paper: p. 5 (EDS Te:Sn ≈ 2:1)
- **Would settle it:** a log-intensity scan of the 100 °C film with every peak indexed, and a scan of the buffer alone after the same anneal.
- **Summary:** Phase purity is shown for the 200 °C film; the 100 °C film has unassigned and non-(00l) lines.

### A-05: (111) intensity grows progressively with annealing temperature

**Check.** In Fig. 1b the intensities are in arbitrary units with no normalisation. Read from the plot, the (222) peak height relative to the Al2O3 peak at 41.6° is about 0.4 (100 °C), 0.25 (150 °C) and 0.7 (200 °C), each ±0.1 (re-read in Phase 7: 0.42, 0.25, 0.72): the 100 °C film is not weaker than the 150 °C film, so the increase is not progressive across the three films. The (111) reflection itself (expected near 24.4°) is not shown; (222) is used as its proxy, which is acceptable. What the scans do show is that the 200 °C film has no other orientation, whereas the 100 °C and 150 °C films show (200) and (220) peaks. The film volume, the beam footprint and the thickness after annealing are not equal across samples, so intensity ratios between separate samples are weak evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** integrated (222) and (220) intensities, normalised to the substrate peak, with a rocking-curve width for each film.
- **Summary:** Only the 200 °C film is single-orientation; the progression from 100 to 150 to 200 °C is not monotonic in (222).

### A-06: Improved crystallinity and enhanced epitaxial alignment along [111] with annealing

**Claim (verbatim).** "improved crystallinity and enhanced epitaxial alignment along the [111] direction in films annealed at elevated temperatures" (Abstract)

**Internal evidence.** The only structural data are the ω–2θ scans (A-05). An ω–2θ scan probes out-of-plane orientation of planes parallel to the surface. It does not show epitaxy, which needs an in-plane relationship (φ-scan, pole figure or reciprocal-space map), and it gives crystallinity only through the peak width or an ω rocking curve. No width, no rocking curve and no in-plane scan is reported. The text says "the diffraction peaks become sharper and more intense, suggesting improved crystallinity" (p. 5); in the embedded image of Fig. 1b (0.17° per pixel) the (222) peak of the 100 °C film is visibly broader (about 0.9° at half height, ±0.2°) than that of the 200 °C film (about 0.5°), so the text's "sharper" can be seen in the plot, but no widths are tabulated, the step size and instrument resolution are not stated, and each film is one scan. The paper itself calls the films "textured" in the abstract and "highly textured" in the conclusion, and "epitaxial" in the Introduction.

**Literature.** No outside source is needed: that epitaxy means an in-plane orientation relationship, which a symmetric ω–2θ scan cannot show, is a matter of definition.

**Alternatives.** A change in out-of-plane texture alone, with no change in in-plane order or in crystalline coherence, would give the same ω–2θ scans. A change of film thickness after annealing would change all intensities.

**Standard practice.** FWHM of (222) and of its rocking curve, a φ-scan of an off-axis SnTe reflection against sapphire, thickness by reflectivity (P-5, P-18, P-21).

**Strongest reading (authors' reply considered).** The authors could read "epitaxial alignment along the [111] direction" as out-of-plane alignment, which Fig. 1b shows: at 200 °C only (222) remains, with a narrower peak than at 100 °C, whereas the 100 and 150 °C films also have (200) and (220) grains. Epitaxy is a relation to the substrate that a symmetric ω–2θ scan cannot show, and crystallinity is not quantified, so the claim holds in the narrower form: stronger out-of-plane (111) texture with annealing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; paper: p. 5
- **Would settle it:** FWHM of (222) rocking curves and a φ-scan of an off-axis SnTe reflection for each film.
- **Summary:** Stronger out-of-plane (111) texture and a narrower (222) peak are shown at 200 °C; epitaxy needs in-plane scans and crystallinity needs widths.

### A-07: Raman peaks assigned to SnTe TO and LO vibrations

**Claim (verbatim).** "The peaks at 91cm-1 and 139 cm⁻¹ are attributed to the SnTe related transverse optical (TO) vibrations" (Sec. III, p. 5)

**Internal evidence.** Fig. 1c: peaks at 77, 91, 119.3 and 139.2 cm⁻¹, identical in shape and relative intensity in all three films, including the 200 °C film that the paper describes as near 1:1 stoichiometry; reference ticks from [38, 39] at similar positions. The paper notes that these modes are Raman-forbidden in ideal rock-salt SnTe and are activated by vacancies. Laser power is not given.

**Literature.** C-005 (full text) reports that As2Te3 damaged by laser heating shows "the three first-order Raman peaks of trigonal Te located at 92, 121 and 140 cm-1", at similar frequencies to those of pure bulk trigonal Te, and its abstract argues that the two broad bands at 119–145 cm⁻¹ found in many tellurides, SnTe among them, "correspond to clusters or precipitates of trigonal Te". The observed 91, 119.3 and 139.2 cm⁻¹ lie within 1.7 cm⁻¹ of the three lines. The paper's [38], [39] were not opened.

**Alternatives.** Elemental Te (segregated, at the surface or laser-induced), consistent with the Te-rich EDS composition of the 100 °C film; modes of the Bi2Te3 buffer (recalled, not opened: near 62, 102 and 134 cm⁻¹). Nothing in the paper separates them.

**Strongest reading.** The films show Raman peaks at 91, 119 and 139 cm⁻¹ that do not discriminate SnTe from elemental Te; "attributed to SnTe" is one possible assignment. XRD, not Raman, is the evidence for the SnTe phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-005
- **Would settle it:** Raman spectra of a Te reference film and of the Bi2Te3 buffer alone, with a laser-power series, measured on the same instrument.
- **Summary:** The three peaks coincide with the first-order modes of trigonal Te, so the SnTe assignment is not established; XRD carries the phase evidence.

### A-08: XPS binding energies show a well-formed SnTe compound

**Claim (verbatim).** "This chemical shift indicates a well-formed SnTe compound rather than a mixture of Sn and Te." (Sec. III, p. 5)

**Internal evidence.** The evidence is Fig. S1, which was not supplied. The text gives Sn 3d5/2 at 485.5 eV and Te 3d5/2 at 571.44 eV. The spin–orbit splittings quoted (8.3 eV for Sn, 10.45 eV for Te) are the usual values. The Te 3d5/2 value quoted for the film (571.44 eV) is below both the elemental value (573 eV) and the single-crystal value (572.3 eV) that the paper cites, so it lies beyond the "shift toward" the SnTe crystal value, and it is not stated how the energy scale was referenced (charge reference, C 1s or Au 4f).

**Literature.** References [43]–[46] were not opened.

**Alternatives.** XPS at a take-off angle of 54.7° samples a few nm; it cannot separate SnTe from surface Te or from oxide, and a chemical shift of a few tenths of an eV between a compound and a mixture is small against the uncertainty of the energy scale.

**Strongest reading.** Cannot be judged without Fig. S1 and the calibration.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. S1 not supplied
- **Would settle it:** Fig. S1 with the energy-scale reference and fitted peak positions with uncertainties.
- **Summary:** The XPS spectra are in the supplement, which was not supplied.

### A-09: EDS composition of the three films

**Claim (verbatim).** "SEM-EDS measurements (Fig.S2 of the Supplemental Material [42]) show that the 200 °C and 150 °C annealed samples have a Sn:Te ratio close to 1:1, whereas the 100 °C film is Te-rich, with a Te:Sn ratio of approximately 2:1." (Sec. III, p. 5)

**Internal evidence.** The data are in Fig. S2, not supplied. The method (Sec. II) is SEM-EDS at 15 kV on a nominally 50 nm film on a 10 nm Bi2Te3 buffer on sapphire. At 15 kV the electron interaction volume is of the order of a micrometre (a general estimate, not a calculation for this stack), well beyond the film; the Te signal includes the Te of the Bi2Te3 buffer (about 60 atomic % Te), which is the same in all three samples, so it dilutes differences in composition and adds a Te contribution to every sample. The Sn L and Te L lines lie close together (Sn Lα near 3.4 keV, Te Lα near 3.8 keV; recalled, not opened), so a low-resolution spectrum separates them only partly. No standard, accuracy or uncertainty is stated. Taken at face value, a ratio of 2:1 against about 1:1 at 200 °C is a change of one third of the atoms in the film (3 → 2 atoms per Sn), see A-10.

**Literature.** None needed.

**Alternatives.** Differences in film thickness (the buffer's relative contribution grows as the film thins) would also change the EDS ratio.

**Strongest reading.** Not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. S2 not supplied
- **Would settle it:** Fig. S2 with the quantification method and uncertainty, and a thin-film-appropriate method (low-kV EDS, WDS, or RBS) on the same samples.
- **Summary:** The composition data are in the supplement, which was not supplied; the method as described is not quantitative for a 50 nm film.

### A-10: Sn vacancies in the 100 °C film; 200 °C film near 1:1

**Claim (verbatim).** "The higher carrier density and lower resistivity seen in films annealed at 100 oC are suggestive of Sn vacancies which act as native acceptor defects, while films annealed at 200 oC approach the 1:1 stoichiometry." (Abstract)

**Internal evidence.** All three films are p-type with n3D = 5.55, 3.6 and 3.0 × 10²⁰ cm⁻³ at low temperature (Fig. 2e) and ρxx = 3.6, 10.4 and 13.0 × 10⁻⁴ Ω cm (Fig. 2a). That p-type SnTe is acceptor-doped by Sn vacancies is established (the paper cites [47]), and the higher density in the 100 °C film follows the Te-rich EDS ratio qualitatively. Quantitatively: the Sn-site density of SnTe is 4/a³ = 1.59 × 10²² cm⁻³. A Te:Sn ratio of 2:1 on a rock-salt lattice with full Te sites is a 50 % Sn-site vacancy fraction, 8 × 10²¹ cm⁻³ vacancies, and at two holes per vacancy 1.6 × 10²² cm⁻³: 29 times the measured 5.55 × 10²⁰ cm⁻³. The measured density corresponds to about 2.8 × 10²⁰ cm⁻³ vacancies, 1.7 % of the Sn sites (Te:Sn ≈ 1.02). So Te:Sn = 2:1 cannot be vacancies on the SnTe lattice: most of the excess Te would be in a second phase, or the EDS ratio is not a lattice composition (A-09). If the excess Te were lost on annealing, at the density of elemental Te (6.24 g cm⁻³, recalled) the volume per Sn would fall from 62.8 + 34.0 = 96.8 Å³ to 62.8 Å³, a thickness loss of about 35 %; the thickness after annealing is not measured (B-03).

**Literature.** C-007 states bulk holes of 10²⁰–10²¹ cm⁻³ in SnTe films; it does not address the Te:Sn ratio.

**Alternatives.** (i) A different native-defect balance, or Bi from the buffer diffusing into SnTe on annealing (recalled, not tested); (ii) a Te-rich second phase, which does not dope the lattice; (iii) a change in thickness changing n3D.

**Standard practice.** Composition by a method with stated accuracy; sheet density as well as volume density; the lattice constant from XRD (P-13, P-15, P-29).

**Strongest reading (authors' reply considered).** The abstract says only "suggestive of", and all three films are p-type with a higher hole density at 100 °C, consistent with stronger vacancy doping there. The hedge does not cover the paper's own numbers: a vacancy density of 8 × 10²¹ cm⁻³ is not compatible with 5.5 × 10²⁰ cm⁻³ holes (p. 5, Fig. 2e), and "approach the 1:1 stoichiometry" rests on Fig. S2, which was not supplied. Established: p-type, higher hole density at 100 °C. Not established: the composition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2e, p. 5 (Te:Sn ≈ 2:1); paper: Fig. 2e (n3D); C-007
- **Would settle it:** composition by a quantitative method for a thin film, the out-of-plane lattice constant from XRD, and measured film thickness for each film.
- **Summary:** Higher p in the 100 °C film is shown; the quoted 2:1 Te:Sn cannot be Sn vacancies at the measured hole density, and composition data are not supplied.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-09, A-10 (G-01, G-02, C-06)
- Registry changes made in this phase: none
