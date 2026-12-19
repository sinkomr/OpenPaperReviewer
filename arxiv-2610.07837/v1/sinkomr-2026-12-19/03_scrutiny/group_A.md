# Group A: Samples, instruments and the XRT calibration basis

### A-01: Dislocation density of the ammonothermal wafer

**Check.** Ref. 20 (opened, C-001) counts 768 traces and gives ≈3 × 10⁴ cm⁻² for the same wafer, and its Table II assigns b to individual dislocations by XRT. Ref. 24 (C-002) puts the XRT resolution limit near 10⁴ cm⁻², so 3 × 10⁴ cm⁻² is workable for individual assignment in sparse areas.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The density and the individual-dislocation XRT analysis agree with the same-sample report in Ref. 20.

### A-02: XRT geometry

**Check.** Recomputed from a = 3.189 Å, c = 5.185 Å for g = 11̄24: d = 1.006 Å, Bragg angle 44.1°, angle between g and the c axis 39.1°, grazing incidence 5.0°. The text's 44° and 5° agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted incidence and Bragg angles reproduce from the lattice constants and wavelength.

### A-03: Honeycomb defects are bundles of threading edge dislocations

**Check.** The abstract of Ref. 31 (C-008, opened) says the hexagonal honeycomb defect "is composed of bundles of parallel threading edge dislocations"; Ref. 20 (C-001) repeats it for this wafer. Full text of Ref. 31 was not reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstract of Ref. 31 and Ref. 20 state that the honeycomb corners are TED bundles; full text of Ref. 31 not read.

### A-04: XRT fixes the Burgers-vector direction uniquely

**Claim (verbatim).** "the Burgers-vector direction can be uniquely determined from the bright/dark contrast in XRT images acquired using six g vectors equivalent to" 112̄4 (p. 5)

**Internal evidence.** No XRT image is shown here; the paper points to Table I of Ref. 20 and to Supp. Fig. 1, a two-dimensional schematic of a right-handed Burgers circuit. The b1–b6 arrows in Fig. 1 agree with the D1–D6 directions of Table I of Ref. 20 (recomputed, up-left to up-right).

**Literature.** Ref. 20 (full text, C-001) states the contrast rule comes from earlier ray-tracing simulations and that "Since dark contrasts appear for g5 and g6, the Burgers vector direction can be uniquely identified." The text read gives no line sense ξ. Because the strain field fixes only the pair (b, ξ) up to a joint sign change, the sign of b depends on a stated ξ. Supp. Fig. 1 shows the circuit convention only.

**Alternatives.** A wrong sign convention would reverse every b, which would reverse the "counterclockwise" rule without affecting the dipole-axis (undirected) result.

**Standard practice.** P-25: images and ξ should be given (P-5). The images are in Ref. 20.

**Strongest reading.** The undirected b axis of each bundle is fixed by XRT in Ref. 20; its sign relies on a convention not stated for the GaN geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Supp. Fig. 1; C-001
- **Would settle it:** state ξ and the viewed face for XRT, LACBED and PCM, with an XRT image.
- **Summary:** The b axis is fixed by XRT in Ref. 20; the sign convention for the GaN geometry is not stated.

### A-05: Isolated dislocations take the bundle's Burgers vector

**Claim (verbatim).** "isolated dislocations whose XRT bright/dark contrast and trace directions matched those of one of b1–b6 were assigned the same in-plane Burgers vector as the corresponding dislocation bundle" (p. 5)

**Internal evidence.** Asserted; the number of isolated dislocations used is not given.

**Literature.** Ref. 20 (C-001, read again in Phase 7) assigns b to isolated dislocations "Assuming that the isolated dislocations were edge dislocations" and argues that c+a character is "less probable" for those whose trace geometry matches a bundle; it says only that "The remaining isolated dislocations could not be classified as edge dislocations ... and may include c+a dislocations".

**Alternatives.** An isolated dislocation with the same a-component but a c component (c+a type) has the same in-plane b and a tilted line; its contrast could differ.

**Standard practice.** P-28 asks for the dislocation type to be confirmed (TEM) for the dislocations that set the rule. The bundles (A-03) are TEDs, so the rule in Fig. 1(b) does not depend on isolated dislocations.

**Strongest reading.** The isolated dislocations in Fig. 1(b) share the in-plane b of their bundle; their edge type is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** TEM g·b of one isolated dislocation per b type.
- **Summary:** The in-plane b is matched to the bundle by XRT contrast; the edge type of isolated dislocations is an assumption in Ref. 20.

### A-06: Contrast arrangement unchanged with focal position (ammonothermal)

**Claim (verbatim).** "The arrangement of bright and dark dislocation contrast did not change as the focal position varied from the front surface to the back surface." (p. 4)

**Internal evidence.** Only the 48 µm focus image is shown. No other focal image or profile is shown.

**Literature.** Ref. 24 (C-002) shows PCM as a 43 µm projection; this makes a stable dipole plausible, and shows that inclined dislocations shift with focus.

**Alternatives.** Inclined dislocations shift with depth, so "unchanged" is plausible for the dipole polarity, not for position.

**Standard practice.** P-10, P-24: a stack or two more depths should be shown.

**Strongest reading.** The authors report that the arrangement was stable; the evidence is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 1
- **Would settle it:** the same defect at three depths (surface, middle, back).
- **Summary:** Stated as observed; no image at another focal position is shown.

### A-07: Only brightness and contrast were adjusted

**Check.** Asserted. The enlarged panels in Fig. 1(b) show visible speckle, which fits an absence of denoising. The adjustment limits and the raw contrast are not given (P-9, P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the noisy panels; the adjustment limits are not given.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
