# Group B: Beamline and endstation

### B-01: ref 21 gives resolving power and stretching

**Check.** Ref 21 [C-001] plots calculated resolving power contributions (its Fig. 4) and rms pulse stretching (its Fig. 5) for the three high-resolution gratings, with parameters matching Table II (its Table 1, where the 700 l/mm grating is named HEG, not HRG).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref 21 contains the calculated resolving power and pulse stretching.

### B-02: ref 21 gives transmitted pulse energy

**Claim (verbatim).** "the calculated resolving power and transmitted pulse energy of each grating as a function of photon energy … have been reported in Ref. 21." (p. 3)

**Internal evidence.** Asserted by citation.

**Literature.** The full text read (OSTI copy, 12 pages) has five figures: scheme, stretching scheme, layout, resolving power and pulse stretching. It has no curve or table of transmitted pulse energy or transmission [C-001].

**Alternatives.** The quantity may be in a different design document; the OSTI copy is marked as a submitted version and the publisher page was blocked, although the text read carries the journal pagination.

**Strongest reading.** Ref 21 reports resolving power and stretching (B-01), not transmitted pulse energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 3
- **Would settle it:** cite the source that has the transmission curves, or show them.
- **Summary:** The cited design paper contains no transmitted pulse energy.

### B-03: achieved flux of 10^15 ph/s/eV

**Claim (verbatim).** "Spectral brightness (ph s−1 eV−1) 1015 1015", Designed and Achieved, with the caption pointing to ref 21 (Table I)

**Internal evidence.** No flux measurement appears anywhere. FIMs are said to measure flux (p. 4) but no FIM data are shown (E-01). The unit, ph s−1 eV−1, is a spectral flux, not a brightness.

**Literature.** Ref 21 is a design study and states "There are no experimental data presented in this article" [C-001]; a search of its text found no flux value. It cannot support the Achieved column. The chemRIXS paper quotes up to 2×10^15 ph/s (not per eV) at its interaction point in a low-resolution mode [C-006], so the order of magnitude is not implausible.

**Alternatives.** The number may come from unpublished commissioning measurements.

**Defence pass.** The Table I caption says the figure refers to the MEG grating performance of ref 21. That names the source but does not say the value is calculated or unmeasured, the column is headed Achieved, and no such value was found in ref 21. Severity stays Major.

**Standard practice.** Measured flux at the sample against photon energy, with grating, slit and repetition rate (P-10).

**Strongest reading.** A design-level figure of order 10^15; no achieved value is documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; C-001
- **Would settle it:** a measured flux curve with its settings.
- **Summary:** The achieved flux has no measurement in the paper, and its cited source is a design study.

### B-04: achieved spot size

**Check.** No knife-edge scan or beam image is shown, although the breadboard is said to support knife-edge scans (p. 6). No spot size is given for any measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, p. 6
- **Would settle it:** knife-edge widths at the interaction point over the stated range.
- **Summary:** The achieved 10–200 µm range is asserted without data.

### B-05: diffractometer motion specifications

**Check.** Specifications are listed with no acceptance-test data (P-2). The sphere of confusion bound, 45 µm, is larger than the ≈20 µm vertical beam used in the design (p. 7); whether the illuminated spot stays fixed during a θ scan cannot be told from it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 7
- **Would settle it:** measured sphere of confusion and repeatability.
- **Summary:** Hardware figures are given without test data.

### B-06: cryostat base temperature

**Check.** LBCO was measured at 25 K (Fig. 14), close to the stated ≈20 K. No base-temperature reading at the sample is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 14
- **Summary:** Operation at 25 K is consistent with the stated approximate base temperature.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
