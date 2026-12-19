# Group F: Citations, discussion and significance

### F-01: An experimentally constrained description of the electronic structure

**Claim (verbatim).** "These findings establish an experimentally constrained description of the electronic structure of (In)GaSb/AlGaSb quantum dots" (Abstract)

**Internal evidence.** What is constrained by data: the zero-field GS and ES energies of Sample C fix an effective geometry within about ±3 nm (B-02); the electron p-like and s-like orbital branches follow the calculated field dependence at 9 T within a few meV for three samples (D-01), a result set largely by the electron mass (C-02). What is not: the effective geometry is not unique, differs from the AFM geometry (B-04), and carries no uncertainty (B-03); the hole states and their mixing are calculated, not measured here (D-04); the dependence on In content (E-01, E-02, E-03, E-05) is a calculation with one measured In-containing sample at 3 % against a calculated range of 0-12 %, and its only data link is the GS slope of 4.4 meV/% taken from [13] (E-04). The abstract's final sentence draws a design conclusion (F-08) from the In-dependent part.

**Literature.** [13] (C-001) provides the GS slope; [15] (C-003) provides indirect support for a dense hole spectrum.

**Alternatives.** Not applicable beyond B-04, D-01, D-04.

**Standard practice.** Wording that matches what the data test (P-11, P-12, P-13): here the constrained part is the electron-shell energy structure of dots with 0-3 % In.

**Strongest reading.** The measurements constrain a model of the electron shell structure of dots with 0-3 % In, and are consistent with the calculated hole spectrum; the hole structure and the In-content trends are calculated predictions that the data do not test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Figs. 3-4 (calculation only); paper: Table I (In only in Sample A)
- **Would settle it:** a measurement sensitive to the hole states and a sample set spanning In content (for example the 0-8 % series of [13]) measured in a field.
- **Summary:** The data constrain the electron-shell part of the model; hole states and In-content trends are calculated and untested, so "establish an experimentally constrained description" is too broad.

### F-02: Calculations reproduce the emission shifts [13]

**Check.** [13] (C-001): measured -4.4 ± 0.3 meV/% and calculated -4.3 ± 0.3; measured -2.0 ± 0.3 meV/ML and calculated -2.1 meV/ML, "well predicted". "Accurately" is justified within these uncertainties. The cited work is an unrefereed preprint.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [13] reports -4.4 against -4.3 meV/% and -2.0 against -2.1 meV/ML.

### F-03: Sensitivity to geometry and Gamma-L competition [14]

**Check.** [14] (C-002) simulates the transition between direct (Gamma-Gamma) and indirect (Gamma hole to L electron) transitions as a function of QD depth and diameter and finds the crossover moves rapidly with them. The statement is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** [14] shows the Gamma-L crossover depends strongly on QD depth and diameter.

### F-04: Closely spaced hole states in earlier spectroscopy [15]

**Check.** [15] (C-003): the simulated positive-trion absorption is a quasi-continuous band "due to low separation of hole states" and the PLE of the Xc line agrees with it; the HH-LH mixing is raised as a possibility (fine-structure splitting, 1.5 % LH admixture in the hole GS). The paper words the mixing as "possibly". The claim as worded is within what the source shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** [15] reports a dense hole spectrum in simulation and a PLE that agrees with it; HH-LH mixing is a possibility there.

### F-05: Closely spaced hole states provide a relaxation pathway

**Claim (verbatim).** "The closely spaced hole states found in our calculations (see Fig.4(b)), whose dense spectrum is also supported by quasi-resonant spectroscopy of individual InGaSb/AlGaSb QDs [15], provide a pathway for the captured excitonic complex to relax before recombination." (Sec. IV, p. 8)

**Internal evidence.** The hole spectrum is a calculation (Fig. 5b,c); the pointer "Fig.4(b)" is wrong, since Fig. 4b shows ES-GS separations, not hole levels (Fig. 4d or 5b,c is meant: a Cosmetic error). No relaxation or population measurement is shown: the paper's discussion of populations (p. 6 and 8) says that they prevent extracting diamagnetic shifts and g-factors. [15] supports the dense spectrum (F-04), not the relaxation path.

**Literature.** C-003.

**Alternatives.** Relaxation through the QW and disorder-mediated processes ([19], unpublished, not read).

**Standard practice.** A time-resolved or polarization-resolved measurement (P-12).

**Strongest reading.** The calculated hole manifold is dense enough to allow relaxation among its levels; that it is the pathway is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 8; C-003
- **Would settle it:** time-resolved PL of the ES and GS in a field, or the phonon-assisted relaxation rates for the calculated hole levels.
- **Summary:** The dense hole spectrum is calculated and supported in [15]; the relaxation pathway is not measured, and the figure pointer is wrong.

