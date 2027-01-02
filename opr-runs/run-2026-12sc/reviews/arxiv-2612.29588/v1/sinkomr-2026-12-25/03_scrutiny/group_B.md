# Phase 3: Group B

### B-01: insulating

**Check.** Stated without the method or a resistance bound; nothing contradicts it and nothing downstream depends on a precise value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine statement, not contradicted.

### B-02: range of n

**Claim (verbatim).** "All the films had relatively similar results for n(λ), varying between 1.99 to 2.02 at λ = 382 nm to between 1.90 and 1.95 at λ = 890 nm." (Sec. II)

**Internal evidence.** Evaluating Eq. 1 with Table I gives n(382 nm) = 1.995 to 2.038 and n(890 nm) = 1.906 to 1.950. The upper value at 382 nm belongs to the 4.0, 200 °C film (2.038), above the quoted 2.02. The curves of Fig. 3 reach only about 2.027, and the red curve ending at the 4.0, 200 °C symbol lies near 2.016 at 384 nm where Table I gives 2.036 (overlay: figures/fig3_table1_4N2Ar_200C.png, blue dots). The other rows checked follow their curves. The text also rounds the 2.027 of the 4.0 unheated film to 2.02.

**Literature.** None needed.

**Alternatives.** A transcription error in one coefficient of Table I, or a curve plotted from different coefficients; the paper gives no way to tell.

**Standard practice.** Tabulated fit values should reproduce the plotted curves (P-2, P-3).

**Strongest reading.** n lies near 1.99-2.04 at 382 nm and 1.90-1.95 at 890 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. 1, Fig. 3, Sec. II
- **Would settle it:** Recheck the 4.0, 200 °C coefficients against the fit.
- **Summary:** Table I gives 2.038 at 382 nm, above the stated range and off the plotted curve.

### B-03: SEM thickness

**Check.** Two samples were imaged but no SEM-measured values are given and only one image is shown; its drawn line carries 435 nm, the ellipsometry value in Table I, and there is no independent scale bar.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1, Table I, Sec. II
- **Would settle it:** Report both SEM thicknesses and add a scale bar.
- **Summary:** The SEM values needed for the comparison are not reported.

### B-04: texture can be switched

**Claim (verbatim).** "their dominant texture was changed between (100), (002), and (101) by varying the nitrogen-to-argon gas flow ratio and substrate temperature" (Abstract; Sec. II)

**Internal evidence.** Fig. 2 shows films with a dominant (100) (0.50, 200 °C), (002) (0.40, 200 °C; 4.0, unheated) and (101) (0.30, both) reflection, and Table II's rows each sum to 3.00 as they should. Peak-height ratios (101)/(002) estimated from Fig. 2 are a roughly constant multiple (about 1.3-1.7) of the tabulated coefficient ratios, as expected for one set of powder intensities.

**Literature.** The method follows [10] (metadata only) with powder intensities from [11]; neither was needed for the verdict.

**Alternatives.** Run-to-run variation could produce some of the changes; each condition was deposited once and the stage rotation was 5 or 10 rpm without saying which. That affects how reliably a recipe gives a texture, not that the three textures were obtained.

**Standard practice.** One deposition per condition; no replicate (P-14). Coefficients over three reflections only.

**Strongest reading.** Films with each of the three dominant textures were obtained within this parameter set.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table II
- **Summary:** XRD and texture coefficients show all three dominant textures.

### B-05: crystallite sizes

**Check.** Sizes of 23-46 nm come from one peak per film with the Scherrer relation. The instrumental width is not given, widths are subtracted in quadrature, and strain broadening is not separated, so the values are estimates rather than measured average sizes; [3] notes such other broadening sources [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Table II; C-003
- **Would settle it:** State the instrumental width and uncertainty and call them lower-bound estimates.
- **Summary:** They are Scherrer estimates with no uncertainty, assuming size broadening only.

### B-06: n against texture

**Check.** The single (100) film is lowest. Between (101) and (002) the groups overlap: the (101) 0.30, 200 °C curve lies above two of the three (002) curves at 890 nm. The means differ in the stated direction. [13] reports higher n with stronger c-axis orientation [C-009] (abstract).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-009
- **Would settle it:** Say it is an average tendency, with one (100) film.
- **Summary:** A tendency in the group means, not an ordering film by film.

### B-07: no trend with gas or temperature

**Check.** Table I and Fig. 3 show heated and unheated films, and all gas ratios, interleaved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No ordering with gas ratio or temperature is visible.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
