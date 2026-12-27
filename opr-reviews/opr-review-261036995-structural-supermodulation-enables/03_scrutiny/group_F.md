# Group F: Resonance interpretation and mechanism

Re-read for this group: pp. 5–7, Fig. 4d–g, Table I, p. 1 (statement that the SM "breaks the in-plane equivalence of the a and b axes in both transport and optical response [20, 25, 26]"), and Group E verdicts.

### F-01: Premise that a structural anisotropy would be wavelength independent

**Claim (verbatim).** "If the mode anisotropy depended only on the vibrational modes of the crystal structure, varying the excitation energy would modify the overall scattering intensity alone while preserving the same geometric and directional trends across all wavelengths." (p. 5)

**Internal evidence.** Asserted. It holds for a non-resonant (Placzek-limit) Raman tensor measured in a transparent medium. Bi-2212 is metallic and absorbing at all three wavelengths, and the paper itself states that its optical response differs along a and b (p. 1, citing [26]). The measured Ixx/Iyy then contains, besides the tensor ratio, the ratio of the light-coupling factors (transmission into the crystal, absorption depth) for the two polarizations at both the incident and scattered wavelengths, which themselves vary with wavelength. So a wavelength-dependent intensity ratio does not by itself require a wavelength-dependent tensor.

**Alternatives.** Anisotropic, dispersive optical constants; instrument polarization response (E-01).

**Standard practice.** P-35: in absorbing anisotropic crystals, angle-resolved Raman is analysed with complex tensor elements and corrected for optical anisotropy before tensor ratios are compared across wavelengths.

**Strongest reading.** In the absence of resonance, and of dispersive optical anisotropy, the tensor ratio would be wavelength independent.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 5
- **Would settle it:** a-axis and b-axis optical constants of the crystal at 458, 532 and 660 nm (from polarized reflectivity or ellipsometry) and the corrected ratios.

### F-02: 0.3% orthorhombicity cannot explain a factor ~5

**Check.** That a 0.3% lattice-parameter difference [C-004] is far too small to give a factor ~5 directly is reasonable. But a lattice-parameter difference is not the only static structural anisotropy: the SM itself is a large static displacement field along b, which by symmetry can make Raa and Rbb differ for any mode, without any electronic resonance. The argument therefore excludes orthorhombic strain, not static structure as a whole.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-004
- **Would settle it:** a calculated non-resonant Raman tensor for the 118 cm−1 mode in the modulated structure.

### F-03: The anisotropy must reside in the electronic part of the vertex

**Claim (verbatim).** "The anisotropy must therefore reside in the electronic part of the Raman vertex and be directly enhanced by resonance effects." (p. 5)

**Internal evidence.** Follows from F-01 and F-02, which both leave alternatives open: a static SM-induced tensor anisotropy (F-02) and dispersive optical anisotropy (F-01). "Must" is stronger than the argument allows. The Raman tensor is always an electronic polarizability derivative, so "electronic part" is true by definition; the content of the claim is the resonance enhancement, which rests on E-04 and F-04.

**Standard practice.** P-7, P-24: alternatives tested by measurement.

**Strongest reading.** The measured contrast varies with excitation wavelength, which is consistent with a resonant contribution.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: p. 5
- **Would settle it:** the same as F-01, together with a single-setup excitation profile (F-04).

### F-04: Non-monotonic tensor ratio is characteristic of a resonance

**Claim (verbatim).** "This non-monotonic evolution, peaking at intermediate photon energy, is characteristic of a resonance rather than a structural selection rule." (p. 6)

**Internal evidence.** Three points: 1.5 (2.71 eV), 2.2 (2.33 eV), 1.1 (1.88 eV), each a single measurement without uncertainty. The middle point is from one instrument and the outer two from another (E-01); the low-energy point is a single mode on a filter edge (E-03). Three points from two setups cannot establish a peak in a resonance profile; an instrument offset between the setups alone would produce the same "non-monotonic" pattern.

**Literature.** Resonance profiles of Bi-2212 phonons [42] could not be opened [C-007]; [24] is cited alongside but is an ARPES paper that does not report Raman resonance profiles [C-003].

