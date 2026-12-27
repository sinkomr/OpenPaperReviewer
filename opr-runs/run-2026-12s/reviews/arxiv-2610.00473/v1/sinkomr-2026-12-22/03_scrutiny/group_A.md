# Group A: platform and spectrometer

### A-01: New platform demonstrated

**Claim (verbatim).** "Here we demonstrate a new platform for realizing and probing such systems." (Abstract)

**Internal evidence.** Figs. 2e, 3b and 4b show junction-read spectra of three structures with resonances whose frequencies follow geometry (B-03, B-06) and, weakly, gate voltage.

**Literature.** Josephson spectrometry is established [C-007, C-008]; graphene-plasmon/cavity anticrossing was seen earlier by on-chip THz at 20 K [C-004].

**Alternatives.** Resonances could come from the coupler and bias circuit; the paper models the circuit, assigns two such modes (C1, C2) and the NbN modes follow the fit in Fig. 2e.

**Standard practice.** A demonstration needs measured spectra on each structure (P-7), which are shown. Device count is not stated (P-10).

**Strongest reading.** A junction spectrometer coupled to NbN-based van der Waals cavities returns resolvable cavity resonances at about 10 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3b, 4b; C-008
- **Summary:** Spectra of three cavity structures are shown and the main resonances are resolved.

### A-02: Base temperature

**Check.** Stated operating condition; 10 mK and no mixing-chamber rise are asserted and ordinary for DC-biased fW-pW circuits (P-4). Electron temperature in the samples is not measured, as the paper itself notes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Summary:** Routine operating statement; electron temperature is not claimed.

### A-03: Lower heat load and peak field

**Claim (verbatim).** "the Josephson spectrometer reduces heat loads and peak electric fields by several orders of magnitude (Fig. 1c)" (p.1, Fig. 1c)

**Internal evidence.** Fig. 1c gives ranges of incident and absorbed power for the two methods; no peak electric field is plotted or calculated in the main text. The parameters are in the Supplementary Information, not supplied.

**Literature.** The DC-biased junction source is low power [C-008].

**Alternatives.** Comparison depends on which time-domain system and which dissipation is counted (bias-line dissipation versus absorbed sub-THz power).

**Standard practice.** A comparison of this kind states both parameter sets (P-4); they are absent from the main text.

**Strongest reading.** The junction scheme plausibly dissipates far less than pulsed optical excitation; the factor and the field comparison cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** The Supplementary Information with the parameters and a peak-field estimate for both methods.
- **Summary:** Parameters are in unsupplied material and no field values are shown.

### A-04: Frequency resolution

**Claim (verbatim).** "while also improving frequency resolution by up to two orders of magnitude." (p.1)

**Internal evidence.** No emission linewidth or resolution is measured in this paper. The narrowest resolved feature (Fig. 2e, about 2 GHz) is a sample resonance, not an instrument test.

**Literature.** An earlier Al-junction spectrometer with resistive lines reports a linewidth upper bound of 100 MHz [C-008], which against time-domain resolutions of order 10 GHz (my assumption) is about 100 times finer.

**Alternatives.** Voltage noise on the bias line, electron heating and I-V averaging all broaden the emission and are circuit specific.

**Standard practice.** The linewidth of the spectrometer used should be measured or estimated (P-12).

**Strongest reading.** Sub-GHz resolution is plausible for this class of instrument; it is not shown for this circuit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.1; C-008
- **Would settle it:** A measured upper bound on the emission linewidth in this circuit.
- **Summary:** Plausible from the cited technique, not demonstrated for this device.

### A-05: Couplings of 1-2 µeV

**Claim (verbatim).** "the sub-GHz frequency resolution enables us to observe couplings down to the 1-2 µeV level" (p.1-2)

**Internal evidence.** The stated evidence is hybridization of coupler modes with graphene modes, described in the Supplementary Information. 1-2 µeV is 0.24-0.48 GHz (E/h). Nothing in the main figures shows a splitting of that size.

**Literature.** No outside source bears on this device.

**Alternatives.** A sub-GHz frequency shift can come from gate-dependent loading or slow drift as well as mode coupling.

**Standard practice.** A fitted splitting with uncertainty would be expected (P-12, P-14).

**Strongest reading.** Not assessable from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.1-2, p.5
- **Would settle it:** The Supplementary Information with line cuts and fitted couplings.
- **Summary:** Evidence is only in unsupplied material.

### A-06: Current-impedance relation

**Check.** Standard inelastic Cooper-pair tunnelling relation, I = I0^2 Re Z/(2V), valid for weak coupling; the mechanism is described in [C-007] (the explicit formula is standard P(E) theory, not re-derived from the source). The main text does not show that the condition holds here (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2; C-007
- **Summary:** Textbook relation correctly quoted.

### A-07: First application to vdW systems

**Claim (verbatim).** "the Josephson spectrometer, which we here apply to vdW systems for the first time" (p.1)

**Internal evidence.** Asserted.

**Literature.** Searches in this review found no earlier Josephson-junction spectroscopy of a van der Waals heterostructure; a search cannot establish absence.

**Alternatives.** Not applicable to a priority statement.

**Standard practice.** Priority claims are ordinarily worded as 'to our knowledge' (P-7).

**Strongest reading.** No counter-example was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p.1
- **Summary:** No earlier example found in a limited search.

### A-08: First viable approach at THz and mK

**Claim (verbatim).** "Taken together, these components offer the first viable approach to probing vdW-based cavity quantum matter at THz frequencies and at mK temperatures." (p.1)

**Internal evidence.** The measurements reach 190 GHz at most (p.2), which is sub-THz. No survey of alternatives is given beyond Fig. 1c.

**Literature.** On-chip THz spectroscopy had already observed anticrossing between graphene and graphite-gate cavity plasmons at 20 K [C-004]; that is not a millikelvin measurement.

**Alternatives.** Other millikelvin high-frequency methods may exist; this review did not survey them exhaustively.

**Standard practice.** The claim should be limited to the demonstrated band and temperature (P-7, P-8).

**Strongest reading.** A millikelvin, DC-driven route to sub-THz (below about 0.2 THz) spectroscopy of van der Waals cavities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.1-2; C-004
- **Would settle it:** A statement of band and a comparison with other millikelvin methods.
- **Summary:** Demonstrated band is sub-THz; 'first viable' is not shown.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: A-04 and A-08 set to Headline no
