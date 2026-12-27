# Phase 3: Group E, Excitation-energy dependence and mechanism

### E-01: 458 nm anisotropies

**Claim (verbatim).** "upon excitation at 458 nm, the ∼52 and ∼118 cm−1 modes exhibit a moderate anisotropy (19% and 40%), whereas the ∼61 and ∼460 cm−1 modes develop a clear polarization dependence" (II, p.5)

**Internal evidence.** Fig. 4d: 61 and 460 cm−1 stronger in yy, 118 in xx. Near 52 cm−1 the signal is still rising out of the filter cut-off.

**Literature.** None needed.

**Alternatives.** Instrument polarization response of the second spectrometer is not reported (P-3).

**Standard practice.** Uncertainties and a polarization calibration.

**Strongest reading.** The 61, 118, 460 cm−1 contrasts; the 52 cm−1 number is weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Table I
- **Would settle it:** Spectra with a lower-cut-off filter and stated background procedure.
- **Summary:** The 61, 118 and 460 cm−1 differences are visible; the 52 cm−1 value sits on the filter edge.

### E-02: Contrast peaks at 532, vanishes at 660

**Claim (verbatim).** "resulting in-plane contrast peaks at 532 nm and nearly vanishes at 660 nm" (Abstract, p.1)

**Internal evidence.** 118 cm−1: r = 40, 65, 9%. At 660 nm Fig. 4f shows a step near 80 cm−1 and only a floor below 50 cm−1, so 27, 52 and 61 cm−1 cannot be observed there; Table I’s “–” is not defined. At 458 nm 27 cm−1 is likewise below the cut-off. The 290 cm−1 value rises from 25 to 31% and 460 cm−1 falls from 22 to 3%, so the trend is not general. In Fig. 4f xx and yy also differ near 150–250 cm−1.

**Literature.** No external check attempted.

**Alternatives.** The 532 nm data come from a WITec system, the others from a Horiba one, with no polarization-response calibration; the 660 nm spectrum has a large background under 118 cm−1, which lowers r if not subtracted correctly.

**Standard practice.** P-3, P-14.

**Strongest reading.** The 118 cm−1 anisotropy is larger at 532 than at 458 nm and small at 660 nm in these measurements.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d–f, Table I
- **Would settle it:** All three wavelengths on calibrated optics with filters passing 27 cm−1, with uncertainties.
- **Summary:** Holds for the 118 cm−1 mode at three wavelengths; the modulation modes were not measurable at 660 nm, and two spectrometers were used.

### E-03: Caption trend

**Claim (verbatim).** "Higher laser excitation energies selectively enhance the polarization anisotropy of the higher-frequency vibrational modes, whereas lower excitation energies shift the resonance enhancement toward the lower-frequency regime" (Fig. 4 caption, p.6)

**Internal evidence.** From 532 to 458 nm (higher energy): 118 falls 65→40%, 290 falls 31→25%; only 61 and 460 rise. At the lowest energy (660 nm) no low-frequency anisotropy is reported.

**Literature.** Not needed.

**Alternatives.** The caption may intend only 61 and 460 cm−1.

**Standard practice.** Caption should match the table.

**Defence pass (Phase 7).** Between 532 and 458 nm, Table I bears out both halves for most modes: 460 and 61 cm−1 gain at the higher energy, and 27, 52 and 118 cm−1 are more anisotropic at the lower one. The trend fails at 660 nm, the lowest energy, and 290 cm−1 runs slightly against it.

**Strongest reading.** Between 532 and 458 nm, 460 cm−1 (and 61 cm−1) are more anisotropic at the higher energy and 27, 52 and 118 cm−1 at the lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Rewrite the caption to match Table I.
- **Summary:** Holds in part between 458 and 532 nm; at 660 nm, the lowest energy, no low-frequency enhancement appears, and 290 cm−1 runs against the trend.

### E-04: Non-monotonic ratio as resonance

**Claim (verbatim).** "This non-monotonic evolution, peaking at intermediate photon energy, is characteristic of a resonance rather than a structural selection rule." (II, p.6)

**Internal evidence.** The ratios 1.5, 2.2, 1.1 reproduce as √((1+r)/(1−r)) from Table I. They have no uncertainties. The square root assumes Raa and Rbb are in phase or that only their moduli matter.

**Literature.** Ref 42 (resonance profiles) was not accessed [C-013].

**Alternatives.** Wavelength-dependent optical constants along a and b (absorption, reflectivity, penetration depth) change xx/yy without any Raman resonance; instrument response; backgrounds.

**Standard practice.** P-13: absolute intensities normalized to a reference, and more energies.

**Strongest reading.** The measured 118 cm−1 ratio is excitation dependent, so anisotropy is not set by lattice constants alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, p.6
- **Would settle it:** Normalized resonance profiles of Raa and Rbb at more energies, corrected with anisotropic optical constants.
- **Summary:** The ratio depends on excitation energy, as any dispersive electronic tensor may; three points of a ratio from two instruments do not show a resonance profile.

### E-05: Electronic resonance origin

**Claim (verbatim).** "indicating that the anisotropy originates from an electronic resonance" (Abstract, p.1)

