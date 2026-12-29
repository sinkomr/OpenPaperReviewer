# Group C

### C-01: pressure removes microtrenching

**Check.** Fig. 3a shows corner trenches at 0.07 mbar and none at 0.3 mbar, one cross-section each. Lower ion directionality at higher pressure is the usual reading. Refs. 45 and 46 were not read in full.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two SEM sections show the difference.

### C-02: charging as the cause

**Claim (verbatim).** "Because SiNx is insulating, charge accumulation during plasma etching can deflect ions near patterned edges, producing microtrenching and an inverted U-shaped via bottom (Figure 3(a)) [45]." (Sec. II.C, p. 5)

**Internal evidence.** Fig. 3a shows the trenches but nothing that tests their cause.

**Literature.** Ref. 46 (C-009, abstract) attributes microtrenching in fluorocarbon etching of SiO2 to the fluorocarbon film being thinner at the trench edge, a different material and tool. Ref. 45 was read as abstract only.

**Alternatives.** Ion reflection from sloped sidewalls and polymer-film thickness variation also give corner trenches; neither is excluded.

**Standard practice.** A test would vary charging (bias pulsing, conducting layer) at fixed pressure (P-7).

**Strongest reading.** Trenches occur at low pressure; their mechanism is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-009
- **Would settle it:** Etch with charge neutralisation at 0.07 mbar.
- **Summary:** One mechanism is stated as cause without a test.

### C-03: roughness set by gas mix

**Check.** No image or number for a second gas composition is shown (P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3b
- **Would settle it:** RMS against CF4:CHF3:O2 ratio.
- **Summary:** No comparison of gas mixtures is given.

### C-04: 1.6 nm over 5 x 5 µm²

**Claim (verbatim).** "yielding an RMS roughness of ∼ 1.6 nm over a 5x5 µm2 area of the exposed Si surface (Figure 3(b))." (Sec. II.C, p. 5)

**Internal evidence.** Fig. 3b is labelled ~1.6 nm. Using the image scale bars at 800 dpi, the zoom field is ~5.0 µm wide, but the dashed box it is said to magnify is ~3.8 µm and the via itself ~3.9 µm (±0.2 µm). The stated vias are 2-4 µm wide. A 5 µm square of exposed Si cannot lie inside such a via (P-4).

**Literature.** No source needed.

**Alternatives.** The zoom may come from a wider opening elsewhere on the chip, or one scale bar may be wrong.

**Standard practice.** State the scan size, location and levelling; RMS depends on all three (P-11).

**Strongest reading.** An exposed Si surface has RMS roughness of about 1.6 nm; the field size and location as stated do not match the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 5-6
- **Would settle it:** The raw AFM file with scan size and position.
- **Summary:** The stated scan area does not fit the via shown.

### C-05: over-etching in KOH

**Claim (verbatim).** "Excessive exposure can compromise the Cr adhesion layer, leading to partial delamination of the Au and resulting in a non-uniform contact surface." (Sec. II.C, p. 5)

**Internal evidence.** Fig. 3c shows a raised patch at one edge and a shallow depression (profile ~23-41 nm over a ~5 nm background). The text says "holes"; no through-hole to the background level is visible on the profile line. No KOH times are given.

**Literature.** Not needed.

**Alternatives.** Redeposit, sputtering non-uniformity or lift-off residue could give the same features; no well-etched control of the same stack after KOH is shown.

**Standard practice.** A time series with a control would be expected (P-7).

**Strongest reading.** One contact etched for longer is non-uniform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Cross-section or EDS of the raised patch, and etch times.
- **Summary:** Non-uniformity is shown; delamination and Cr attack are inferred.

### C-06: selective Cr removal by Ar

**Claim (verbatim).** "The final Ar plasma treatment exposes the contacts by selectively removing the 1-nm-thick Cr layer at the bottom of the vias." (Sec. II.D, p. 5)

**Internal evidence.** Fig. 3d shows a surface after Ar etching. AFM does not identify whether 1 nm of Cr remains. No XPS, EDS or before/after data are shown; SI Fig. S4 concerns wet etching and was not supplied.

**Literature.** Not needed.

**Alternatives.** Residual Cr or CrOx could remain and still allow contact through a thin, patchy layer; a 1 nm film may also be discontinuous from the start.

**Standard practice.** Surface composition before and after, and contact resistance (P-12, P-15).

**Strongest reading.** Ar etching yields a contact that works in one device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3d
- **Would settle it:** XPS of the via bottom before and after Ar etching.
- **Summary:** Removal and selectivity are not measured.

### C-07: morphology preserved through processing

**Claim (verbatim).** "the optimized etching conditions preserve the morphology of the contact surface established after via opening." (Sec. II.D, p. 5; Fig. 3 caption)

**Internal evidence.** The comparison offered is 1.6 nm on the etched Si (Fig. 3b, ~5 µm field, before metal) against 1.2 nm on Au (Fig. 3d, ~1 µm field, after Ar). These differ in material, stage and scan size. No AFM of the same contact before Ar etching is shown (P-14).

**Literature.** Not needed.

**Alternatives.** A smaller field normally gives a smaller or equal RMS, so the lower value may reflect scan size alone.

**Standard practice.** Same contact, same field, before and after each step.

**Defence.** The final contact does measure about 1.2 nm (Fig. 3d), and the paper's suitability statement (Sec. III, p. 7) rests on the working device (Fig. 4b, C-08), not on this comparison. No headline claim depends on it.

**Strongest reading.** After Ar etching a contact has RMS of about 1.2 nm on a ~1 µm field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d, p. 5
- **Would settle it:** Equal-size AFM scans of one contact before and after Ar etching.
- **Summary:** The before and after values are not comparable.

### C-08: roughness does not block contact

**Check.** Fig. 4b shows a metallic R(T) reaching zero through the contacts. Only one device is shown, although the text says "devices".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The one reported device conducts.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
