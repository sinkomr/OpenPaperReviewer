# Group A: Samples and technique

### A-01: single-phase crystals

**Check.** Fig. 1 shows a powder pattern of a crushed crystal with all visible reflections indexed to P63/mmc. Standard characterization (P-1); no composition measurement beyond diffraction is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Powder pattern indexes to the stated space group.

### A-02: junction resistance and stability

**Claim (verbatim).** "This procedure provides Andreev In-CrSb junctions (about 1 Ohm normal resistance), stable in subsequent cooling cycles" (Sec. II)

**Internal evidence.** The single In-CrSb junction of Figs. 5 and 6 has dV/dI of 4.4–4.9 Ω, including bias well outside the gap (≈4.6 Ω). The double device of Figs. 2–4 reads ≈1 Ω at high bias, and 4.5 Ω at ±29 mT in Fig. 3a. No cooling-cycle comparison is shown.

**Literature.** The procedure is cited to the authors' earlier work (Refs. 25, 29, 75, 76); no data on stability with CrSb are shown.

**Alternatives.** Different junctions may simply differ; the paper later says transparency "varies from junction to junction".

**Standard practice.** List devices and their resistances (P-14).

**Strongest reading.** Pressing gives ohm-scale, Andreev-active contacts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, Fig. 6, Fig. 3a
- **Would settle it:** A table of all junctions with normal resistance before and after a thermal cycle.
- **Summary:** Ohm-scale contacts yes; one shown junction is 4.6 ohm and stability is not shown.

### A-03: probe independence

**Claim (verbatim).** "We have verified that for a fixed grounded In contact, the obtained dV/dI(V) curves are independent of the mutual positions of current/voltage probes" (Sec. III.B)

**Internal evidence.** Asserted; no curves for two probe arrangements are shown.

**Literature.** None cited.

**Alternatives.** A bulk CrSb or neighbouring-junction contribution would show as probe dependence.

**Standard practice.** Overlaying two configurations is the usual demonstration.

**Strongest reading.** The authors report having made the check.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, no data shown
- **Would settle it:** dV/dI(V) for the same grounded contact with two probe arrangements.
- **Summary:** The check is stated but not shown.

### A-04: indium lead critical current

**Claim (verbatim).** "The current range is much below the critical current of the indium leads, which we can estimate for our leads’ dimensions as about 30 mA" (Sec. III.A)

**Internal evidence.** With the paper's own numbers: 5 µm × 100 nm = 5×10^-4 cm × 1×10^-5 cm = 5×10^-9 cm²; times 3×10^6 A/cm² = 1.5×10^-2 A = 15 mA, half the quoted value. The currents used (≤1 mA) are still far below it.

**Literature.** Ref. 79 is cited for the current density; only its abstract was read, which gives no number [C-015].

**Alternatives.** A different lead cross-section would explain 30 mA, but none is stated.

**Standard practice.** Recomputation (P-11).

**Strongest reading.** The device currents are at least an order of magnitude below the lead critical current.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II (lead dimensions), Sec. III.A (current density)
- **Would settle it:** A corrected estimate or the dimensions that give 30 mA.
- **Summary:** The stated dimensions and current density give 15 mA, not 30 mA.

### A-05: fields are below the indium critical field; no frozen flux

**Claim (verbatim).** "the values are well below the indium critical field (110 mT for the 100 nm thick films80, which we confirm for our indium leads). Also, there is no noticeable frozen flux for this field range for our solenoid." (Sec. III.A)

**Internal evidence.** Neither the 110 mT confirmation nor a flux test is shown. Sweeps in Fig. 3a start at ±100 mT in a field normal to the film. At ±29 mT dV/dI has already risen to ≈4.5 Ω and Fig. 6a shows the single junction's features closing near 19–20 mT, so superconductivity at the contacts is strongly affected far below 100 mT. A statement about the solenoid's remanence says nothing about flux trapped in the In leads or their surroundings on the way down from high field.

**Literature.** The abstract of Ref. 80 [C-013] reports thickness-dependent critical fields; the full text was not reached, so the 110 mT value and its field orientation are unchecked. A trapped vortex near a planar junction shifts and distorts its Ic(B) pattern [C-009].

**Alternatives.** Flux trapped in the leads after the ±100 mT excursion, with a sign set by the sweep direction, is the ordinary source of sweep-direction hysteresis. Nothing shown excludes it.

**Standard practice.** Sweeps with different turning fields, zero-field cooling between them, or a control junction on a non-magnetic normal metal (P-3, P-4, P-16). The claim needs one of these.

**Strongest reading.** The applied fields are below the quoted film critical field, if that value applies to this orientation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Figs. 3a, 6a; C-009
- **Would settle it:** Repeating Fig. 3a with turning fields of a few tens of mT and ±100 mT, and on an In junction with a non-magnetic normal metal.
- **Summary:** Flux trapped in the leads is not excluded by a statement about the solenoid.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
