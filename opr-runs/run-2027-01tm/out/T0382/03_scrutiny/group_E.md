# Group E: DFT calculations

### E-01: Thicker slabs approach bulk bands

**Check.** Fig. 6a-d shows more, closer subbands from 1 to 9 QL; Fig. 6f shows the bulk bands. This is a calculation for pristine Sb2Te3 and is the expected behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The calculated subbands become denser with thickness, as expected.

### E-02: Bi doping negligible near band edges

**Check.** The 2 QL doped calculation is only in the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Would settle it:** The supplementary figure.
- **Summary:** The supplement holding the evidence is not available.

### E-03: PDOS sharpens and shifts with thickness

**Check.** In Fig. 5b all peaks have similar widths. The single 1 QL peak is at about -0.17 eV, whereas the band structure of Fig. 6a has its highest valence states at Γ at about -0.52 and -0.74 eV; -0.17 eV is the valence maximum away from Γ. The 2-10 QL panels were not all checked this way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Fig. 6a
- **Would settle it:** The k-point, broadening and projection used for Fig. 5b.
- **Summary:** Peaks shift and multiply, but no sharpening is visible and the 1 QL peak disagrees with Fig. 6a.

### E-04: Interlayer coupling predominantly van der Waals

**Check.** Fig. 6e shows rearranged charge mostly within QLs, with colour bars without numbers. The calculations use PBE with DFT-D3, a pairwise energy and force correction that does not itself change the charge density, so the plot cannot show the dispersion interaction. That QLs are van der Waals bonded is textbook knowledge and is not in doubt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e; Sec. 3
- **Would settle it:** Planar-averaged charge difference and a bonding analysis across the gap.
- **Summary:** Isosurfaces without an interlayer integral or comparison do not separate van der Waals from other coupling.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
