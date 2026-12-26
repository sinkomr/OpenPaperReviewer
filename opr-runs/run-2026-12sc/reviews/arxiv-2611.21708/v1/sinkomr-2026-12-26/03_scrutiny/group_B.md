# Scrutiny, group B: Sample, linear response and method

### B-01: linear plasma edge

**Check.** Fig. 1c shows a sharp edge with minimum near 2.0 THz at 14 K and a flat spectrum at 40 K; the qualitative behaviour matches [13] [C-010]. The absolute scale is judged in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-010
- **Summary:** Edge at 2 THz and its disappearance are visible.

### B-02: the plotted reflectivity

**Claim (verbatim).** "Reflectivity spectrum measured at two different temperatures T = 14 K (0.38Tc) and T = 40 K (1.1Tc), obtained from time-resolved terahertz spectroscopy by scaling the ratio between the reflectivity at 45 K by the measurements in [13]." (Fig. 1c caption)

**Internal evidence.** Read at 600 dpi, the 14 K points reach 1.10 ± 0.02 between about 1.15 and 1.6 THz. A passive sample in equilibrium cannot reflect more than it receives, so the absolute scale is off by at least 10 % there. The reference reflectivity comes from another crystal and study [13]; the caption's wording of the scaling is ambiguous.

**Literature.** [13] (abstract) supports the edge itself [C-010]; its 45 K values were not seen.

**Alternatives.** Reference mismatch between crystals, alignment drift with temperature, or diffraction from a ~4 mm sample would each give R > 1; nothing in the paper excludes them.

**Standard practice.** State the reference procedure and its uncertainty (P-5). (P-5)

**Strongest reading.** The edge position is reliable; the absolute values are good to about 10 % at best.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** The raw reflectivity ratios and the reference spectrum used.
- **Summary:** Plotted reflectivity reaches 1.10, which is unphysical; edge position is unaffected.

### B-03: drive field against the nonlinear threshold

**Claim (verbatim).** "resulting in peak electric fields of ~38 kV/cm and ~21 kV/cm at the sample surface (see also Supplemental Section S1) that together are comparable to the threshold electric field for reaching a nonlinear regime Ethresh = (hwp)/2ed ~ 40 kV cm-1 [39]." (p. 10, Methods)

**Internal evidence.** Recomputed: hbar*wp at 2 THz = 4.136e-15 eV s x 2.0e12 /s = 8.27 meV; divided by 2e gives 4.14 mV. With the LSCO interlayer spacing d = 0.66 nm (the monolayer thickness of LSCO, about 6.6 Å [C-007]) E = 6.3e6 V/m = 63 kV/cm. With d = 1 nm it is 41 kV/cm.

**Literature.** [39] defines the threshold with d of about 1 nm, for LBCO [C-005], which reproduces 40 kV/cm.

**Alternatives.** Fields inside the crystal are smaller than the incident ones for E along c, which lowers the drive further.

**Standard practice.** State d, and the internal field (P-5). (P-5)

**Strongest reading.** The two incident peak fields together (59 kV/cm) are still comparable to 63 kV/cm, so the qualitative statement holds; the quoted threshold of 40 kV/cm is low for LSCO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-005; C-007
- **Would settle it:** The value of d used and the estimated internal field.
- **Summary:** 40 kV/cm assumes d of about 1 nm; the LSCO spacing gives about 63 kV/cm.

### B-04: separating the nonlinear signals by wavevector

**Check.** The method is the one described in [21], read as its preprint [C-003]; at 15 K the three maps peak at the expected (wt, wtau) = (2, 4), (2, 2), (2, -2) THz. [28] checked as a record only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003
- **Summary:** Established geometry; the low-temperature maps behave as expected.

### B-05: sample and Tc

**Check.** The same group reports Tc of about 36 K for this composition [C-003]. The paper does not say how Tc was measured. Figs. 1b and 3a label the crystal La1.84Sr0.17CuO4, a labelling slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003
- **Summary:** Plausible and consistent with earlier work; two figure labels read La1.84.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