**Internal evidence.** Evidence is the change of r across three wavelengths (E-02, E-04). No absorption or resonance profile is measured; Fig. 4g is a schematic.

**Literature.** Raman tensors in cuprates are known to depend on excitation energy [C-006].

**Alternatives.** Anisotropic absorption and reflectivity, instrument differences, background subtraction.

**Standard practice.** P-13.

**Strongest reading.** The anisotropy varies with excitation energy, consistent with an electronic, possibly resonant, contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, p.6–7
- **Would settle it:** A resonance profile with anisotropic optical constants measured on the same crystal.
- **Summary:** Excitation dependence implicates electronic states; a resonance as the origin is not isolated from other wavelength-dependent optics.

### E-06: Resonance induced by SM

**Claim (verbatim).** "electronic resonance induced by the supermodulation" (Abstract, p.1)

**Internal evidence.** The argument: the modulation breaks a/b equivalence, ARPES sees replica bands along it, so the resonance inherits the asymmetry. Each step is plausible; none is tested. All data are from modulated material.

**Literature.** Gao et al. report superstructure bands but no Raman or optical resonance [C-007]. Tokita et al. (not cited) find that optical birefringence and dichroism decrease when Pb substitution suppresses the modulation [C-010], which makes the hypothesis plausible without showing it for the Raman resonance: the peaks they report are in the UV (330–345 nm), and Pb substitution also changes the chemistry.

**Alternatives.** Orthorhombicity and local distortions independent of the modulation; anisotropic optics. Ref 52 attributes the 118 cm−1 anisotropy to the orthorhombic distortion [C-003].

**Standard practice.** P-4: the control is Pb-doped Bi-2212 with suppressed modulation.

**Strongest reading.** The modulation is a candidate cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.6–7; C-010
- **Would settle it:** The same multi-wavelength polarized scans on Pb-substituted crystals in which the modulation is suppressed.
- **Summary:** No sample or condition without the supermodulation is measured, so its effect is not separated from the orthorhombic lattice.

### E-07: Static anisotropy argument

**Claim (verbatim).** "For the ∼118 cm−1 mode, a static lattice anisotropy of just ≈0.3% cannot account for such a pronounced contrast." (II, p.5)

**Internal evidence.** No calculation links (b − a)/a to Raa/Rbb. The static structure also contains the modulation displacements and orthorhombic internal coordinates, which are not small in the same sense. The next sentence infers that the anisotropy “must” be resonant; an electronic polarizability derivative is anisotropic off resonance too.

**Literature.** The authors’ ref 52 explains the same anisotropy by orthorhombic distortion with complex tensor elements [C-003].

**Alternatives.** Static structural anisotropy of the full cell.

**Standard practice.** A first-principles Raman tensor would test it.

**Defence pass (Phase 7).** The change of the 118 cm−1 ratio with excitation energy (p.6, Fig. 4d–f, Table I) already shows that the lattice constants alone do not fix the contrast, and E-05 rests on that. Dropping or qualifying this sentence leaves the conclusions standing as narrowed there.

**Strongest reading.** The anisotropy is large compared with the lattice-constant mismatch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-003
- **Would settle it:** Calculated Raman tensor for the orthorhombic cell with and without the modulation.
- **Summary:** A lattice-constant mismatch does not bound a Raman tensor ratio, which depends on internal atomic positions and local symmetry.

### E-08: Cited resonance profiles

**Claim (verbatim).** "as evidenced by the distinctly different resonance profiles of CuO2 plane oxygen vibrations (attributed to electronic transitions between hybridized Cu 3d – O 2p states and the upper Hubbard band) compared to those of BiO and bridging-oxygen layers [24, 42]" (II, p.5)

**Internal evidence.** Cited only.

**Literature.** Ref 24 reports ARPES hybridization of superstructure bands, not Raman [C-007]. Ref 42 was not reached [C-013].

**Alternatives.** Ref 42 alone may support it.

**Standard practice.** Cite only the source that contains the profiles.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-013
- **Would settle it:** The text of ref 42.
- **Summary:** Ref 24 is an ARPES study with no phonon resonance profiles; ref 42 could not be accessed.

### E-09: 27 and 52 as SM excitations

**Check.** Matches the assignment of ref 38. Basis: C-001.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the assignment of ref 38.

### E-10: Optical selection rule

**Claim (verbatim).** "they are accessible for light polarized along b, but not along a" (II, p.6)

**Internal evidence.** No matrix-element calculation or polarized optical measurement. The same paragraph then has the 118 cm−1 mode couple to these states and peak along a.

**Literature.** Ref 24 is ARPES and does not address optical polarization selection [C-007].

**Alternatives.** Replica bands can take part in transitions of either polarization unless symmetry forbids it; no symmetry argument is given.

**Standard practice.** A selection rule needs a symmetry derivation or calculation.

**Strongest reading.** The modulation folds bands along b.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; C-007
- **Would settle it:** A symmetry analysis or calculation of the optical matrix elements for the folded bands.
- **Summary:** Band replicas displaced along b do not imply that transitions into them are forbidden for light polarized along a.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06
- Registry changes made in this phase: none
