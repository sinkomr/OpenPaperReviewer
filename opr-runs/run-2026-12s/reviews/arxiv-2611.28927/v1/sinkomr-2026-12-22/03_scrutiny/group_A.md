# Group A: Samples, deposition and measurement method

### A-01: samples, deposition and measurement method

**Check.** Targets, pressures, rates and substrates are given. With bulk molar volumes (Mo 9.33, Si 12.06 cm3/mol) x = 1/(1+1.29 r_Mo/r_Si); rates of 1-4.5 and 0.8-1.3 A/s span x = 0.12-0.50, which contains 0.14-0.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. II A
- **Summary:** Deposition conditions are stated; the x range follows from the stated rates.

### A-02: samples, deposition and measurement method

**Claim (verbatim).** "The Si fraction x was calculated from the calibrated deposition rates" (Sec. II A, Eq. (1))

**Internal evidence.** Eq. (1) is n = d*rho/M for each species. The text then speaks of r_Mo and r_Si, symbols absent from the equation. Densities used are not stated; no EDS, XPS, EELS or RBS result appears.

**Literature.** A MoSi study writes the same rate ratio with a prefactor 1.286 [C-002], which agrees with the 1.29 computed here.

**Alternatives.** Sticking coefficients, resputtering and a film density differing from bulk would move x; nothing in the paper excludes this.

**Standard practice.** Composition of co-sputtered alloys is normally checked on at least a few films (P-7).

**Strongest reading.** x is a nominal, rate-derived value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, Eq. (1); C-002
- **Would settle it:** EDS, XPS or RBS on films spanning the x range.
- **Summary:** The formula is standard, but composition is nominal: no independent composition measurement is reported.

### A-03: samples, deposition and measurement method

**Claim (verbatim).** "The correction factor for finite sample geometry was applied according to the van der Pauw formalism, with values in the range 3.11–4.31 depending on sample dimensions." (Sec. II D)

**Internal evidence.** No geometry, probe spacing, sample size or per-sample factor is given. Every R-square value in the paper scales with this factor.

**Literature.** Recollection, not checked in this run: the van der Pauw relation depends on the ratio of two measured resistances, not on sample dimensions, while an infinite-sheet collinear probe has pi/ln2 = 4.53 with smaller factors for finite samples.

**Alternatives.** A wrong or mixed convention would rescale R-square by up to 4.53/3.11 = 1.46.

**Standard practice.** State probe geometry, sample dimensions and the factor used (P-9).

**Strongest reading.** A geometry factor was applied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II D
- **Would settle it:** Probe geometry, sample dimensions and factor for each film.
- **Summary:** Factors below 4.53 that depend on dimensions describe a finite-size four-probe correction, not the van der Pauw method as named.

### A-04: samples, deposition and measurement method

**Claim (verbatim).** "The width of the resistive transition δTc was used as a measure of film homogeneity" (Sec. II D)

**Internal evidence.** Sec. III C mentions "the transition width" when discussing two Tc values, but no number, definition or R(T) trace appears anywhere.

**Standard practice.** R(T) curves with the Tc criterion and widths (P-5).

**Strongest reading.** None beyond the statement of intent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II D; Table I
- **Would settle it:** R(T) curves and a table of transition widths.
- **Summary:** No transition width or R(T) curve is reported for any film.

### A-05: samples, deposition and measurement method

**Claim (verbatim).** "Samples with well-defined composition and thickness were included in the analysis" (Sec. II D)

**Internal evidence.** No criterion, count of excluded films or sample list is given. Testable form: state the rule, the number of films made and the number excluded.

**Standard practice.** Disclosed exclusion rule (P-4).

**Strongest reading.** Some selection was made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II D
- **Would settle it:** A sample table with every film, its d, x, substrate, R-square and whether it was used.
- **Summary:** The inclusion rule is not stated, so it cannot be tested.

### A-06: samples, deposition and measurement method

**Claim (verbatim).** "The film thicknesses in the primary thin-film series ranged from 2 to 50 nm." (Sec. II B)

**Internal evidence.** Sec. I and II B: 2-50 nm. Table II: 1.0-30 nm. Fig. 4: about 1.5 to 61 nm. Sec. IV: 21 films with d = 2-6.1 nm. No list shows which films are the 21.

**Standard practice.** One sample list used throughout (P-4).

**Strongest reading.** Films from about 1 to about 61 nm were measured; the composition of the primary set is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; Table II; Fig. 4; Sec. IV
- **Would settle it:** A sample table.
- **Summary:** Table II and Fig. 4 show films of 1.0-61 nm, and the summary gives 2-6.1 nm for 21 films.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
