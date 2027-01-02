# Group D: regime and interpretation

### D-01: Fresnel limit above about 500 nm

**Claim (verbatim).** "For geometrical objects, this technique is in the Fresnel limit for the size larger than approximately 500 nm." (p6)

**Internal evidence.** The paper sets (m a)²/(λD) = 1 with m = 48: a = sqrt(1.94×10⁻⁹ × 0.34)/48 = 535 nm. The cone-beam Fresnel number is a²/(λ z_eff) with z_eff = D/M (C-001). The two coincide if m = sqrt(M), which is what the fringe data suggest (A-08): M = 1.1-2.0×10³ (A-06, A-08) gives a = 0.57-0.77 µm. With the stated M = 41, NF = 1 would need a = 4 µm. So the length is about right for a reason other than the one given. NF of order 1 is not a lower limit for the Fresnel description: the integral also holds at smaller NF, where it passes into the far field, and the paper applies it to 50-200 nm stripes.

**Literature.** C-001. [46] was not opened.

**Alternatives.** Not needed.

**Standard practice.** Define NF with z_eff and quote it per stripe (P-12).

**Strongest reading.** NF ≈ 1 near 0.6-0.8 µm, below which the pattern width is set by sqrt(λ z_eff) rather than by the stripe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p4-5; C-001
- **Would settle it:** calibrated z_eff and a statement of NF per stripe.
- **Summary:** The crossover length is plausible, but it is not a limit of the Fresnel description and its derivation uses a wrong magnification.

### D-02: why the line width saturates

**Check.** For a strip narrow against sqrt(λ z_eff), Eq. (1) gives fringe positions that hardly depend on the width; the calculated first maxima are at ±33 pixels for both 100 and 50 nm. The explanation is right in substance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-field width saturation for narrow strips is expected.

### D-03: the imaging principle is elucidated

**Claim (verbatim).** "we elucidate the imaging principle of this novel technique. We find that the observed images can be well explained by Fresnel diffraction integral." (abstract)

**Internal evidence.** Dark band, bright edge fringes and width saturation are what a near-field strip pattern gives. The quantitative account fails: magnification (A-06, A-08), the change of variables (C-03), the fit description (C-04), Table II against Fig. 2 (C-05), and widths 16-46% high. Cr stripes are amplitude objects, so the result says little on how phase-only antiphase walls form contrast, which the paper leaves open (p5).

**Literature.** [38] (C-003) had already attributed the contrast to interference with an analogy to propagation-based imaging, and left the fringe calculation undone.

**Alternatives.** For the stripes, no competing mechanism is needed; shadow plus diffraction is the ordinary one.

**Standard practice.** P-4, P-12.

**Strongest reading.** The images of wide opaque stripes are qualitatively near-field (Fresnel) diffraction patterns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p2, p4, Table II; C-001
- **Would settle it:** a quantitative forward model with calibrated geometry that returns the SEM widths.
- **Summary:** Qualitative Fresnel character is shown; a quantitative account of the imaging is not.

### D-04: the images contain phase information

**Claim (verbatim).** "This demonstrates that direct-CXI not only provides straightforward real-space imaging but also contains phase information through its Fresnel diffraction integral." (abstract)

**Internal evidence.** Fringes show coherent propagation. The model is an amplitude-only strip; no phase is retrieved, no phase object of known shift is imaged, and no test distinguishes amplitude from phase contrast.

**Literature.** Near-field intensity of coherently illuminated objects can encode phase (C-001 describes phase recovery in such a geometry), so the statement is plausible in principle.

**Alternatives.** The observed fringes need only an absorbing edge.

**Standard practice.** Retrieval on a known phase step, or a complex-transmission fit (P-15).

**Strongest reading.** The images are coherent diffraction patterns, which could carry phase information.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Figs. 2-4
- **Would settle it:** recovery of a known phase shift from direct-CXI data.
- **Summary:** Coherent fringes are shown; phase information is not demonstrated.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
