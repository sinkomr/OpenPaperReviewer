# Scrutiny, group A: Instrument and cells

### A-01: Set-up analyses out-of-plane scattering

**Claim (verbatim).** "we have developed an experimental setup combining a 3He neutron spin filter (3He-NSF) and a two-dimensional (2D) detector, which enables us to analyze the polarization of neutrons scattered away from the horizontal plane" (Abstract)

**Internal evidence.** Figs. 7(c), (f), (g) show spin-state contrast at two reflections off the (H0L) plane.

**Literature.** Related 3He-analyser instruments exist, e.g. POLI [C-002]; the paper does not claim priority.

**Alternatives.** Contrast could come from in-plane intensity leaking through the integration; the q1 and q3 cuts have opposite sign, which a common leak would not give.

**Standard practice.** Demonstrated vertical offsets are small: from the quoted positions, q3 is 0.055 A^-1 out of plane (about 1.2 deg at k = 2.66 A^-1) and q1 about 0.3 deg. The text says 'slightly shifted' (Sec. 1). The full cell acceptance was not exercised vertically (P-8).

**Strongest reading.** The set-up analyses reflections slightly out of plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(c),(f),(g)
- **Summary:** Polarization contrast is seen at reflections offset from the horizontal plane, by a small angle.

### A-02: Acceptance and analysing radius

**Claim (verbatim).** "The cylindrical 3He cell provided an angular acceptance of ±4.0◦, which corresponded to a circular region with a radius of 76 mm (approximately 19 channels) centered on the detector." (Sec. 2.1, p. 6)

**Internal evidence.** atan(76 mm / 915 mm) = 4.75 deg, not 4.0 deg; 4.0 deg gives 64 mm. The analysing disc in Fig. 4(a) spans about 41 channels of 4 mm (radius about 83 mm, 5.2 deg), read ±1 channel. Using a = 8.8905 A, c = 10.4734 A and k = 2.664 A^-1, the reflections at (-1,0,2)-q1 and -q3 have 2theta = 27.2 and 26.2 deg, 4.8 and 5.8 deg from the stated 32 deg detector angle (102: 31.6 deg).

**Literature.** No outside source needed.

**Alternatives.** The disc centre may not be at exactly 32 deg (the 102 spot sits about 4.5 channels, 1.1 deg, from the disc centre), which could bring the reflections inside about 5 deg.

**Standard practice.** A geometry statement should be self-consistent (P-10).

**Strongest reading.** The analysed region is roughly 4-5 deg in half-angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Fig. 4(a)
- **Would settle it:** A statement of the detector-centre angle, the true analysing half-angle and the pixel positions of q1-q3.
- **Summary:** The stated angle, radius and distance do not agree, and the magnetic reflections fall outside 4 deg of the nominal detector angle.

### A-03: Adiabatic spin transport

**Check.** Larmor angular frequency at 1 mT is 1.8e5 rad/s; neutron speed at 14.7 meV is 1.68 km/s; a 90 deg field rotation over an assumed 0.3 m gives 8.8e3 rad/s; ratio about 20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Summary:** An order-of-magnitude adiabaticity estimate is satisfied.

### A-04: Cell relaxation times

**Check.** 0.82 exp(-42/131.1) = 0.595, matching Fig. 5 at 42 h. Kenji's decay is not shown; the quoted errors are presumably fit errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Shimpachi data follow the fitted exponential; Kenji data are not shown.

### A-05: Decay within one map is negligible

**Check.** 20 min / 128 h = 0.26%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.1
- **Summary:** 20 min is 0.25% of 131 h.

### A-06: 3He cross section at 14.7 meV

**Check.** 5333 b at 25.3 meV [C-007] times sqrt(25.3/14.7) = 6997 b. The abstract of Passell & Schermer [C-006] reports the spin dependence; whether it tabulates the absolute value was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-006
- **Summary:** The number follows from the 1/v law; the cited 1966 paper is about spin dependence.

### A-07: Areal densities of the cells

**Check.** 18.5/3.2 = 5.8 cm and 18.8/3.1 = 6.1 cm, plausible internal lengths for 67 and 65 mm cells. The transmission data are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; Table 1
- **Summary:** Consistent with Table 1 densities and a path near 6 cm.

### A-08: One areal density for all pixels

**Claim (verbatim).** "the solid angle covered by the cell was sufficiently small (up to 4◦) that the variation in d could be neglected" (Sec. 4.1, p. 13)

**Internal evidence.** Asserted. A ray at 4-5 deg crosses the cell, 430 mm away, 30-37 mm off axis, at or near the 36 mm outer radius.

**Literature.** No outside source.

**Alternatives.** If the end windows are curved or the ray clips the side wall, d falls towards the edge; the paper gives no window shape.

**Standard practice.** A pixel-resolved unpolarized transmission map would test it (P-4).

**Strongest reading.** Pa = tanh(O PHe) is near saturation (O PHe about 2.0-2.9 over 0-42 h), so Pa, and asymmetries, change little with d; Ta, and hence corrected absolute intensities, depend on d much more strongly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; Table 1
- **Would settle it:** A measured transmission map of the unpolarized cell across the analysing disc.
- **Summary:** Holds for asymmetries; not shown for absolute intensities near the cell edge.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-07
- Registry changes made in this phase: none
