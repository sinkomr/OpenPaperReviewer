# Group E: Vortex-core states and Majorana evidence

### E-01: Coherence lengths

**Check.** Φ0/(2π·35 Å·28 Å) ≈ 34 T, close to the reported perpendicular upper critical field of about 37 T [C-001]. The missing uncertainty and fit expression are a minor gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The lengths agree in size with upper critical fields, though no uncertainty or fit form is given.

### E-02: Non-splitting zero-energy state

**Claim (verbatim).** "No detectable splitting of the zero-bias peak is observed; however, its intensity progressively diminished with increasing distance from the core center" (p. 5, Fig. 3b-d)

**Internal evidence.** Fig. 3c shows the zero feature within about ±1.5 nm in three panels; Fig. 3d at 0 T has none. It is one vortex at 1 T; spectra in 3b are strongly asymmetric.

**Literature.** Non-split peaks also occur in trivial superconductors, which the paper notes [C-014].

**Alternatives.** Affect interpretation (E-07), not the observation.

**Standard practice.** More vortices with line cuts (Fig. S6 missing).

**Strongest reading.** In the vortex shown, no splitting is resolved.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3b-d; C-014
- **Summary:** Line cuts in four directions and the zero-field control show an unsplit zero-bias feature in the example vortex.

### E-03: Half-integer-shifted level sequence

**Claim (verbatim).** "Within the vortex cores, we detect a non-splitting zero-energy bound state accompanied by a sequence of half-integer-shifted Caroli de Gennes Matricon (CdGM) states" (abstract; Fig. 3e, f)

**Internal evidence.** Fig. 3f shows one vortex of each class. A zero peak against a pair near ±0.1 meV is visible. The markers repeat along some 25 positions of each line cut and the right panel plots them with error bars, which is the authors' best reply; but neighbouring spectra are not independent, many markers for |E| ≥ 0.3 meV sit on shoulders hard to distinguish from noise, one level in the upper half of the right panel falls into two branches, and the spacing 0.1 meV is close to the scale of the curve ripples. No picking rule, definition of the error bars or further vortices are given; the two sequences are interleaved on one grid chosen from the same data.

**Literature.** Kong et al. report the two vortex classes and level ratios in FeTe0.55Se0.45 [C-015].

**Alternatives.** Hand-selected ripples; ordinary quantum-limit states displaced by position or asymmetry.

**Standard practice.** Objective peak fits on many vortices and a histogram of level ratios (P-24).

**Strongest reading.** One vortex shows a zero-bias peak and another a split low-energy pair.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract; Fig. 3e, f; C-015
- **Would settle it:** Blind multi-peak fits over a population of vortices.
- **Summary:** The lowest features differ between the two example vortices; higher levels rest on weak shoulders with no stated picking rule.

### E-04: Fermi energy of 3.8 meV

**Claim (verbatim).** "we estimate EF = 3.8 meV, which is consistent with the spectroscopic bump detected at 3.8 meV" (p. 5)

**Internal evidence.** 0.867²/0.2 = 3.76 meV recomputes. The bump is one unassigned feature; '10±23 meV' is compatible with almost any small value; a 44 K anomaly is converted at kT with a freely chosen factor.

**Literature.** ARPES gives Fermi velocities 1.3 to 2.8 eV Å and Fermi wavevectors 0.23 to 0.37 Å⁻¹ on the quasi-1D sheets [C-011], an energy scale of hundreds of meV. Δ²/E_F would then be a few µeV, below resolution. The isotropic-band formula may not apply to an open Fermi surface, but then it cannot yield E_F either.

**Alternatives.** The 0.2 meV spacing has another origin or belongs to a different, small pocket.

**Standard practice.** Independent E_F for the band concerned (P-14).

**Strongest reading.** If the side features are CdGM levels of a parabolic band, that band has E_F of a few meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-011
- **Would settle it:** Identification of the band carrying a meV-scale Fermi energy.
- **Summary:** It is two orders of magnitude below the quasi-1D band scale, and the supporting coincidences do not test it.

### E-05: Zero mode seen at several fields

**Check.** The peaks are small at 8 T and 6 T on structured backgrounds, but present; further line cuts are in the missing Fig. S6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3g shows zero-bias features at 2, 4, 6 and 8 T.

### E-06: Zero-mode fraction falls with field

**Claim (verbatim).** "the fraction of vortices hosting zero-mode decreases with increasing fields" (abstract; Fig. 3h)

**Internal evidence.** Fig. 3h is monotonic, 340 vortices in total. Per-field numbers and the zero-mode criterion are in the missing Table 1.

**Literature.** Not needed for the trend.

**Alternatives.** Lower detectability at high field as the gap fills could contribute; this bears on E-07.

**Standard practice.** Counts, errors and criterion in the paper (Minor).

**Strongest reading.** As reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: abstract; Fig. 3h
- **Summary:** The reported fraction falls from about 70 % to 5 %.

### E-07: Fraction trend as evidence for MZM

**Claim (verbatim).** "progressively decreases with increasing fields (Fig. 3(h)), serving as complementary evidence for the MZM" (p. 6)

**Internal evidence.** The model ties the zero mode to where the vortex sits between chains (p. 7), which gives no field dependence. At 8 T the lattice spacing is about 17 nm against ξ ≈ 3 nm, so tunneling splitting of order exp(−17/3) of Δ is a few µeV, below resolution.

