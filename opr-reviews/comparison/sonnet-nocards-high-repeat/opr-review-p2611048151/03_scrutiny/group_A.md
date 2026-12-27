# Group A: Samples, tips and set-up

### A-01: Sample and measurement conditions

**Check.** A statement of procedure. It is standard, nothing in the paper contradicts it, and the spectra (superconducting gap near 20 meV in Fig. 3(e), a Pb-tip gap edge near 1.4 meV in Fig. 1(c)) are what a cold, clean cleaved crystal and a superconducting tip should give. The doping, Tc and the number of crystals and cleaves are not stated (P-20); that limits how far the result generalizes, not whether the stated procedure is credible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Tip preparation and verification

**Check.** Indentation of PtIr tips into Pb films is a known way to make superconducting STM tips (not a source opened here; [31] used a different, proximity-bilayer tip). The verification spectra on the Pb film are not shown, but the tip gap edge appears directly in Fig. 1(c) and the Josephson peak itself requires a superconducting tip. Missing: any record of the tip's state before and after the maps (P-5, P-6; optional).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Tip gap of 1.4 meV

**Check.** Fig. 1(c) places the tip gap edge at about 1.4 mV, the value used in the calculation (Fig. 4 caption, Delta_t = 1.4 meV). In a superconductor-insulator-superconductor spectrum with a nodal sample the low-energy edge sits at the tip gap, as in the calculation of [38] (C-001, Fig. 4(a): "a full gap in the range |omega| < Delta_t"). The same figure of about 1.3-1.4 meV is the gap of the Pb-based tips of [31] (C-002: "1.33 meV"). The value is quoted without an uncertainty, which does not matter at this precision.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Pb substitution suppresses the supermodulation

**Internal evidence.** Fig. 1(b) shows atomic rows on a slowly varying background; the paper does not analyse the topography for a supermodulation wavevector (a Fourier transform would show it). The support is the citations.

**Literature.** [42] (C-005, opened in full) reports that the incommensurate superstructure "can be effectively suppressed by Pb substitution and it nearly disappears with a Pb substitution of x = 0.8", the composition used here. It also notes that the modulation "still survives in the x = 0.8 sample although it has become significantly weakened" in a 10.897 eV ARPES measurement, so "strongly suppresses" is right and "removes" would not be. [39]-[41] were not opened (records only). "Providing a suitable platform" is a judgement of the authors, not a measurable claim.

**Alternatives.** Not applicable; a literature statement.

**Standard practice.** Quoting the composition-specific suppression with a reference is adequate (P-1).

**Strongest reading.** Pb substitution at x = 0.8 strongly weakens the supermodulation, which is what the paper states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Atomic lattice resolved

**Check.** Figs. 1(b) and 2(a) show an atomic lattice with Cu-Cu spacing a0 marked (about 0.38 nm) and 2 Angstrom scale bars; the background variation in Fig. 1(b) is visible as broad bright and dark patches. As a "crystallographic reference" the lattice is only as good as the assignment of the buried Cu and O positions to it, which is a separate matter (C-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: g0(r) taken as the local Josephson response

**Claim (verbatim).** "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0 (r), was recorded as the local Josephson response." (p. 2)

**Internal evidence.** g0(r) is the raw zero-bias conductance at the stated setpoint. The paper's own figures show that it contains a non-Josephson part: the inset of Fig. 1(c) shows a background of roughly 15-20 nS next to a peak of about 36 nS for the highest curve; Fig. 2(d) shows 1-4.7 nS on the diagonals where the paper's own calculation gives zero critical current and attributes the signal to a "quasiparticle background"; the Cu-site spectra of Fig. 3(b) have a zero-bias value that is not zero. No subtraction is applied or described (P-9, P-27). Whether the feedback was reopened at each pixel is not stated.

**Literature.** The companion study [46] (C-006, Supplementary Fig. S11) obtains its Josephson signal "by subtracting the average tunneling conductance measured at +-140 microvolt from the zero-bias conductance, in order to exclude the contributions from other tunneling processes". That is the usual practice, and the paper does not follow it.

**Alternatives.** The raw zero-bias conductance equals Josephson part plus a background of quasiparticle or noise origin. If the background has a spatial dependence of its own, the maps mix the two.

**Standard practice.** Separate the peak from its background before comparing sites, or show that the background is spatially uniform (P-27, optional but advisable).

**Strongest reading.** g0(r) is the Josephson response plus a background of about 2 nS that is not separated out. The site contrast survives because it is much larger than the background (peak maxima 5.6-10 nS against 1.8-2.5 nS at Cu sites, Fig. 2(c)); the Josephson response at Cu sites and on the diagonals is consistent with zero, not shown to be.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset, Fig. 2(d), Fig. 3(b); C-006
- **Would settle it:** peak-minus-background maps (background taken at about +-0.14 to +-0.3 mV), or the 1/R_J scaling of the zero-bias conductance at a Cu site and on a diagonal.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06 (C-01 to C-10)
- Registry changes made in this phase: none
