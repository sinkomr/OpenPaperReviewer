# Group A: Optical design and imaging

### A-01: 34% resolution improvement

**Claim (verbatim).** "(1) 34% improvement in imaging resolution through aberration correction" (Abstract; Sec. 3; Sec. 2.1, Eqs. 1-8)

**Internal evidence.** The figure reproduces arithmetically: 0.61×546 nm/0.28 = 1190 nm; /(0.28×1.519) = 783 nm; (1190−783)/1190 = 34.2%. It equals 1 − 1/n for any NA and wavelength, so it restates the assumption NA_eff = n·NA. No resolution measurement is shown. The diffraction formula assumes an aberration-free system, so the number says nothing about aberration correction. In Fig. 1a the curved face points to the sample, not the flat face, so the assumed factor does not follow (A-04).

**Literature.** A hemispherical solid immersion lens gives the factor n when it is in contact with the sample, with light focused at the sphere centre [C-001]; Mansfield and Kino built a solid immersion microscope and resolved 100 nm lines and spaces with it [C-002].

**Alternatives.** The apparent enlargement in Fig. 1b can come from ordinary magnification by a lens held above the sample, which changes with stamp height and does not by itself guarantee resolved detail. Nothing in the paper separates the two.

**Standard practice.** A resolution target or edge-response measurement with and without the lens at a stated stamp height (P-14). None is shown.

**Strongest reading.** A lens of index 1.519 placed as a true solid immersion lens would have a calculated 34% smaller diffraction limit; the paper does not show this for its stamp.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 3-8; paper: Fig. 1a; C-001
- **Would settle it:** Measured line-pair or edge-response resolution with and without the lens-stamp at contact and at the alignment height.
- **Summary:** Calculated from an assumption that does not fit the geometry; no resolution was measured.

### A-02: Trade-off resolved

**Claim (verbatim).** "resolving the fundamental trade-off between transfer precision and optical resolution" (Abstract; Sec. 1; Sec. 3)

**Internal evidence.** Needs both a measured resolution gain and a measured precision gain over a dome stamp. Neither is shown: resolution is calculated (A-01) and no dome or lens-free stamp is compared on either axis.

**Literature.** Lens-shaped PDMS stamps for pinpoint pick-up [C-008] and the lensing action of PDMS domes during alignment [C-009] were reported earlier. Whether the trade-off is fundamental is not established by any cited work.

**Alternatives.** Selectivity can come from the small contact area of a curved stamp alone, which needs no glass lens.

**Standard practice.** Side-by-side comparison with a PDMS dome stamp without the lens (P-6).

**Strongest reading.** A glass half-ball can serve as the core of a curved PDMS stamp through which flakes can be seen and transferred.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; paper: Fig. 1a; C-008
- **Would settle it:** Resolution and placement-error measurements for the lens stamp and for a plain PDMS dome on the same setup.
- **Summary:** No comparison measures either resolution or precision against a dome stamp.

### A-03: Magnification by n

**Claim (verbatim).** "increased optical magnification by a factor of ∼ 1.52 (refractive index (n) of N-BK7 lens[18, 15]) for precise flake identification and positioning" (Sec. 2, p. 2; Fig. 1b caption)

**Internal evidence.** Fig. 1b shows enlargement through the lens but states no measured factor. Scaled by its own bar, the vertical electrode line is about 25-28 µm wide without the lens and 34-40 µm with it (reviewer reading), so the two bars are not consistent at the 20-50% level. Paraxially, for an object in air at height s under a sphere of radius R = 1.5 mm, m = 1/(1 − (n−1)s/R): m = 1.00 at s = 0, 1.26 at 0.6 mm, 1.52 only at s = R/n = 0.99 mm, 2.1 at 1.5 mm (reviewer derivation).

**Alternatives.** Field distortion of the lens or a camera zoom change would also change apparent size.

**Standard practice.** Magnification measured against a calibrated target as a function of stamp height (P-13).

**Strongest reading.** The lens enlarges the image by a height-dependent factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 1b
- **Would settle it:** Magnification versus stamp height on a stage micrometer.
- **Summary:** The factor n is assumed; it depends on stamp height and the Fig. 1b scale bars disagree.

### A-04: NA_eff = n·NA for this geometry

**Claim (verbatim).** "The effective NA of the system scales linearly with the n of the hemispherical lens [21, 17]" (Sec. 2.1, Eq. 3)

**Internal evidence.** Fig. 1a and Sec. 4 put the flat face on the glass slide and the curved face, under PDMS, toward the flakes. With the sample touching the curved side, light leaves through a plane face, which conserves n·sinθ, and no NA is gained. Using the m of A-03 and the Lagrange invariant, NA_eff ≈ m·NA = 0.28 at contact, rising with height and equal to 0.425 only near s ≈ 0.99 mm (paraxial, aberrations ignored). A PDMS layer (n = 1.43) of 0.1-1 mm changes m at contact by less than 5%.

