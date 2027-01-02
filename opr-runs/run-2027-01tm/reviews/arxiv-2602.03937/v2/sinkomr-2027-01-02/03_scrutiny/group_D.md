# Group D: Beyond critical dosing: band inversion

### D-01: Polarization separates hole and electron bands

**Check.** Fig. 4(c) shows mainly a downward-opening branch and 4(d) an upward-opening one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** LV and LH maps show different branches.

### D-02: Dichroism follows from M100 symmetry

**Claim (verbatim).** "This linear dichroism arises from the M100 mirror symmetry, which protects the band inversion at the Y point" (p. 15, Fig. S4)

**Internal evidence.** Fig. S4(a) draws the scattering plane as x-z, perpendicular to the y-z mirror. It draws both polarization arrows with LV along -x and LH in the other direction, while the text places LH inside the mirror plane.

**Literature.** Even/odd selection rules apply when the detector and light are arranged about the mirror plane; the in-plane polarization is then even and the normal one odd [C-008].

**Alternatives.** With a scattering plane normal to the mirror, p-polarized light has components both in and normal to the mirror plane, so it does not select one parity; 'linear vertical' would ordinarily be along y, which is in the mirror plane and would reverse the assignment.

**Standard practice.** State the measured geometry: slit direction, incidence plane, sample azimuth (P-14).

**Strongest reading.** The two polarizations weight the two branches differently. The parity assignment may be right for a geometry other than the one drawn.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a), p. 15; C-008
- **Would settle it:** A corrected geometry sketch with beamline polarization definitions and sample azimuth.
- **Summary:** The drawn geometry does not give LH and LV definite mirror parity.

### D-03: Band inversion seen beyond critical dose

**Claim (verbatim).** "By extracting the MDC peaks and fitting them linearly, we clearly visualize the band inversion in Fig. 4(e)" (p. 5, Fig. 4(e))

**Internal evidence.** Fig. 4(e) has MDC peak points and fitted lines that put the hole-branch apex near -0.7 eV and the electron-branch apex between -1.1 and -1.2 eV, an overlap of 0.4 to 0.5 eV. This review took energy profiles at the apexes from the rendered images of Fig. 4(c,d): both polarizations peak near -1.0 eV (within about 0.1 eV), each with a half-maximum width of about 0.5 eV. The calculated inversion in Fig. S4(b) is 0.21 eV.

**Literature.** In black phosphorus the inverted regime was analyzed on a dose series [C-003].

**Alternatives.** Near a band edge, MDC fits return a peak from lineshape tails even past the edge, which can push the MDC points at the apex, and the fitted vertex, up for the hole branch and down for the electron branch. LV and LH spectra are separate measurements; an energy offset between them is not excluded. A touching or nearly touching pair would give the same maps.

**Standard practice.** EDCs at Y for both polarizations, fitted, would be the direct test (P-13). The dose and sample of Fig. 4(c,d) are not stated (P-12). The profile measurement here uses a color image and is only indicative.

**Strongest reading.** Beyond critical dosing there are electron- and hole-like branches that meet or overlap near -1 eV; the size, and hence the inversion, is not established by the data shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c-e), Fig. S4(b)
- **Would settle it:** EDCs at Y in LV and LH on the same surface, showing the hole maximum above the electron minimum by more than the fit uncertainty.
- **Summary:** MDC peaks and line fits give an overlap that the Y-point intensity does not show.

### D-04: Inverted gap too small for ARPES

**Check.** The stated energy resolution is about 30 meV and the measured widths are larger still; a meV-scale gap cannot be resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A meV gap is far below 30 meV resolution.

### D-05: Slab DFT shows inversion after dosing

**Check.** Fig. S4(b) shows bands of opposite mirror character inverted by about 0.2 eV at Y. Spin-orbit coupling and Gd 4f treatment are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(h) and S4(b) show the inversion in the calculation.

### D-06: Bulk remains gapped and trivial

**Check.** The grey bands in Fig. 4(g,h) keep a gap at Y. No bulk invariant is computed, but no bulk inversion is seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bulk-like slab bands stay separated at Y.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