**Literature.** The paper itself says hybridization alone does not justify the Majorana nature.

**Alternatives.** Gap filling and broadening (Fig. 2d) hiding small peaks; changed pinning positions.

**Standard practice.** A quantitative hybridization or pinning model, with detectability test.

**Defence.** The paper says hybridization "alone does not sufficiently justify" the Majorana nature (p. 5), but still counts the trend as complementary evidence (p. 6) and in the abstract, so the caveat is not carried through.

**Strongest reading.** Fewer resolvable zero peaks at high field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** A simulation of detectability and hybridization with the measured spacing and broadening.
- **Summary:** The paper's own model does not predict it, and hybridization at this vortex spacing should be weak.

### E-08: Spin polarization of zero-energy states

**Claim (verbatim).** "the zero-energy core states exhibit spin polarization when probed with a magnetic tip" (abstract; Fig. 3i, j)

**Internal evidence.** In Fig. 3i the stripe background and defects are also stronger at −1 T. Converting the rendered colours to values gives a median of about 1.4 nS at +1 T and 2.4 nS at −1 T, and a mean over the lowest three quarters of pixels of about 1.5 and 2.0 nS (approximate; colour-scale based). Vortices are at different places, so pairs are not the same state. The nonmagnetic-tip control gives two averages only. No set-point is stated.

**Literature.** The benchmark compares normalized spectra at the core and shows no dependence away from it [C-012].

**Alternatives.** Different tip-sample distance or tip state between field polarities; site-dependent intensity.

**Defence.** The nonmagnetic-tip control (difference 0.7 %, p. 6) argues against a change of the sample itself on field reversal. It does not exclude a different magnetic-tip height or state at the two polarities: a common offset of 0.5 nS would explain only part of the core difference, a common scale factor could explain all of it, and the paper states neither set-point nor normalization. Core-specific polarization is therefore undetermined.

**Standard practice.** Normalized spectra, background equal at both polarities, same pinned vortices (P-25).

**Strongest reading.** Zero-bias intensity in this magnetic-tip data set is higher at −1 T on and off vortices.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: abstract; Fig. 3i, j; C-012
- **Would settle it:** Normalized core and off-core spectra at ±1 T on the same pinned vortices, with set-points.
- **Summary:** The whole −1 T map is brighter, including regions without vortices, so the contrast is not isolated to the core states.

### E-09: Averaged difference of 14 %

**Claim (verbatim).** "Their averaged intensity difference is 14%, on the same order as the detected spin polarization of MZM in other systems" (p. 6, Fig. 3j)

**Internal evidence.** The averaged bars read about 8.4 and 9.9 nS, a difference of about 15 % of the larger or 18 % of the smaller; the individual pairs give a similar range (15 to 18 % of the means). No definition is given, so 14 % cannot be reproduced exactly; the axis starts at 5.3 nS.

**Literature.** Sun et al. report 14 % for an MZM [C-012]. Wang et al. find spin polarization for finite-energy YSR states and none for zero-energy states [C-013].

**Alternatives.** Coincidental agreement in size.

**Standard practice.** Definition and uncertainty.

**Strongest reading.** A difference of order 15 % between the averages.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3j; C-012, C-013
- **Would settle it:** The definition, per-vortex values and uncertainty.
- **Summary:** The bars give about 15 to 18 % with no stated definition, and one cited benchmark is not an MZM.

### E-10: Confirms expected MZM spin polarization

**Claim (verbatim).** "our reversing-field measurements with controlled magnetic and nonmagnetic tips confirm the expected spin polarization of the MZM" (p. 6)

**Internal evidence.** The model decouples two spin channels, each with its own Majorana (p. 7); a net contrast needs an extra field-induced component argued only in the supplement.

**Literature.** Spin-selective Andreev reflection is predicted for a single MZM polarized along the field [C-012]; trivial bound states can also be spin polarized [C-013].

**Alternatives.** Junction differences; trivial spin-split core states.

**Standard practice.** A prediction of sign and size.

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: p. 6; C-012, C-013
- **Would settle it:** A model prediction plus the controls of E-08.
- **Summary:** The contrast is not isolated, and the proposed two-channel model does not by itself expect net polarization.

### E-11: Coherent chain of evidence for MZM

**Claim (verbatim).** "together provide a coherent chain of evidence for MZM excitations in this superconductor" (p. 6; abstract)

**Internal evidence.** Unsplit peak: shown (E-02). Level shift: one vortex per class (E-03). Fraction trend: not diagnostic (E-07). Spin contrast: not isolated (E-08).

**Literature.** Unsplit zero-energy states occur in a trivial superconductor [C-014].

**Alternatives.** Quantum-limit core states, anisotropic trajectories, disorder states.

**Standard practice.** Quantitative tests that separate these (P-11).

**Strongest reading.** Some vortices show an unsplit zero-bias feature compatible with an MZM.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6; abstract; C-014
- **Would settle it:** Population statistics of level ratios and controlled spin contrast.
- **Summary:** Each link beyond the unsplit peak is weak, and an unsplit peak is not diagnostic.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-08, E-11
- Registry changes made in this phase: splits or merges, or none: none