**Alternatives.** Instrument offset; dispersive optical anisotropy (F-01).

**Standard practice.** P-34: a resonance profile with several excitation energies on one calibrated setup, compared with the optical absorption.

**Strongest reading.** The ratio is larger at 532 nm than at the other two wavelengths as measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: p. 6, Table I, Methods; C-003
- **Would settle it:** four or more excitation energies between 1.9 and 2.7 eV on one setup with polarization calibration.

### F-05: The anisotropy originates from an electronic resonance (H-4, first part)

**Claim (verbatim).** "indicating that the anisotropy originates from an electronic resonance" (Abstract)

**Internal evidence.** The evidence is E-04 and F-04: the 118 cm−1 contrast differs between wavelengths, and at 532 nm the ~61 and ~460 cm−1 modes stay isotropic while 27/52/118 cm−1 are strongly anisotropic, which shows the effect is mode selective rather than a uniform artefact on that setup. That mode selectivity is a real point in favour of a phonon-specific, excitation-dependent tensor. Against it: the cross-wavelength comparison mixes two instruments without polarization cross-calibration (E-01), the 660 nm evidence is one mode on a filter edge (E-03), the optical-anisotropy alternative is not addressed (F-01), and the bulk anisotropy at 532 nm could be largely non-resonant and SM-structural (F-02), with only its magnitude changing with wavelength. "Indicating" is a hedged word, and the data are consistent with the claim.

**Literature.** That resonance makes Raman tensors excitation dependent in cuprates is standard background (the decomposition into resonant contributions is set out in [C-001]); whether Bi-2212's 118 cm−1 mode shows such a profile [42] could not be checked [C-007].

**Alternatives.** As above; none is excluded by measurement.

**Standard practice.** P-5, P-6, P-34, P-35.

**Strongest reading.** The xx/yy contrast of the 118 cm−1 mode depends on excitation wavelength as measured on two setups, consistent with, but not demonstrating, a resonant origin of its magnitude.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Table I, Fig. 4d–f, Methods; C-001
- **Would settle it:** a single-setup, polarization-calibrated excitation profile of r for the 118 and 27 cm−1 modes, with the a- and b-axis optical constants at each wavelength.

### F-06: The resonance is induced by the supermodulation (H-4, second part; title)

**Claim (verbatim).** "induced by the supermodulation" (Abstract; also the title, "Structural supermodulation enables resonant Raman determination…")

**Internal evidence.** No measurement in the paper varies or removes the SM, and none measures the intermediate electronic states. The argument (pp. 6–7) is that the SM folds bands along b [24], so that optical transitions involving these states are "accessible for light polarized along b, but not along a" (F-07), and that the resonant tensor inherits this asymmetry. Each step is asserted. The paper's own data do not distinguish SM-induced resonance from (i) a resonance of the ordinary CuO2/BiO electronic structure whose matrix elements are anisotropic because of the orthorhombic, SM-distorted structure without any SM-specific intermediate states, or (ii) the non-resonant SM-structural tensor anisotropy of F-02 combined with wavelength-dependent optical constants (F-01). The 27 and 52 cm−1 modes owe their existence to the SM, but that makes their polarization follow the SM direction whatever the resonance mechanism; it does not show that the resonance is SM induced.

**Literature.** [24] [C-003] reports superstructure replica bands displaced along b* near the Fermi level, measured by 7 eV laser ARPES at meV energy scales; it does not address optical transitions at 1.9–2.7 eV or their polarization selection. Using it for the claim that eV-scale transitions are "accessible for light polarized along b, but not along a" goes beyond what it reports. [20] [C-002] supports that the SM is along b*, not that it controls optical resonances.

**Alternatives.** (i) and (ii) above. Nothing in the paper excludes them.

**Standard practice.** C-CONTROLS-1 (P-6): a comparison in which the claimed cause is absent. For an SM-induced effect, the natural control is a Bi-2212 crystal with the SM suppressed or altered (for example by Pb substitution), or a related compound without the SM, measured with the same protocol. P-7, P-8: an independent line of evidence (polarized optical conductivity along a and b) linking the anisotropy to SM-derived states.

