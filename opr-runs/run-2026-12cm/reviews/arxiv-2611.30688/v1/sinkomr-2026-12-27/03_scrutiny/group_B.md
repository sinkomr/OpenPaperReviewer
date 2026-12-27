# Phase 3: Group B, Samples, methods and availability

### B-01: growth method

**Check.** [25] grows Cr2Ge2Te6 from Cr:Ge:Te = 10:13:77 [C-007], a Ge-Te flux, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited procedure is a Te-rich self-flux growth.

### B-02: enrichment of the crystal

**Claim (verbatim).** "the sample grown with isotopically enriched 70Ge" (Sec. IV.B)

**Internal evidence.** No purity of the source Ge, and no composition measurement of the crystal. The spectra themselves are good evidence of high enrichment: A5g collapses to one line at 300.6 cm^-1 (Fig. 3c) and shifts by the amount expected for 70Ge. Estimate from this review's fit of the vector traces: any 70-72 line near 298.7 cm^-1 is below roughly 5% of the main line. With pair weights p^2 and 2p(1-p), 2(1-p)/p < 0.05 gives p above about 0.97, if the remainder is mostly 72Ge. This is an estimate, not a measurement.

**Literature.** Nothing to check.

**Alternatives.** A collapse caused by something other than isotopes (crystal quality, strain) would not also move A5g and Eg5 by the mass-scaling amount.

**Standard practice.** An isotope study normally states the source purity and preferably measures the crystal composition (P-10, unverified judgement).

**Strongest reading.** The crystal is strongly 70Ge-enriched; the number is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; Fig. 3c
- **Would settle it:** The stated source purity, or a mass-spectrometric measurement of the crystals.
- **Summary:** Strong enrichment is evident from the spectra, but its level is never stated or measured.

### B-03: sample quality

**Check.** The same set of modes at the same positions below 220 cm^-1 (Figs. 1, 2) shows that the enriched crystal is CGT with narrow lines. No diffraction, composition, magnetization or quantitative linewidth comparison is given, so "high quality" is only qualitative. A caveat is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-2
- **Would settle it:** Linewidths side by side, or XRD, EDX or TC data for both crystals.
- **Summary:** The spectrum identifies the phase; quality is not quantified.

### B-04: phonon calculation

**Claim (verbatim).** "Phonon calculations were performed within the direct method as implemented in Phonopy" (Sec. IV.C)

**Internal evidence.** Code, functional, cutoff, meshes and supercell are given. Two things needed to repeat Table I are not: the spin configuration (and any Hubbard U) of this ferromagnet, and how the masses of a mixed pair were placed in a periodic cell. A periodic calculation presumably gives every dimer the same pair; it cannot by itself show that a mode in a randomly mixed crystal stays on one dimer.

**Literature.** [14] states that its calculation used a ferromagnetic cell [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State the magnetic order and the mass assignment (P-8).

**Strongest reading.** A standard direct-method calculation was run; the description is incomplete.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C; C-001
- **Would settle it:** Two sentences giving the spin configuration and the mass assignment.
- **Summary:** Magnetic state and isotope assignment are not described.

### B-05: data availability

**Check.** The text reads "openly available in [repository name] at ..., reference number [reference number]". No data can be located from it (P-1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability, p. 4
- **Would settle it:** A repository identifier, or a corrected statement.
- **Summary:** The statement is an unfilled template.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