### F-06: Larger hole spacing may favour spin preservation

**Claim (verbatim).** "The stronger HH character and larger energy separations of the excited hole states obtained here with In incorporation may therefore favour spin preservation by reducing both spin mixing and thermal access to excited states." (Sec. IV, p. 8)

**Internal evidence.** The inputs are calculated HH weights and level spacings (E-01). The largest gap is 7 meV at 12 % In (Fig. 4d), against a thermal energy of 0.34 meV at 4 K: the thermal-access argument matters at higher temperatures, and the temperature is not stated for the application. No spin-relaxation, polarization-memory or g-factor measurement or calculation is shown. The claim is worded as a possibility ("may").

**Literature.** [31, 32] are cited for the background; not opened.

**Alternatives.** Spin relaxation by other routes (QW spill-out discussed in E-03 itself works against it).

**Standard practice.** A spin-relaxation estimate or measurement (P-12).

**Strongest reading.** A hypothesis that follows qualitatively from calculated HH character; no evidence in the paper bears on spin preservation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 8 (no spin data or calculation)
- **Would settle it:** a calculation or measurement of hole-spin relaxation against In content.
- **Summary:** A hedged hypothesis; the paper presents no spin evidence, and its own spill-out result points the other way.

### F-07: Population effects prevent extraction of diamagnetic coefficients and g-factors

**Check.** The paper states this as a limitation of its data (the several multi-carrier configurations and the field-dependent feeding). The fitted GS bands in Fig. 6d-f are single bands with a few-meV field shift, so the claim of not extracting coefficients is a restrained statement. It limits rather than extends the claims.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A stated limitation, consistent with the single broadened GS band in Fig. 6.

### F-08: Importance of valence-band confinement for engineering

**Claim (verbatim).** "highlight the importance of considering valence-band confinement when engineering the optical and magnetic properties of telecom quantum emitters" (Abstract)

**Internal evidence.** The calculations show hole levels, HH/LH character and hole localization changing strongly with In content (E-01, E-02). A recommendation to consider valence-band confinement follows from that as a design caution; it asserts no measured effect. The paper hedges the strongest consequence ("may"). The "magnetic properties" half of the claim rests only on literature for other systems ([33], [34], not opened; compare F-11, which is Unsupported), so the claim is Supported as a design caution for the optical properties and as a pointer, not as a shown result, for the magnetic ones (Phase 7 note).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A statement of importance is usually backed by a calculation or measurement of the effect on a device parameter; here the calculated trends serve.

**Strongest reading.** The calculated trends are a reason to include hole confinement in design.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-4; paper: Sec. V
- **Summary:** A hedged design recommendation resting on the calculated hole trends of E-01 and E-02.

### F-09: Full electronic structure is essential for control beyond the emission wavelength

**Check.** A background motivation; the paper's own introduction supports it with the emission-shift control of [13] (C-001) and the excited-state absorption of [15] (C-003). Not a testable result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Motivation, in line with [13] and [15].

### F-10: High uniformity, low strain and single-photon telecom emission

**Check.** Uniformity: [13] (C-001) reports ensemble inhomogeneous broadening "well-below 7 meV across all samples". Low strain: the paper's own Fig. 3 and B-05 (mismatch 0.24 %). Single-photon telecom emission: [15] (C-003) reports single-photon emission from InGaSb/AlGaSb QDs near 1500 nm; [9] (S-band, not opened, not relied on). No measurement in this paper itself addresses these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Summary:** [13] and [15] support uniformity and single-photon telecom emission; the strain value is checked in B-05.

### F-11: Routes to tune the magneto-optical properties

**Claim (verbatim).** "this sensitivity of the hole wavefunction suggests routes to tune the magneto-optical properties of these QDs, which is relevant for spin-photon interfaces" (Sec. V, p. 8)

**Internal evidence.** No g-factor or other magneto-optical property is calculated against In content, and the measured data show no hole-state property. The sentence rests on the E-02 calculation and on literature on g-factor tuning in other systems ([12], [33]-[36], not opened). The wording is a suggestion.

**Literature.** Not opened.

**Alternatives.** Not applicable.

**Standard practice.** A g-factor calculation for the dot with the In variation (P-12).

**Strongest reading.** A suggestion for future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 8, Sec. V p. 8 (no g-factor calculation)
- **Would settle it:** the electron and hole g-tensors calculated for the dot against In content.
- **Summary:** A suggestion with no calculation of the property it refers to.

## Group F summary

- Verdicts: 7 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04, F-08
- Registry changes made in this phase: none
