# Phase 3: Group A, Calculations of ordered and disordered structures

### A-01: Calculated ordered ground state

**Claim (verbatim).** "For the ordered Y-type structure, density-functional-theory calculations predict a ferrimagnetic spin-gapless-semiconducting state with a total magnetic moment of 1.99 µB /f.u." (Abstract)

**Internal evidence.** Table II gives Ni 0.59, Mn 2.95, Cr -1.50, Al -0.06 µB, which sum to 1.98 (1.99 within rounding), and Type-I lies lowest. Fig. 1 shows a spin-down gap of about 0.3 eV at Γ and spin-up bands touching E_F at Γ and X. The spin-up DOS in Fig. 3b dips to a small non-zero value at E_F.

**Literature.** Nepal et al. [C-002] find the same compound 'nearly SGS' with a 2.00 µB moment. Ghellab et al. [C-003] report a half-metal with 1 µB (abstract only). The abstract of Ref. [40] also reports calculations (HSE06) suggesting half-metallic behaviour [C-005].

**Alternatives.** Functional and code dependence; the paper does not test it.

**Standard practice.** P-6: a single functional. Optional.

**Strongest reading.** The calculation in the paper gives a nearly spin-gapless ferrimagnet.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Table II and Fig. 1 show a near-gapless ferrimagnet; some cited calculations report a half-metal instead.

### A-02: Calculated ordering temperature

**Claim (verbatim).** "a mean-field ordering temperature of approximately 1300 K" (Abstract)

**Internal evidence.** Only the number is given (p. 3); Fig. 16a plots the couplings, on a distance axis that appears wrong (A-07). The claim is worded as a mean-field result.

**Literature.** No source opened tests this value. Mean-field estimates are generally high relative to experiment (recollection, not checked).

**Alternatives.** Method choice (mean field against Monte Carlo) changes the number.

**Standard practice.** Optional: Monte Carlo T_C.

**Strongest reading.** A mean-field estimate near 1300 K was obtained.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** A mean-field value as labelled; not checkable beyond the statement and plotted couplings.

### A-03: Comparison with Co-based Heuslers

**Claim (verbatim).** "∼1300 K, exceeding even all the reported Co-based Heusler alloys" (Sec. III A, p. 3)

**Internal evidence.** The number is calculated, in mean field, for a perfectly ordered lattice; the benchmark values are measured.

**Literature.** Co2FeSi is reported at (1100 ± 20) K [C-006].

**Alternatives.** The excess over 1100 K may be within the error of the mean-field method.

**Standard practice.** P-9: no uncertainty on the calculated T_C.

**Strongest reading.** The calculated estimate exceeds measured Co-based values; the material itself is not shown to.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A, p. 3
- **Would settle it:** The same method applied to Co2FeSi, or a Monte Carlo T_C for both.
- **Summary:** Compares a mean-field calculation of an ideal lattice with measured Curie temperatures.

### A-04: XA disorder keeps the gapless state

**Claim (verbatim).** "the XA-type disorder does not destroy the SGS character, as the minority-spin DOS at EF remains vanishingly small" (Sec. III C, p. 5)

**Internal evidence.** The same paragraph gives 0.65 states/eV f.u. for the XA minority channel at E_F. In Fig. 3c the minority DOS at E_F is about 0.7, against about 0.1 or less in the ordered case (Fig. 3b), and comparable to the XA majority channel.

**Literature.** None needed.

**Alternatives.** The XA minority DOS does reach a deep minimum about 0.2 eV below E_F (Fig. 3c), so a gap-like dip survives, but not at E_F. 'Small' relative to the other disorder types (1.2-1.9) is not 'vanishingly small'.

**Standard practice.** P-4.

**Strongest reading.** XA keeps a dip in the minority DOS near E_F, not a vanishing DOS.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C, p. 5
- **Would settle it:** The minority DOS at E_F for Y in the same units, and a band-structure (Bloch spectral function) plot for XA.
- **Summary:** The paper's own XA minority DOS at E_F is 0.65 states/eV f.u., far above the ordered case.

### A-05: Moments under swap disorder

**Check.** Values agree with Fig. 3a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, p. 5
- **Summary:** Values agree with Fig. 3a.

### A-06: Disordered ordering temperature

**Claim (verbatim).** "the disorder-driven suppression should reduce the transition temperature to 500-600 K for the B2 or L21 phases" (Sec. III D 1, p. 5)

**Internal evidence.** No T_C for any disordered configuration is tabulated or plotted; the sentence says 'should'.

**Literature.** None.

**Alternatives.** Could be an unshown calculation.

**Standard practice.** P-7.

**Strongest reading.** A reduction is expected; the 500-600 K range is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III D 1, p. 5
- **Would settle it:** A table of mean-field T_C for each disordered configuration.
- **Summary:** No calculation, figure or table gives this range.

### A-07: Ordered-phase exchange couplings

**Claim (verbatim).** "the intra-atomic interactions, such as Cr-Cr and Mn-Mn, are weak and exhibit a long-range oscillatory behaviour, owing to the large interatomic spacing" (Sec. III I, p. 15)

**Internal evidence.** In Fig. 16a the nearest Cr-Mn point sits near 1.25 Å and the first Mn-Mn point near 2 Å. With a = 5.79 Å the nearest distance is a√3/4 = 2.51 Å and the shortest like-atom distance in the ordered structure is a/√2 = 4.09 Å. Panel (b) starts at 2.5 Å. The first Mn-Mn value (about +3 meV) is small against Cr-Mn (-38 meV).

**Literature.** None.

**Alternatives.** A different axis unit for panel (a), not stated.

**Standard practice.** P-4.

**Strongest reading.** The like-atom couplings are weak; the plotted distances of panel (a) are wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III I, p. 15
- **Would settle it:** Fig. 16a replotted with distances in Å.
- **Summary:** Couplings are small, but Fig. 16a plots them at about half the geometric distances.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
