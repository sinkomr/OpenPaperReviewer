# Scrutiny: group C

### C-01: Bilayer enhances the SERS signal at 1 µM

**Claim (verbatim).** "the Raman signal of porous silver films can be significantly enhanced by integrating a thin dielectric layer and a metallic backreflector underneath the porous metal film." (Abstract)

**Internal evidence.** Fig. 3: all four analyte-laser combinations show both cavities far above p-Ag (R6G p-Ag traces are even magnified 5x or 20x). Ratios digitized from the peaks run from about 5 to about 47.

**Literature.** Consistent with known interference-enhanced SERS.

**Alternatives.** Different analyte loading on the two substrate types, spot-to-spot variation, or focus could contribute; the top film is made the same way on both, and the margins are large.

**Standard practice.** No replicate substrates or spot statistics are given (P-9); enhancement is relative and the peak used is not named (P-11) [C-004].

**Strongest reading.** At 1 µM, under the stated acquisition, the cavity substrates give several-fold to tens-fold more signal than p-Ag.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Margins are large in all four combinations, though unreplicated.

### C-02: Band of enhanced sensitivity set by spacer thickness

**Claim (verbatim).** "the spectral band of enhanced sensitivity can be tuned by the thickness of the dielectric layer within the visible spectral range." (Abstract)

**Internal evidence.** The reflectance minimum moves (A-03). In SERS, the matched cavity leads in all four panels of Fig. 3, but by 1.2-1.5x at 514 nm (EF 30 vs 20; 11 vs 9) and 1.7-3x at 633 nm (25 vs 15; 42 vs 14). One spectrum per condition, no uncertainty. The simulation (Fig. 1f) gives Cavity 2 less integrated field than Cavity 1 at 633 nm, opposite to experiment at the pump wavelength.

**Authors' reply considered.** The matched cavity leads in all four analyte-laser panels, a consistent pattern. It supports the narrower statement below; with one spectrum per condition it does not separate thickness from substrate-to-substrate differences for the 1.2-1.7x margins.

**Literature.** Cavity tuning of SERS substrates is established; no source was opened that fixes the expected margin here.

**Alternatives.** Spot-to-spot variation: Fig. S3 shows several-fold scatter at low dose. A reconciliation the paper does not make: Stokes-shifted light (about 679-704 nm for 633 nm pumping) falls near Cavity 2's simulated peak at 680 nm, so a pump-times-emission product could favour Cavity 2.

**Standard practice.** Replicates with scatter, and more than two thicknesses, would show a tunable band (P-9).

**Strongest reading.** The reflectance resonance is tunable, and for two thicknesses the SERS ordering swaps between the two laser lines, clearly at 633 nm and marginally at 514 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1f, 3
- **Would settle it:** Peak areas from many spots on several substrates for at least three thicknesses at both lines.
- **Summary:** SERS tuning rests on two thicknesses, single spectra and margins as small as 1.2x.

### C-03: Strongest conditions for each analyte

**Check.** Fig. 3: the tallest R6G spectrum is Cavity 1 at 514 nm; the tallest p-ATP spectrum is Cavity 2 at 633 nm (laser power and integration as captioned, which differ between lines).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible directly in Fig. 3.

### C-04: Printed enhancement factors (panels a, c, d)

**Claim (verbatim).** "EF=20 ... EF=30 (R6G, 514 nm); EF=9 ... EF=11 (p-ATP, 514 nm); EF=42 ... EF=14 (p-ATP, 633 nm)" (Fig. 3a,c,d labels)

**Internal evidence.** Digitized peak-height ratios (±20 %): R6G 514 nm, Cavity 1 11-29 by peak (30 printed), Cavity 2 6-15 (20 printed); p-ATP 514 nm, 11-16 and 8-11 (11, 9); p-ATP 633 nm, 5-11 and 13-37 (14, 42). The strongest peaks come near the printed values for most entries, but no peak or peak set is named.

**Literature.** Bell et al. describe a relative EF against a reference sample [C-004]; this is what EF=ICavity/Ip-Ag is.

**Alternatives.** Printed values may use peak areas or one chosen peak, which would explain part of the gap.

**Standard practice.** Name the peak, state area or height and the scatter (P-11).

**Strongest reading.** Cavities exceed p-Ag by factors of order 10, up to a few tens, depending on peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Table of peak areas per peak with the ratio used.
- **Summary:** Values are of the right order but depend on an unnamed peak; R6G Cavity 2 reads nearer 15 than 20.

### C-05: Printed enhancement factors, R6G at 633 nm

**Claim (verbatim).** "EF=25 ... EF=15 (R6G, 633 nm)" (Fig. 3b labels)

**Internal evidence.** Fig. 3b labels the p-Ag trace '20x'. Dividing by 20, the plotted peaks (re-read at 1200 dpi) give Cavity 1 / p-Ag about 18-39 (15 printed) and Cavity 2 / p-Ag about 38-73 (25 printed), typically about twice the printed values. The p-Ag peaks are only a few image pixels high, so single peaks carry at least ±30 % error. A 10x multiplier would roughly bring them into agreement.

**Literature.** Not a literature question.

**Alternatives.** A mislabelled multiplier, or EFs taken from differently processed data.

**Standard practice.** Plotted data and quoted ratios should agree (P-8).

**Strongest reading.** The cavities are far above p-Ag at 633 nm and Cavity 2 above Cavity 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** The underlying spectra, or a corrected multiplier.
- **Summary:** The plotted traces with their 20x label give typically about twice the printed EFs.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
