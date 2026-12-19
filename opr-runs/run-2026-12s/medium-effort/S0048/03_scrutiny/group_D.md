# Group D: Photoluminescence and electron-phonon coupling

### D-01: PL assignment

**Check.** The assignment of the CrPS4 PL near 910 nm to the 2E to 4A2 (spin-flip) transition is taken from [31] and [55]. In Phase 7 the full text of the arXiv version of [31] (C-008) was opened: it assigns a multi-peak phosphorescence band from the 2Eg doublet to the 4A2g ground state at ~1.3-1.36 eV, dominant below 100 K. [55] was not opened. The paper's own Fig. 5/S11 show lines at ~905-913 nm (1.36-1.37 eV) consistent with a Cr3+ d-d emission.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, S11; C-008
- **Summary:** The 2E to 4A2 phosphorescence assignment agrees with the full text of [31] (C-008).

### D-02: Vibronic progression shows strengthened electron-phonon coupling around T*

**Claim (verbatim).** "The setting of vibrionic progression in photoluminescence spectra suggests the strengthening of electron-phonon coupling around T*." (Abstract; Sec. 3D p. 10)

**Internal evidence.** Fig. 5 (p. 11) and S11 (p. 24). At 120 K (5c) four Gaussian components (0-0 to 0-3) fit the spectrum; reading the components at 300 dpi, I(0-1)/I(0-0) ~0.77, I(0-2)/I(0-0) ~0.31 (+/- 0.05), against S^2/2 = 0.30 expected for a single-mode Poisson progression with S = 0.77, so the 120 K decomposition is internally coherent. Fig. 5f shows S ~0.7-0.87 from 40 to ~140 K and ~0.23-0.38 from 170 to 300 K: a step between ~140 and ~170 K, 20-50 K above the 120 K used for T* elsewhere (the T* marker in 5f is at ~140-150 K). Above T* the spectrum (5e, 300 K) is fitted with two broad Gaussians peaking at ~915 and ~975-980 nm, ~87 +/- 10 meV apart, about three times the 29 meV spacing, so "S" at 170-300 K compares two bands that are not the first replica of one progression; the 300 K spectrum is weak (the text says non-radiative decay dominates). No uncertainty is shown for most S points; one spectrum series on one sample; PL set-up (wavelength, power, cryostat) is missing from Methods.

**Literature.** [30] (C-003, abstract only) is cited for a similar S enhancement near T*; the abstract does not say so, so this remains unverified. [31] (C-008; full text of its arXiv version opened in Phase 7) reports that the multi-peak phosphorescence from 2Eg is dominant at 50-100 K, is "negligible above 150 K", and is replaced by broad fluorescence from 4T2g through thermally activated reverse intersystem crossing (barrier ~10 meV); it also states that the 0-0 energy is "hardly affected by thermal expansion of lattice and electron-lattice interaction". A loss of resolved structure at 100-150 K is thus the known change of radiative channel, which the step in I(0-1)/I(0-0) at 140-170 K would follow without any change of coupling.

**Alternatives.** Thermal broadening of the zero-phonon line and of sidebands, which blurs a progression at high T without any change of coupling; temperature-dependent redistribution between competing radiative channels (the paper itself notes this in the Introduction); sideband structure involving phonons or magnons in a spin-forbidden transition, in which case I(0-1)/I(0-0) is not a Huang-Rhys factor; non-radiative quenching. None is excluded by measurement.

**Standard practice.** A Huang-Rhys factor needs a resolved progression across the whole comparison range, fit uncertainties and replication (P-9, P-23, P-28, P-29).

