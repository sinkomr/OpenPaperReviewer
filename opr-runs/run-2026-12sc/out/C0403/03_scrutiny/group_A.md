# Group A: samples, STM and prior knowledge

### A-01: step array as designed

**Check.** Fig. 2a,b shows 12 terraces and 11 steps in 1000 nm, mean width about 80 nm against a design of 89 nm (0.31 nm / tan 0.2° = 89 nm). The summed step height, 7×0.31 + 4×0.62 = 4.65 nm, is a tilt of 0.27°. "Approximately follows" is accurate. STM is on the doped-substrate sample, not on the transport films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The topograph shows a roughly parallel step array near the designed spacing.

### A-02: steps act as Josephson junctions

**Check.** Uchihashi et al. [C-004] report macroscopic supercurrent on this surface and conclude the steps are strongly coupled Josephson junctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited work reports what it is cited for.

### A-03: core size 80-100 nm

**Check.** Yoshizawa et al. [C-003] give widths across the step of 80 and 103 nm for two elongated vortices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited widths are 80 and 103 nm.

### A-04: substrate dopants negligible

**Check.** The statement is about Tc and rests on earlier work. Ref. [17] (C-005) reports mean-field Tc0 of 2.97-3.14 K on non-doped substrates, consistent with the 3.1 K used here. Ref. [2] was not opened. Equal Tc does not test other properties, but no conclusion here rests on more than comparable Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Tc on non-doped substrates matches the value used; reference [2] was not opened.

### A-05: energy gap and ratio

**Check.** 0.552 meV / (0.08617 meV/K × 3.1 K) = 2.07, matching the quoted 2.06 to rounding. The Dynes fit in Fig. 2d follows the data closely. No uncertainty, broadening or fit temperature is given, and Tc is assumed; none of this affects a conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Gap and ratio follow from the spectrum and the assumed Tc.

### A-06: gap homogeneous at zero field

**Claim (verbatim).** See registry.

**Internal evidence.** The only evidence is Fig. S1, which was not available (arXiv v1 has no ancillary files; the publisher page returned HTTP 403).

**Literature.** Yoshizawa et al. [C-003] saw weakly bright regions along steps at zero field on this surface, so a zero-field map is a relevant control.

**Alternatives.** Not assessable.

**Standard practice.** A zero-field map is the right control (P-12).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A; C-003
- **Would settle it:** Fig. S1.
- **Summary:** The evidence is in supplementary material that could not be obtained.

### A-07: Josephson vortices observed at steps

**Claim (verbatim).** "The elongated bright regions straddling atomic steps are assigned to the cores of Josephson vortices." (p. 3)

**Internal evidence.** Fig. 2c shows bright regions centred on step lines and elongated along them. At 0.04 T, a 1 µm² field of view should hold B·A/Φ0 = 0.04×10⁻¹² / 2.07×10⁻¹⁵ ≈ 19 flux quanta, which is compatible with the number of bright regions, though scan jumps make counting uncertain.

**Literature.** Yoshizawa et al. [C-003] established elongated vortices with partly recovered gap at steps on this surface, with spectra.

**Alternatives.** Step-related suppression of the gap: excluded if Fig. S1 shows none at zero field (not seen here) and made unlikely by [C-003], where features move with field.

**Standard practice.** Field dependence and site spectra would be the full demonstration (P-12); both exist in [C-003].

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-003
- **Summary:** The map agrees with an established observation on the same surface and with the expected flux count.

### A-08: vortices mobile along steps

**Claim (verbatim).** See registry.

**Internal evidence.** Vortices in Fig. 2c end abruptly at horizontal scan lines. The paper itself says the mechanism cannot be determined and may be tip-induced.

**Literature.** [C-003] also saw contrast changes during scanning at constant field.

**Alternatives.** Tip-induced depinning; tip or feedback changes (the jumps run across several terraces). Neither is excluded. A jump between lines shows that a vortex moved, not the direction it took.

**Standard practice.** Repeated scans, forward/backward and rotated scan directions (P-4).

**Strongest reading.** Some vortices rearranged during the scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Repeated images with the scan direction rotated, showing displacements along the step lines.
- **Summary:** Rearrangement is visible; mobility specifically along steps is not shown.

### A-09: cores pinned at constrictions do not affect transport

**Claim (verbatim).** See registry.

**Internal evidence.** One feature (B) that stays put during one image. No transport test.

**Literature.** None cited.

**Alternatives.** Pinned vortices add to the vortex density in Eq. (1) without contributing to motion, and constrictions can be the sites that limit motion across or along steps.

**Standard practice.** Not tested; would need samples with different constriction density.

**Strongest reading.** Some cores sit at constrictions and were not moved by scanning.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Transport on films with deliberately different step roughness.
- **Summary:** Immobility in one image does not show that such sites are irrelevant to transport.

### A-10: shadow-mask current path gives quantitative resistance

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 1b is schematic. The geometry factor and contact layout are deferred to the unavailable supplement.

**Literature.** [C-004] used a shadow-mask pattern and obtained sheet resistance through a finite-element geometry factor, so the factor matters.

**Alternatives.** Not applicable.

**Standard practice.** State the geometry factor (P-2).

**Strongest reading.** A patterned path was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A; C-004
- **Would settle it:** The Methods section of the supplement.
- **Summary:** The conversion to sheet resistance is not given in the material available.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
