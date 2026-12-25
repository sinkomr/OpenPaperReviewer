# Group E: Electronic structure

### E-01: AFM-G lowest

**Check.** Table 2: all other tested orders lie 0.14 eV/f.u. or more higher in both functionals. Only collinear orders are tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Table 2 shows it for the tested set.

### E-02: Calculated moments

**Check.** Reported without a figure; input and output files are deposited but could not be opened here. They are calculated values, not measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5
- **Summary:** Plain statement of a calculation result.

### E-03: r2SCAN lowers the DOS

**Check.** Fig. 6 shows about 2.1 (PBEsol) and 0.8 (r2SCAN) states/eV f.u. at EF, and Fig. 5 shows bands shifted apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Fig. 6
- **Summary:** Directly shown.

### E-04: Three-dimensional Fermi surface

**Claim (verbatim).** See registry: "Electronic structure calculations reveal a three-dimensional Fermi surface"

**Internal evidence.** No Fermi surface is plotted. Fig. 5 shows that the crossings in the Gamma-X-M plane differ clearly from those in the Z-R-A plane, and bands disperse along Gamma-Z, so the calculated states at EF depend on kz.

**Literature.** None needed.

**Alternatives.** A plot of the Fermi sheets could still show some nearly cylindrical ones.

**Standard practice.** A Fermi-surface plot (P-6); optional for the claim.

**Strongest reading.** The calculated electronic structure is three-dimensional in character.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Band crossings differ between kz planes; a surface plot would show it directly.

### E-05: Substantial electronic correlations

**Claim (verbatim).** See registry: "suggest the presence of substantial electronic correlation effects"

**Internal evidence.** gamma(exp)/gamma(band) is 2.93/2.1 = 1.4 (2.7/2.1 = 1.3) with PBEsol and 2.93/0.8 = 3.7 (3.4) with r2SCAN. The word substantial rests on the r2SCAN end. gamma is not corrected for Mn5Ge3.

**Literature.** SCAN, the parent of r2SCAN, overstates magnetism in itinerant transition metals [C-005]; whether r2SCAN does so here was not checked. Larger calculated moments (3.77 against 3.28 muB) accompany the lower DOS.

**Alternatives.** A ratio near 1.3-1.4 is within ordinary electron-phonon and magnon renormalization; the impurity and disorder also add to the measured gamma; an r2SCAN over-split DOS inflates the ratio.

**Standard practice.** Subtract the impurity term, and compare functionals or DFT+DMFT against a measured moment (P-11).

**Strongest reading.** The measured gamma exceeds the calculated bare DOS by a factor between about 1.3 and 3.7 depending on the functional.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5; paper: Sec. 3.4; C-005
- **Would settle it:** ARPES band widths, or gamma on impurity-free material with the functional fixed by the measured ordered moment.
- **Summary:** Enhancement is 1.3-3.7 depending on functional, with impurity uncorrected; substantial correlation is not fixed.

### E-06: Nearest flat band

**Check.** Fig. 5 shows a nearly flat band near +0.75 eV on the short X-R segment and no flat band closer on the plotted path. The plot covers only high-symmetry lines.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Seen along the plotted path.

### E-07: No electronic instabilities

**Check.** Absence of flat bands does not exclude instabilities from nesting or interactions. No susceptibility or nesting calculation is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.5
- **Would settle it:** Lindhard susceptibility from the computed bands.
- **Summary:** Flat bands are not the only route to an instability.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