**Strongest reading.** Below about 150 K the PL shows a resolved multi-component structure whose first-replica-to-ZPL ratio is ~0.8; above ~170 K the structure is unresolved and the ratio extracted is ~0.3. The temperature of the step is 140-170 K and its interpretation as a change of electron-phonon coupling is not separated from thermal broadening.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c,e,f p. 11; Methods pp. 2-3 (no PL set-up); C-008
- **Would settle it:** PL on several samples with lifetimes and linewidth analysis, with the progression fitted with the same model at all temperatures.
- **Summary:** A step in I(0-1)/I(0-0) is shown at 140-170 K; it coincides with the known phosphorescence-fluorescence switch [C-008].

### D-03: Sudden rise of S

**Claim (verbatim).** "Interestingly, it also showed a sudden rise" (Sec. 3D, p. 10; the sentence ends "at~T*")

**Internal evidence.** Fig. 5f: S rises on cooling from 0.24 (300 K) / 0.23 (170 K) to ~0.82 (140 K), between two points 30 K apart; the T* marker is at ~140-150 K, not 120 K. Most points have no visible error bar. See D-02.

**Literature.** See D-02.

**Alternatives.** As D-02.

**Standard practice.** P-23, P-29.

**Strongest reading.** A step between 140 and 170 K in the ratio of two fitted components, from one sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f p. 11
- **Would settle it:** PL at 5 K steps between 100 and 200 K with uncertainty on S.
- **Summary:** The step is real in the plot but sits at 140-170 K with no error bars.

### D-04: The 29 meV spacing identifies B4 as the vibronic mode

**Claim (verbatim).** "The energy spacing between the zero-phonon line and its subsequent replicas is ~29 meV, confirming that the octahedral shear vibrational mode (B4 Raman mode) primarily mediates this vibronic progression." (Conclusion, p. 16)

**Internal evidence.** 29 meV = 29 x 8.066 = 233.9 cm-1, equal to the B4 frequency (231 cm-1 in Table S1; 233.4-233.7 cm-1 in Fig. 2d; the text says 234 cm-1 on p. 15). Reading Fig. 5b, the 40 K components peak at ~912 and ~934 nm, i.e. 31.9 +/- 3 meV spacing; the 120 K arrow is "~29 meV". The uncertainty of ~3 meV also encompasses A4 (215.3 cm-1 = 26.7 meV) and B5 (255 cm-1 = 31.6 meV). The paper's own configuration-coordinate formula uses Delta Q = sqrt(6 m) Delta r, a breathing-type coordinate, not a shear. A progression in a mode needs a displacement of the excited-state minimum along that coordinate; in the C2 structure the B modes are not symmetric under the two-fold axis, so a displacement along a B coordinate would lower symmetry (this is my reasoning, stated as an argument and not as a verified result).

**Literature.** [31] (C-008, full text of its arXiv version) assigns the ~32 meV average spacing of the same vibronic peaks to a mode at 256.6 cm-1, labelled B7 there (a frequency that matches B5, 255 cm-1, "in-plane P-S symmetric motion" in this paper's Table S1), and not to a mode near 231-234 cm-1; it also states that the 2Eg minimum is displaced along "another normal coordinate".

**Alternatives.** A4 or B5 and the totally symmetric A modes (A5, A6 octahedral breathing) as progression-forming modes; a sideband of a magnon or a local mode.

**Standard practice.** Assign a vibronic progression by comparing with resonant or polarised Raman data and by symmetry (P-8, P-17, P-28).

**Strongest reading.** The ~29-32 meV spacing is compatible with the B4 energy (and with neighbouring modes) within the ~3 meV uncertainty. The sentence "confirming" B4 needs narrowing to "compatible with"; the claim of enhanced electron-phonon coupling (D-02, E-03) does not rest on the mode identity.

- **Headline:** no (conclusion-only detail)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5b,c p. 11; Table S1 p. 19; Discussion p. 15; C-008
- **Would settle it:** polarised and resonant Raman of the same crystal at the PL excitation energy, with a symmetry analysis of the progression-forming mode.
- **Summary:** An energy match within ~3 meV does not confirm B4; [31] assigns the ~32 meV spacing to another mode.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
