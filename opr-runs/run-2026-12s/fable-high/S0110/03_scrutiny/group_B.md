# Group B: Samples, structure and the superconducting transition

### B-01: Tc ≈ 5.8 K

**Claim (verbatim).** "The thin film exhibit a superconducting transition temperature TC ≈5.8 K." (Abstract; Sec. 3.1, p. 4; Fig. 1a)

**Internal evidence.** Fig. 1(a) is vector data, so the points can be read exactly: R = 0 at every point up to 5.29 K, R = 7.25 Ω at 5.78 K, and 7.55 to 7.60 Ω from 6.37 K to 15 K. The film is superconducting, and the whole transition lies between 5.29 K and 5.78 K. No point lies inside the transition, so "5.8 K" is the first point on the resistive side (96% of the normal resistance), an onset value; the zero-resistance temperature is somewhere between 5.3 K and 5.8 K. The same value appears in the abstract, the text and the figure label. The measuring current for R(T), the criterion for Tc and the cryostat used are not stated, and no uncertainty is given (P-3, P-5).

**Literature.** Not needed for the value itself.

**Alternatives.** A thermometer offset between sensor and film would shift the value; the paper gives no check, but nothing in the conclusions depends on Tc to better than about 0.5 K.

**Standard practice.** A Tc is normally quoted with its criterion (onset, midpoint or zero resistance) and transition width. The data bound the width to less than 0.5 K, which supports "sharp". The missing criterion is a note.

**Strongest reading.** A superconducting transition completed between 5.3 K and 5.8 K, onset about 5.8 K: the claim as written, given its "≈".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), vector data
- **Summary:** R is zero up to 5.29 K and 7.25 Ω at 5.78 K; the transition lies in between. 5.8 K is the onset; no criterion or uncertainty is stated.

### B-02: Film thickness

**Check.** The inset of Fig. 3(c) is a cross-section with a marker across the film and the label "Thickness: 128 nm"; the same value is used throughout the paper. The inset has no scale bar of its own, so the number cannot be re-measured from the figure, and no uncertainty is given, but nothing in the conclusions depends on it beyond the order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cross-sectional SEM inset labelled 128 nm, used consistently; cannot be re-measured from the figure, and nothing depends on its precision.

### B-03: The higher Tc reflects disorder, microstructure and strain

**Claim (verbatim).** "This pronounced enhancement of TC demonstrates that the superconducting state in the sputtered film is modified from that of bulk Molybdenum, reflecting the influence of disorder, microstructural evolution, and strain associated with thin-film growth." (Sec. 3.1, p. 4)

**Internal evidence.** That the film differs from bulk Mo is shown: Tc near 5.8 K (B-01) and R(294 K)/R(6.4 K) = 6.89/7.55 = 0.91. The cause is asserted: no composition, strain or disorder measurement is reported, and the diffraction pattern does not show bcc Mo as the main phase (B-04, B-05).

**Literature.** Sputtered cubic molybdenum nitride gives the same combination: "polycrystalline γ-Mo2N films with RRR < 1 display Tc = 8 K", and one room-temperature DC-sputtered film there has RRR 0.88 and Tc 5.80 K [C-005]; 130 nm Mo₂N films show Tc of 5.2 to 5.6 K [C-006]. The bulk Mo value was not checked in this run.

