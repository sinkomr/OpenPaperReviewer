# Group D: Titanium control

Re-read: p. 4 (Fig. 1d), pp. 6–7 (Fig. 3), pp. 9–10, Fig. S1.

### D-01: Ti shows only small effects

**Check.** Fig. 3: at 67–404 mK the Ti signal steps to about −120 Φ0/A (x1 scale) at contact and then changes by roughly 5–20% under load up to ~0.04 GPa, with no several-fold rise and no collapse. Consistent with the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Ti contact dip ~5% at low T, up to ~20% at high T

**Check.** Read from Fig. 3: at 67–174 mK the dip after contact is a few percent of ~−120; at 300 mK (x4) and 343 mK (x7) it is of order 10–20%. Consistent within reading accuracy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Ti control rules out loop deformation and contact heating (headline)

**Claim (verbatim).** "Importantly, we did not observe any features in our measurements in the Ti control sample that resemble the extreme suppression and enhancement we observed in SrTi0.996Nb0.004O3, which rules out artifacts such as SQUID loop deformation or SQUID contact heating as causes" (p. 10)

**Internal evidence.** The Ti data (Fig. 3) are a genuine and useful control: the same kind of SQUID-on-cantilever loading, a superconducting pillar of similar diameter and Tc, and no several-fold changes. This makes it unlikely that the SrTiO3 features come from the SQUID loop, the field coil or the cantilever alone. What limits the control:
- Stress range: Ti reached ~0.04 GPa (Fig. 3), SrTiO3 ~0.1 GPa (Fig. 2). The SrTiO3 rise occurs mostly at ~10–50 MPa, so the ranges overlap; this is adequate.
- Geometry: the Ti pillar is visibly tapered (Fig. 1d) while the SrTiO3 pillar is cylindrical; heights, bases and the surrounding milled region are not compared; contact was at ~4.5 V rather than ~4 V. The paper does not say whether the same SQUID chip was used.
- Thermal: Ti is an ordinary metal; Nb:SrTiO3 at 6.4×10^19 cm^-3 has a far lower electronic density and hence lower thermal conductance at mK temperatures. Equal heat input at the contact would raise the SrTiO3 pillar's temperature more. The Ti contact dip is of the same sign and grows near Tc (D-02), the pattern expected of heating. So heating is limited by the control but not ruled out for SrTiO3.
- The Ti approach signal appears abruptly near contact, the SrTiO3 approach signal grows over several volts (A-07): the two pillars do not couple to the SQUID in the same way.

**Literature.** Thermal-conductivity values were not opened in this run; the thermal argument is stated as qualitative reasoning.

**Alternatives.** Contact heating of the lower-conductivity SrTiO3 pillar; geometry/coupling differences between the two samples. Neither is tested by a measurement (P-9).

**Standard practice.** A control that differs only in the property under test (for example an SrTiO3 pillar of a different crystallographic orientation, or a pillar of a low-conductivity superconductor without ferroelastic domains), and a heating test (varying field-coil current; P-31, P-34).

**Strongest reading.** The Ti control shows that the SQUID loop, field coil and cantilever loading by themselves do not produce several-fold changes in signal for a metallic superconducting pillar loaded to ~40 MPa; it does not rule out heating or coupling effects specific to the SrTiO3 sample.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 3; Fig. 2; p. 10
- **Would settle it:** The SrTiO3 sweeps repeated at reduced field-coil excitation, with the chip or stage temperature logged during contact.

### D-04: Ti superconductivity independent of stress direction, no domains

**Claim (verbatim).** "Thus, its superconducting state is not expected to have any dependence on stress direction, and domain reorientations under uniaxial stress are also not expected." (p. 10)

**Internal evidence.** α-Ti is hexagonal close-packed, so its elastic response and any strain dependence of Tc are, by symmetry, allowed to depend on stress direction relative to the c-axis; "not ... any dependence" is stronger than the cited "highly isotropic" description supports. The second half (no ferroelastic domain reorientation at ~40 MPa) is reasonable: hcp Ti has no tetragonal-type ferroelastic domains, and deformation twinning needs much higher stresses than those applied. The pillar's grain structure (single crystal or polycrystal) is not stated.

**Literature.** [75–77] records match; not opened.

**Strongest reading.** No structural domain reorientation is expected in Ti at these stresses; a weak directional dependence of its superconductivity is possible but small.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** State the Ti pillar's crystallinity and orientation.

### D-05: α–ω transition at ~10 GPa

**Check.** The applied stress (≤0.04 GPa on Ti) is more than two orders of magnitude below any GPa-scale transition pressure, so the conclusion that the transition is not reached holds regardless of the exact transition pressure. [75,76] records match; not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: highest Ti temperature is above Tc

**Claim (verbatim).** "Each subplot is a different temperature, with the lowest temperature on the top left and the highest temperature, above Tc, on the bottom right." (p. 7, Fig. 3 caption)

**Internal evidence.** The 586 mK panel (x625) still shows a step in the approach signal at ~4 V and a dip under load, similar in shape to the panels below Tc; 501 and 542 mK panels show clear diamagnetic steps. The text gives Ti's Tc as "~0.5 K" (p. 10). No Tc of the Ti pillar is measured, and the signal at 586 mK is not identified as non-superconducting. The statement that the Ti features persist "above Tc" (p. 10) depends on this.

**Strongest reading.** The Ti signal becomes very small (≈0.2 Φ0/A) at 586 mK; whether that temperature is above the pillar's Tc is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (501–586 mK panels); p. 10
- **Would settle it:** A zero-stress temperature dependence of the Ti signal through its transition.

### D-07: Ti pillar fabricated and measured identically

**Claim (verbatim).** "A different micropillar made of titanium was fabricated and measured identically as a control sample." (p. 4, Fig. 1d caption)

**Internal evidence.** Same diameter is stated (p. 6). Differences visible in the paper: the Ti pillar is tapered (Fig. 1d) versus cylindrical; contact at ~4.5 V vs ~4 V; maximum stress ~0.04 vs ~0.1 GPa; temperatures differ. Fabrication details (milling currents, height, base geometry) are not given for Ti.

**Strongest reading.** The Ti pillar was made by FIB and measured with the same procedure, but its geometry and the loading range differ in ways that are shown in the paper.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 3; p. 6
- **Would settle it:** Fabrication parameters, height and base geometry of the Ti pillar.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
