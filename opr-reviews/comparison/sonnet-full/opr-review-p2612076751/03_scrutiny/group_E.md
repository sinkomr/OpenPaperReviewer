# Phase 3: Group E, First-principles calculations

### E-01: Narrow-gap semiconductor from DFT

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization." (Abstract; Sec. IV, Figs. 6-8, Fig. S7)

**Internal evidence.** The abstract states the semiconductor result without the qualifiers in Sec. IV. (i) 'Narrow-gap semiconductor' is the MBJ non-magnetic result at the relaxed lattice (27 meV); the GGA result for the same structure is a zero-gap inverted system (Fig. S7a), and the ferromagnetic MBJ result has a 15 meV gap with partly inverted bands. A 1 % lattice change moves the gap from 27 meV to 250 meV. (ii) The relaxed, not measured, lattice parameter is used; no lattice parameter is reported for the crystals. (iii) Only non-magnetic and ferromagnetic configurations are computed; the sample is antiferromagnetic at 2 K and paramagnetic above, and 'magnetic polarization' is represented by full FM order of the Dy 4f moments with Ueff = 8 eV, whose choice is not tested over a range. How the Dy 4f shell is handled in the non-magnetic calculation is not stated. (iv) No Fermi surface, no field dependence and no transport quantity is computed.

**Literature.** [62] shows that the MBJ potential changes band inversion strength and order relative to LDA for half-Heusler compounds [C-013]; [16]'s abstract states that band inversion strength depends on the lattice parameter and atomic charges [C-002]. Both are consistent with a strongly functional- and lattice-dependent outcome.

**Alternatives.** Gap and topology are sensitive to functional, lattice parameter and 4f treatment; a gapless or inverted band structure (the GGA result) is as compatible with the transport as a narrow gap.

**Standard practice.** Card T-FIRST-PRINCIPLES-EVIDENCE items 3, 4, 5, 7 ask for a structure matching the sample, a range of U, magnetic configurations compared (including AFM), and a prediction that could disagree with the interpretation. The paper does the first only partly and not the others.

**Strongest reading.** Calculations at the relaxed lattice show a very small gap or a band touching depending on functional; valence-band structure near Gamma depends on the magnetization state and direction. 'Narrow-gap semiconductor' is not a robust conclusion about the crystals.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S7(a) vs Fig. 6(a); Sec. II.B (relaxed lattice, no measured lattice parameter); C-013; C-002
- **Would settle it:** An AFM calculation at the measured lattice parameter, with U varied and with both functionals, and a gap or band measurement on the crystals.

### E-02: MBJ gap 27 meV

**Check.** Fig. 6(a) shows a Gamma6 band just above Gamma8 with a gap of order tens of meV; 27 meV cannot be read from the figure. Convergence data are only the cutoff and k mesh (Sec. II.B); treatment of the 4f shell in the non-magnetic run is not stated (with Ueff = 8 eV for 4f in the FM runs). Accepted as the stated output of the calculation, not as a property of the crystal (E-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Trivial band order, LuPtSb

**Check.** Fig. 6(a): the red (s-type) Gamma6 is above the blue (p-type) Gamma8 at Gamma, i.e. trivial order, as stated. [16] is a 2010 paper, not 'recent'; its abstract covers LuPtSb among 28 compounds and says the compounds fall into nontrivial semimetals or metals and trivial insulators, but the classification of LuPtSb is not in the abstract, which is all I reached [C-002]; that part is unverified.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-002

### E-04: GGA zero gap, inversion

**Check.** Fig. S7(a): the red Gamma6 band lies below the blue Gamma8 at Gamma and the bands touch at E_F: a zero-gap inverted structure, as stated. GGA is known to underestimate gaps and overestimate inversion [C-013], so this is the expected GGA outcome; the paper presents both results and says the outcome depends on the functional.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Lattice-parameter sensitivity

**Check.** Fig. 6(b) shows Gamma6 about 0.2 eV above Gamma8 with an extended gap. A change from 27 meV to 250 meV for 1 % strain means the classification depends on a lattice parameter that was neither measured nor reported for the crystals (E-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: FM near the boundary

**Check.** Fig. 6(c) (FM, MBJGGA+U) is consistent with a very small gap and partly inverted bands. The 'closeness to the boundary' follows from the spread of results between functionals, lattice parameters and magnetic states (zero gap, 15 meV, 27 meV, 110 meV, 250 meV), which is all the calculation can say. It is stated as an appearance of the calculation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Band anisotropy explains transport anisotropy

**Claim (verbatim).** "A comparison of the valence-band structure for the [001], [011], and [111] directions [Figs. 7(b)-(d)] reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV, p. 9; Fig. 7)

**Internal evidence.** Fig. 7 shows ferromagnetic band structures within +-0.15 eV of E_F for three magnetization directions, differing in the valence band top near Gamma. This is the expected magnetic anisotropy of a spin-orbit-coupled band structure in a ferromagnetic state, and is not specific to any of the measurements. No Fermi surface, carrier velocity or conductivity tensor is calculated and none is compared to the measured AMR (cubic crystal, I along [010], B in a perpendicular plane). The AMR is measured in the AFM or paramagnetic state with B directions that move the moments.

**Literature.** None cited.

**Alternatives.** Orbital MR in a cubic crystal with anisotropic Fermi surfaces gives two- and four-fold terms without any field-induced reconstruction.

**Standard practice.** P-55: the calculation should predict something that could disagree with the data, for example the AMR harmonics or the Fermi surface cross-section under field.

**Strongest reading.** The calculation shows that the valence-band top near Gamma depends on the magnetization direction in the FM state; it does not connect to the measured AMR.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. IV last paragraph ('detailed description ... beyond the scope')
- **Would settle it:** A calculation of the Fermi surface and conductivity tensor for the relevant magnetic states and a comparison of the predicted AMR harmonics with C2 and C4.

### E-08: DOS consistent with optics

**Check.** Fig. 8 shows a semiconductor-like FM DOS with a broad peak 1.5 eV below E_F and Dy 4f states above the CBM. The 2.4 eV optical band (Fig. S6) is not compared to a computed interband conductivity, and the Drude response is not reproduced by a semiconductor DOS. 'Consistent' is a qualitative statement without a calculated sigma1.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; SM Fig. S6 (no computed sigma1)

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-06, E-07
- Registry changes made in this phase: none
