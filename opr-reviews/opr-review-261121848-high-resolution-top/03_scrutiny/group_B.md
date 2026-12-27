# Group B: Large-area ZEP patterning

Re-read before this group: Sec. II.A (ZEP paragraph), Sec. III.B, Fig. 1(c,d), Fig. 3 (viewed at 100 and 300 dpi).

### B-01: Millimetre-square 100-nm-pitch hole arrays with high pattern fidelity

**Claim (verbatim).** "alongside millimeter-square areas patterned with 100-nm-pitch hole arrays with high pattern fidelity." (Abstract; Sec. III.B)

**Internal evidence.** Fig. 3(a) is an optical micrograph of a 2 mm x 1 mm region (ZEP4) showing uniform colour across 8 write fields, which shows that the area was exposed and developed throughout. Fig. 3(b-d) and Fig. 1(c,d) are SEM images of selected small regions (fields of view of order 1-8 µm). Sec. III.B itself reports the main non-uniformity: holes near write-field boundaries "appear smaller", and 300-nm unpatterned stitching strips separate the fields. No hole-size distribution, missing- or merged-hole count, or sampling of positions across the millimetre area is given (P-31, P-8). The mask hole size is 47-52 nm in the field centres; after transfer the holes are about 30 nm (B-04). For a 2 mm x 2 mm area at 100 nm pitch there are 4 x 10^8 holes; a handful of SEM frames samples a very small fraction. "High pattern fidelity" is thus asserted from representative images, with the paper's own text describing a systematic edge non-uniformity.

**Literature.** No source is cited for this claim.

**Alternatives.** Not applicable: the question is how far the shown images represent the whole area.

**Standard practice.** A large-area fidelity claim is normally backed by SEM at several stated positions across the array (centre, edge, corners, field boundaries) with a hole-diameter histogram and defect count (P-31, P-43).

**Strongest reading.** 100-nm-pitch hole arrays were written and transferred over 2 mm x 1 mm (ZEP4) and 2 mm x 2 mm (ZEP6), and are regular in the regions imaged away from write-field boundaries, with smaller holes near the boundaries. Fidelity across the full area is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a-d), Sec. III.B
- **Would settle it:** SEM at a grid of stated positions over the patterned area, with hole-diameter statistics in field centres and near boundaries and a count of missing or merged holes.

### B-02: Non-uniformity at write-field boundaries

**Check.** Fig. 3(b) shows the field junction with an unpatterned cross and visibly lighter (smaller-hole) rows next to it. The observation is shown and the paper reports it against its own interest.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Mask hole diameter 47-52 nm

**Check.** Fig. 3(c) (100 nm scale bar) shows holes about half the pitch across, consistent with 47-52 nm at 100 nm pitch. No method or uncertainty is given for the measurement, which is acceptable for a mask dimension at this level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Hole diameter about 30 nm after transfer; about 40% smaller

**Claim (verbatim).** "The hole diameter in the NbN film is approximately 30 nm. This confirms that the positive-tone pattern was transferred into the NbN film. The hole diameter appears about 40% smaller after resist stripping than in the top-down SEM of the resist." (Sec. III.B)

**Internal evidence.** Transfer is visible in Fig. 1(d) and Fig. 3(d): a periodic hole pattern remains after stripping. The arithmetic holds: 1 - 30/49.5 = 0.39, about 40%. But the 30 nm value is taken from images whose caption says they show "substrate charging in the hole regions" (Fig. 3(d)), at an 800-nm scale bar, with no stated measurement method or uncertainty (P-32). A hole in the etched film that is smaller than the opening in the mask that defined it is unusual for an anisotropic etch through a 6-nm film and is not explained; the bright charging halo of the exposed sapphire could make the holes look smaller or larger. No AFM or TEM of a ZEP-process hole is shown.

**Literature.** Not applicable.

**Alternatives.** The apparent shrinkage could be an SEM contrast effect (charging, edge brightness at 1.5 kV), redeposition, or sloped etch sidewalls; nothing in the paper separates these.

**Standard practice.** Dimensions of features on an insulating substrate are normally checked by a second method (AFM, or SEM after a thin conductive coat) (P-11, P-32).

**Strongest reading.** The pattern was transferred into the NbN; the post-transfer hole diameter is uncertain, nominally ~30 nm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), Fig. 3(c,d), Sec. III.B
- **Would settle it:** AFM (or Au-coated SEM) of the etched ZEP6 holes, with a diameter distribution.

### B-05: ZEP gives larger areas at the cost of feature size and shape control

**Check.** Follows from the write parameters (20 nA single-spot exposure vs 1 nA vector writing; ZEP single dots vs HSQ grid) and from comparing Fig. 3 with Fig. 2. A comparative statement about the two processes as used here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (G-01), B-04 (F-06)
- Registry changes made in this phase: none
