# Phase 3: Group E, Model and Raman

### E-01: Toy model from Onsager relations

**Claim (verbatim).** "we model the nonreciprocal transport within the framework of Onsager’s reciprocal relations (Toy model). The electrical conductivity tensor for a system with diffusive charge carriers in an external magnetic field B can be written [32] as:" (p. 11, Eqs. (1)–(3))

**Internal evidence.** Eq. (3) is written down by retaining symmetry-allowed terms; it is not derived from a transport calculation, and χ is a free parameter.

**Literature.** Ref. 32 is a study of voltage-controlled magnetic anisotropy in sputtered multilayers [C-010] and is not a source for Eq. (1). The relevant source, Rikken and Wyder on magnetoelectric anisotropy in diffusive transport, appears only in the SI list [C-012].

**Alternatives.** Not applicable.

**Standard practice.** Correct attribution.

**Strongest reading.** A phenomenological expression allowing a current-odd, field-linear resistance when a polar vector exists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11; C-010; C-012
- **Would settle it:** Cite the Rikken–Wyder form, and state that Eq. (3) is a symmetry expansion with free coefficients.
- **Summary:** The B×I form is a standard symmetry expansion; the cited source for it is about something else.

### E-02: Coefficient scales with spin polarization and Rashba strength

**Claim (verbatim).** "Microscopically, the coefficient χ is intrinsically tied to the surface-state parameters and scales as χ ∝ Ps ⋅ αR" (p. 11)

**Internal evidence.** Neither Ps nor αR is defined numerically or extracted from DFT or ARPES, and χ itself is never reported.

**Literature.** None cited.

**Alternatives.** χ depends also on Fermi velocity, band filling, lifetime and the share of current in the surface channel.

**Standard practice.** Derivation or citation.

**Strongest reading.** Spin–orbit coupling is needed for the proposed mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** A Boltzmann calculation for the DFT surface bands giving χ with units, compared with experiment.
- **Summary:** The scaling is asserted with no derivation, calculation or data.

### E-03: Quantitative agreement of the toy model

**Claim (verbatim).** "Moreover, the toy model quantitatively captures the nonreciprocal resistance term, which is in excellent agreement with the measured direction-dependent magnetoresistance." (Conclusion, p. 17; abstract)

**Internal evidence.** Fig. 2f shows smooth curves with no stated α, χ, I or units, and no data on the same axes. At ±10 T they read about 3.5 and 2.5 %. More basically, Figs. 2d,e are labelled H ⊥ ab, B along c. The polar vector of a (001) surface is along c. Then B × I is perpendicular to B, hence to p, and χ p·(B×I) = 0: the model predicts no splitting. The text on p. 10 says instead the field was swept “perpendicular to the c-axis”; if so, the figure labels are wrong and the direction of B relative to I is not given. The term is B-linear by construction, so a resemblance in shape tests nothing.

**Literature.** The same vector form is the subject of Rikken and Wyder [C-012].

**Alternatives.** Lower surface symmetry could allow a B_z term; the paper’s model does not contain one.

**Standard practice.** Fit with parameters (P-2, P-5).

**Reply from the paper.** p. 10 puts the field perpendicular to the c-axis, and p. 15 and Fig. 3a describe an in-plane field normal to the current. In that geometry p·(B×I) is non-zero, and Eq. (3) permits a term odd in B and I with the sin θ form of Fig. 3e. This answers the geometry objection only if the labels of Figs. 2d,e are wrong, and it does not give quantitative agreement.

**Strongest reading.** With an in-plane field normal to the current, Eq. (3) permits a field-odd, current-odd term of the kind seen in Fig. 3e, and its curves resemble Fig. 2e by eye. No quantitative agreement is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); paper: Fig. 2e; paper: Fig. 2f; paper: Fig. 2 caption; paper: p. 10; paper: Fig. 3e
- **Would settle it:** A fit of Eq. (3) to the data with α and χ, their units and uncertainties, in a geometry where p·(B×I) is non-zero.
- **Summary:** Only a qualitative resemblance holds: no fit is given, and in the geometry labelled on Fig. 2e Eq. (3) predicts no term.

### E-04: Anisotropic Raman modes

**Check.** Polar plots of Fig. S7d–i show two-lobed and four-lobed angular dependences in XX and XY, as Raman tensors of an orthorhombic crystal allow. The SI text refers to these panels as Fig. S6, and no crystal-axis orientation or tensor assignment is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Polar plots show the stated angular symmetries.

### E-05: Phonons establish symmetry-dependent resistance

**Claim (verbatim).** "the Raman spectroscopy uncovers two-fold and four-fold phonon symmetries drag of highly anisotropic phonons, which establishes symmetry-dependent resistance." (Abstract; p. 14)

**Internal evidence.** The Raman data are at room temperature on bulk crystals; transport is on a 22 nm flake, mostly at 2–5 K, with current along one direction only. No phonon drag, scattering rate or resistance anisotropy between axes is measured. Below 5 K optical phonons of 137–166 cm⁻¹ (about 200–240 K) are not thermally populated, so they cannot be a source of scattering there.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A transport measurement of the anisotropy (P-7).

**Strongest reading.** The lattice is anisotropic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7; paper: p. 14
- **Would settle it:** Resistance along two crystal axes, with a scattering analysis involving the measured modes.
- **Summary:** Room-temperature Raman on bulk crystals is not connected to any resistance measurement.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