**Literature.** The factor n belongs to a hemispherical SIL in contact with the sample [C-001]. The 1990 abstract replaces the immersion liquid with a solid lens [C-002]; the 1993 abstract puts a glass element between objective and disc and reports up to 1.5 times better resolution, without describing the geometry [C-003].

**Alternatives.** At a particular stand-off the paraxial gain coincides with n; the paper gives no stand-off.

**Standard practice.** Derivation or ray trace for the actual geometry, at stated heights (P-15).

**Strongest reading.** The formula holds for a flat-face-down SIL in contact, which is not the arrangement shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Sec. 4.1; C-001
- **Would settle it:** A ray trace of the drawn stack at contact and at alignment height, confirmed by a resolution target.
- **Summary:** The cited SIL factor does not apply with the curved face toward the sample.

### A-05: Effective 76× with long working distance

**Claim (verbatim).** "By using a solid immersion lens (SIL) with a 50× objective, which has a much longer working distance of 13 mm [19], we can effectively increase the magnification to ∼ 76×." (Sec. 2, p. 2)

**Internal evidence.** 50×1.519 = 76. It inherits A-03. The argument against a 100× objective compares a 6 mm working distance with a 4 mm holder, which by itself does not show a clash. The images reported were taken with a 10× objective (Fig. 1).

**Literature.** [19] could not be opened (host blocked).

**Strongest reading.** A lens can raise magnification with a given objective at suitable height.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; paper: Fig. 1a
- **Would settle it:** A measured image with the 50× objective through the stamp.
- **Summary:** No 50× result is shown and the factor is height dependent.

### A-06: Ray tracing shows better collection

**Claim (verbatim).** "Our simulations reveal significantly improved light collection efficiency at the detector when incorporating the hemispherical lens in the optical path" (Sec. 2.1; Fig. 2a,b)

**Internal evidence.** The two drawings show somewhat more rays reaching the detector with the lens, for a source standing off the curved face. No program, dimensions, ray counts or efficiency value are given.

**Strongest reading.** In the drawn two-dimensional case a converging element collects more rays.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Collection efficiency computed with stated geometry at the working heights.
- **Summary:** Qualitative drawing at one unstated geometry; no efficiency figure.

### A-07: Aberration reduction

**Claim (verbatim).** "(1) a significant enhancement of image quality through aberration reduction" (Sec. 2, p. 2)

**Internal evidence.** No aberration is quantified. The lens image in Fig. 1b is sharp only near the centre, with blur and colour fringing outward. Near the centre the electrode edges look somewhat narrower in object units with the lens (about 7-12 µm against 13-17 µm, 10-90%, reviewer reading), but both are many times the calculated 0.8-1.2 µm limits and set by the figure's sampling and blur, so enlargement alone would give this and the figure cannot test aberration.

**Alternatives.** The visual impression of improvement can be enlargement alone.

**Standard practice.** Point-spread, distortion or chromatic measurements across the field (P-14).

**Strongest reading.** Features remain visible, enlarged, near the centre of the lens.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; paper: Sec. 2.1
- **Would settle it:** Target imaging across the field with and without the lens.
- **Summary:** No aberration measurement; the figure cannot separate sharper imaging from enlargement.

### A-08: N-BK7 best balance

**Claim (verbatim).** "we selected the N-BK7 lens as our optimal solution, as it offers the best balance between imaging resolution and minimal chromatic aberration" (Sec. 2.1, Table 1)

**Internal evidence.** Table 1's resolutions reproduce (672, 814, 830 nm to within 1 nm). The dispersion column is labelled nm^-1 but values of 43-68 are impossible in that unit; Fig. 2c gives about (1.522−1.514)/170 nm ≈ 5×10^-5 nm^-1 for N-BK7, so the unit is 10^-6 nm^-1. 'Best balance' has no stated criterion: fused silica has lower dispersion and sapphire higher n.

**Strongest reading.** N-BK7 is a reasonable intermediate choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 2c
- **Would settle it:** A stated figure of merit and corrected units.
- **Summary:** Reasonable choice, but no criterion is given and the dispersion units are wrong.

### A-09: Domes degrade resolution

**Claim (verbatim).** "While PDMS dome techniques enhance precision, they introduce chromatic aberrations that degrade optical resolution" (Sec. 1)

**Internal evidence.** No reference or measurement is given. Table 1 lists PDMS dome dispersion about 20% above N-BK7, which does not show a visible loss, and the lens stamp itself carries a PDMS layer.

**Literature.** An earlier dome-stamp paper notes that the dome acts as a lens and shifts focus [C-009], not that it limits resolution chromatically.

**Strongest reading.** A PDMS dome is somewhat more dispersive than N-BK7.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; paper: Table 1
- **Would settle it:** Imaging through a dome and through the lens stamp on one target.
- **Summary:** Asserted without measurement or citation.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