**Alternatives.** A compound phase formed with residual gas. Estimate: at the stated base pressure, 3 × 10⁻⁶ mbar, the N₂ impingement rate at 300 K is P/√(2πmkT) ≈ 8.6 × 10¹⁸ m⁻² s⁻¹; 128 nm in 15 min is a Mo arrival rate of 9.1 × 10¹⁸ m⁻² s⁻¹ (paper's Mo density, p. 9). The two are comparable, so substantial incorporation is possible; how much depends on sticking and argon purity, which are unknown. Nothing in the paper separates this from disorder in elemental Mo.

**Standard practice.** P-11, P-7: a Tc this far from the bulk value calls for a composition and phase check.

**Strongest reading.** The film's superconducting state differs from bulk Mo. Why is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), Fig. 3(a), p. 3 (base pressure, rate); C-005; C-006
- **Would settle it:** a composition analysis of the film (N, O, C content) and the diffraction pattern indexed with the wavelength stated.
- **Summary:** The film clearly differs from bulk Mo, but the cause is asserted; a cubic Mo-nitride-like phase with the same Tc and RRR [C-005] is not excluded.

### B-04: Diffraction shows crystalline Mo together with Mo oxides

**Claim (verbatim).** "The diffraction pattern reveals the coexistence of crystalline Mo and molybdenum oxide phases, indicating that the deposited film is not a single-phase metallic Mo film." (Sec. 3.2.1, p. 5; Fig. 3a)

**Internal evidence.** Peaks in the vector data of Fig. 3(a): 17.80°, 20.47°, 29.07°, 34.21°, 35.80° (heights 367, 44, 116, 29, 19) and a bump of height 3 to 5 at 32.13°. The wavelength is not given, so the indexing cannot be checked directly (P-5, P-23). Two checks need no wavelength. (1) bcc Mo requires sin²θ(211)/sin²θ(110) = 3. With (211) at 32.13°, (110) belongs at 18.39°; the label sits near 19°, and from 18.0° to 19.9° the curve falls monotonically with no maximum. Crystalline Mo rests on one bump of about 1% of the main peak. (2) The five clear peaks have sin²θ in the ratio 3 : 3.96 : 7.89 : 10.84 : 11.84, within 1.4% of 3 : 4 : 8 : 11 : 12, the sequence (111), (200), (220), (311), (222) of one face-centred cubic phase with λ/a = 0.178 ± 0.001. The figure assigns them to four MoO₂ reflections and one of MoO₃.

**Literature.** If the strongest peak is MoO₂ (020) as labelled, with b = 4.867 Å [C-008], the wavelength is 0.753 Å and the cubic cell has a = 4.22 to 4.25 Å; sputtered cubic γ-Mo₂N has a = 4.20 to 4.33 Å [C-005]. A hypothesis only: it rests on a wavelength inferred from a label.

**Alternatives.** A cubic nitride, carbide or oxynitride; an oxide mixture as proposed.

**Standard practice.** P-23: wavelength and reference d-spacings; neither is given.

**Strongest reading.** The film is not single-phase bcc Mo. Which phases are present is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) vector data; C-008; C-005
- **Would settle it:** the wavelength and incidence angle, with a table of observed and reference d-spacings for each phase named.
- **Summary:** Not single-phase bcc Mo, yes; but no wavelength is given, the Mo labels sit on no real peak, and the five strong peaks fit one cubic phase.

### B-05: The prominent peaks are Mo

**Claim (verbatim).** "The prominent diffraction peaks are attributed to crystalline Mo, while additional reflections can be indexed to Mo-oxide phases, including MoO₂ and MoO₃, as shown in Figure 3 (a)." (Sec. 3.2.1, p. 5)

**Internal evidence.** Fig. 3(a) shows the opposite. The three strongest peaks (17.80°, 29.07°, 20.47°) carry the figure's own MoO₂ and MoO₃ markers. The two Mo markers are on the falling tail near 19°, where there is no local maximum, and on the bump at 32.13°, whose height is about 1% of the strongest peak. The caption says only that reflections "from Mo, MoO₂, and MoO₃" are present.

**Literature.** Not needed.

**Alternatives.** None: this is a mismatch between a sentence and the figure it points to.

**Standard practice.** P-14: text and figure should agree.

**Strongest reading.** By the figure's own labels, the prominent peaks are assigned to oxides and Mo is at most a trace feature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and its labels, p. 6
- **Would settle it:** correcting the sentence to match the figure, or the figure to match the sentence, with the indexing table asked for under B-04.
- **Summary:** In Fig. 3(a) the prominent peaks are labelled MoO₂ and MoO₃; the Mo labels sit on a tail with no maximum and on a bump of about 1% height.

### B-06: The 821 cm⁻¹ Raman hump is MoO₃

**Claim (verbatim).** "A broad hump centered on 821 cm-1 is observed, which can be attributed to the characteristic vibrational modes of MoO₃ [31]." (Sec. 3.2.2, p. 6; Fig. 3b)

**Internal evidence.** The vector data of Fig. 3(b) show one hump with its maximum between about 790 and 825 cm⁻¹, roughly 25 units high on a background that spans about 480 units, and about 250 cm⁻¹ wide at its base (minima near 620 and 1070 cm⁻¹). The observation is as described. Nothing else in the spectrum is assigned.

**Literature.** Crystalline α-MoO₃ has a line at 820 cm⁻¹ and a second at 996 cm⁻¹ [C-007, full text]. The spectrum shows no separate feature at 996 cm⁻¹, and the hump is far broader than a crystalline line would be expected to be (the width comparison is the reviewer's judgement; no linewidth was taken from a source). The cited reference [31] is a study of MoO₂ nanosheets as SERS substrates; its abstract does not mention MoO₃ or a band near 821 cm⁻¹, and its full text could not be opened [C-011].

**Alternatives.** Mo-O stretching in a disordered or amorphous surface oxide of unspecified stoichiometry; a native oxide skin on the film, which a 532 nm probe of a metal samples preferentially.

**Standard practice.** P-24: an assignment to a named crystalline phase normally rests on its set of lines.

**Strongest reading.** A weak, broad band near 800 to 820 cm⁻¹, consistent with Mo-O bonding somewhere in the probed surface layer. That it is MoO₃, and that the oxide lies between grains and not on the surface, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) vector data; C-007; C-011
- **Would settle it:** a reference spectrum or a source giving the assignment, and a depth-resolved probe (XPS with sputtering, or cross-sectional TEM/EELS).
- **Summary:** A weak broad hump near 800-820 cm⁻¹ is there; one hump without the 996 cm⁻¹ line does not identify MoO₃, and [31] is a paper on MoO₂.