**Strongest reading.** The SM sets the direction along which the SM-activated 27 and 52 cm−1 modes are strong, and the 118 cm−1 contrast is in counter-phase with them at 532 nm (C-05). That the excitation dependence of the contrast is caused by an SM-induced electronic resonance is a hypothesis the data do not test.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: pp. 6–7 (argument without measurement), Table I, Methods; C-003
- **Would settle it:** the same three-wavelength, single-setup measurement on a crystal with suppressed SM (for example Pb-substituted Bi-2212), compared with the pristine crystal.

### F-07: Transitions accessible only for b-polarized light

**Claim (verbatim).** "Optical transitions involving these states therefore acquire a strongly directional character: they are accessible for light polarized along b, but not along a." (p. 6)

**Internal evidence.** Asserted; no optical measurement along a and b is shown. If such transitions were accessible only for b-polarized light, one would expect the SM-related resonance to enhance yy-type scattering; the 118 cm−1 mode instead peaks along a, which the paper explains by "opposite weighting" (F-08) without evidence.

**Literature.** Not supported by [24] [C-003] (see F-06). The paper states (p. 1) that the optical response of Bi-2212 is anisotropic in-plane [26], which, if confirmed, is a weaker statement than "accessible ... but not along a".

**Strongest reading.** SM-folded bands exist along b* (from ARPES); their optical selection rules are not established here.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** polarized optical conductivity (reflectivity or ellipsometry) along a and b over 1.8–2.8 eV.

### F-08: 118 cm−1 mode couples with opposite weighting, so peaks along a

**Check.** Asserted after the fact to reconcile the 118 cm−1 maximum along a with F-07. No calculation or measurement supports the "opposite weighting", and it differs from the mechanism offered on p. 4 (C-04). As a mechanism it is untested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** paper: p. 6 versus p. 4
- **Would settle it:** a calculated resonant Raman tensor for the 118 cm−1 mode.

### F-09: 458 nm accesses SrO/apical-oxygen intermediate states

**Check.** Hedged ("suggests", "likely") and not testable as written: no intermediate states are identified or measured. It rests on E-01, whose 458 nm anisotropies may partly be instrumental. What would make it testable: an assignment of the 2.7 eV transitions from the optical conductivity or a calculation.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 6
- **Would settle it:** polarized optical conductivity or a calculated orbital-resolved optical response at 2.7 eV.

### F-10: 118 cm−1 phonon remains active while its anisotropy collapses at 660 nm

**Check.** Fig. 4f shows the 118 cm−1 band at 660 nm, broad and noisy and on the filter edge, with xx and yy close; this matches the claim for that mode. "Collapses" rests on one measurement without uncertainty on the second setup (E-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4f, Table I
- **Would settle it:** a 660 nm angle scan of the 118 cm−1 mode with better signal and a low-wavenumber filter.

### F-11: Higher energies enhance anisotropy of higher-frequency modes; lower energies shift it to lower frequencies

**Claim (verbatim).** "Higher laser excitation energies selectively enhance the polarization anisotropy of the higher-frequency vibrational modes, whereas lower excitation energies shift the resonance enhancement toward the lower-frequency regime" (Fig. 4 caption)

**Internal evidence.** Table I: at the higher energy (458 nm) the anisotropy of the low-frequency ~61 cm−1 mode rises (25% versus 5% at 532 nm), and that of the ~118 cm−1 mode falls (40% versus 65%); at the lowest energy (660 nm) no low-frequency mode has a reported anisotropy at all, and the one mode reported (118 cm−1) is nearly isotropic. Neither half of the caption matches the table. The main text (p. 7) states the opposite principle: a mode's resonant response reflects the overlap of its displacement pattern with the resonant states, "not its vibrational frequency".

**Strongest reading.** Different modes change their anisotropy differently with wavelength.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; Table I; p. 7
- **Would settle it:** a corrected caption consistent with Table I and the text.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05, F-06 (title and abstract; synthesis)
- Registry changes made in this phase: none
