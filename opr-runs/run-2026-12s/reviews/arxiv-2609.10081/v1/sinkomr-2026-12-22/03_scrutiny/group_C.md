# Group C: Electronic-structure calculations

### C-01: In-plane band structures

**Check.** Panels agree at the plotted resolution, as expected. Method details are in the Methods; no inputs or code are shared (P-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Figs. 2e-f
- **Summary:** The two calculated panels are visibly alike.

### C-02: Spin-direction dependence of Dirac gaps

**Check.** The gap values are not quoted here and are hard to read from Fig. 2, but [29] (C-007, full text) reports the same orbital-selective behaviour. A correction notice exists on [29]; its content was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e-g; C-007
- **Summary:** Agrees with published calculations and photoemission (gap 1 about 0.5 to 60 meV; gap 2 about 120 to 100 meV).

### C-03: Calculated Hall component for two spin directions

**Claim (verbatim).** "is considerably larger when the Fe moments are aligned along the y axis than when they are oriented along the z axis, consistent with previous reports 27." (p. 7, Fig. S6)

**Internal evidence.** Fig. S6 plots one component for m ∥ y and m ∥ z; the m ∥ z curve scatters within roughly ±100 about zero. In a ferromagnet of this hexagonal symmetry with m ∥ c, only the Hall component in the basal plane is allowed; the component measured with field along y is forbidden. The text also labels it sigma_zz, a diagonal element.

**Literature.** [27] (C-002) discusses anisotropy between the in-plane and out-of-plane Hall conductivities, each in its own geometry.

**Alternatives.** A component definition different from the one inferred here would change this; the paper does not define it.

**Standard practice.** State the tensor component and compare the allowed one for each moment direction.

**Strongest reading.** For m ∥ y the calculated sigma_zx is large; for m ∥ z it is zero, as symmetry requires.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S6; C-002
- **Would settle it:** Compare sigma_xy for m ∥ z with sigma_zx for m ∥ y.
- **Summary:** The same tensor component is compared for both directions; for moments along z it vanishes by symmetry, so this does not compare the two Hall responses.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
