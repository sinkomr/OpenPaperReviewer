# Scrutiny, group A: Architecture and fabrication

### A-01: Asymmetric indium architecture

**Check.** Sec. II and App. A give both flows; the post-junction step on the qubit chip is a 2 µm ma-N 1420 mask and ≈200 nm In. The abstract states the same architecture.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fabrication flows are described step by step.

### A-02: Spacer height

**Check.** A routine thickness value. The number of measured spacers and the meaning of ± are not given (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine profilometry value; number of points not given.

### A-03: Pads degrade under junction processing

**Claim (verbatim).** "Significant deterioration of the indium pads is observed when they undergo the complete process associated with junction fabrication, notably during the lift-off." (App. A)

**Internal evidence.** Stated as an observation; no image, resistance or yield figure is given.

**Literature.** No citation.

**Alternatives.** Damage could come from any one of several solvent or bake steps.

**Standard practice.** A micrograph of pads after the junction flow would show it.

**Strongest reading.** The authors report having chosen junctions-first after seeing degradation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A, no image or data
- **Would settle it:** SEM images of pads before and after the junction lift-off.
- **Summary:** No image or measurement of the degraded pads is shown.

### A-04: In-plane alignment unaffected

**Claim (verbatim).** "Within an estimated measurement accuracy of approximately 1 µm, no measurable degradation of the in-plane displacement or relative in-plane rotational alignment is observed." (App. A)

**Internal evidence.** The method is named; no offsets, rotations or number of assemblies are given.

**Alternatives.** Manual tweezer rotation could shift chips; only data would show the size.

**Standard practice.** A table of x, y and rotation offsets before and after (P-7).

**Strongest reading.** The authors report seeing no change above about 1 µm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A, no data
- **Would settle it:** Offsets before and after the extra compressions for each assembly.
- **Summary:** The measurement is described but no result values or sample count are shown.

### A-05: Conventional processes

**Check.** Norris 2024 [C-002] deposits about 10 µm of indium on both chips and discusses spacers. "Conventional" is a background generalisation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** A common process; the opened source uses indium on both chips.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