### B-07: Granular, closely packed surface

**Check.** Fig. 3(c) (scale bar 100 nm) shows a fine, closely packed granular texture over the whole field, with features of the order of 10 to 20 nm. The description matches the image. The later summary calls the same image "patchy"; that inconsistency is taken up under B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plan-view SEM image shows a uniform, closely packed granular texture, as described.

### B-08: Consistent evidence of structural and morphological inhomogeneity

**Claim (verbatim).** "Overall, the GI-XRD, Raman, and SEM measurements provide consistent evidence of structural and morphological inhomogeneity in the Mo thin film." (Sec. 3.2.3, p. 6)

**Internal evidence.** The three measurements do not say this. The SEM paragraph, four sentences earlier, reports "a uniform granular structure" and a film that "appears continuous across its thickness"; the summary then describes the same image as "patchy surface morphology" (P-12). Diffraction and Raman average over the illuminated area and carry no spatial information; the paper says so itself for diffraction ("do not … determine the distribution of the Mo and Mo-oxide phases at the nanoscale", p. 6). The phase content they indicate is itself unsettled (B-04, B-06).

**Literature.** Not needed.

**Alternatives.** A single-phase granular film with a surface oxide would give the same three results.

**Standard practice.** P-9: inhomogeneity at the scale of weak links is shown by a spatially resolved probe (TEM, EDS or EELS maps); none was used.

**Strongest reading.** The film is granular and is not single-phase bcc Mo. Spatial inhomogeneity of phases is not shown, and the SEM result as first described points the other way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Sec. 3.2.3, p. 6 ("uniform granular structure" against "patchy"); Sec. 3.2.1
- **Would settle it:** cross-sectional TEM with elemental mapping.
- **Summary:** SEM is first reported as uniform, then as patchy; XRD and Raman have no spatial resolution. Inhomogeneity at the grain scale is not shown.

### B-09: The role of intrinsic weak links

**Claim (verbatim).** "The schematic microstructure and corresponding asymmetric transport highlight the role of intrinsic weak links in the nonreciprocal response of the granular superconducting film." (Fig. 2 caption, p. 5)

**Internal evidence.** Fig. 2(a) is a drawing, not an image of the film. Fig. 2(b) is the forward sweep of Fig. 1(b). No measurement tests for Josephson coupling (no field modulation of the critical current, no response to microwaves, no temperature dependence of Ic compared with a junction model). The text is more careful than the caption: "A plausible mechanism can be proposed", and "the GIXRD results alone do not establish the presence of Josephson weak links". The conclusion then states that the response "cannot be attributed solely to an intrinsic weak-link … mechanism". The caption asserts a role that the paper's own conclusion withdraws.

**Literature.** Hysteresis of this kind does not depend on the nature of the conductor; it appears in plain films and bridges [C-002, C-003].

**Alternatives.** Self-heating of a homogeneous film gives the same curve (the paper's own later position). The "nonreciprocal response" itself is not present in the data (C-02).

**Standard practice.** P-7, P-10: a mechanism named in a caption should rest on a measurement.

**Strongest reading.** Weak links are a hypothesis the paper raises and does not test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: Fig. 2 and caption, p. 5; Conclusion, pp. 10-11
- **Would settle it:** critical current against small magnetic field on a patterned bridge, or rewording the caption as a hypothesis.
- **Summary:** A drawing plus one I-V sweep; no test of Josephson coupling. The text treats weak links as a hypothesis and the conclusion sets them aside.

### B-10: NbN does not form oxide weak links

**Claim (verbatim).** "NbN is highly stable against oxidation under the present conditions and, therefore, is not expected to develop oxide-mediated Josephson weak links similar to those proposed in the Mo film." (Sec. 3.2.4, p. 7)

**Internal evidence.** Asserted. The paper gives nothing on the NbN film beyond "100 nm": no growth method, no R(T) or Tc, no diffraction, Raman or SEM. The property is not shown for this sample (P-6).

**Literature.** No source is cited, and none was checked in this run.

**Alternatives.** Sputtered nitride films can be granular for reasons other than oxidation; whether this one is cannot be told from the paper.

**Standard practice.** A control sample is normally characterised by the same methods as the sample it controls for.

**Strongest reading.** A reasonable expectation, not a demonstrated property of the film measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 and Sec. 3.2.4, pp. 3-4, 7 (no NbN characterisation)
- **Would settle it:** R(T), diffraction and SEM of the NbN film, with its growth conditions.
- **Summary:** Stated without any characterisation of the NbN film; the control's microstructure is unknown.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (B-03), B-04 (B-03, B-08), B-08 (B-09), B-10 (D-06)
- Registry changes made in this phase: none
