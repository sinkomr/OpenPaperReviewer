# Group D: Calculations and topology

### D-01: pz stays above dxz at Γ and crosses along Γ–Z

**Claim (verbatim).** "even at the FeTe limit, the pz -derived band remains above the dxz -derived band at Γ and crosses it along Γ–Z" (p. 4)

**Internal evidence.** Fig. 4d shows the odd-parity branch starting near +0.105 eV at Γ, above the dxz branch at +0.055 eV, with an avoided crossing near +0.06 eV. Functional, lattice constants, Te height, SOC and correlation treatment are in Supplementary Note 5, not available.

**Literature.** The inversion in iron chalcogenides depends sensitively on chalcogen height and correlations [C-005]. Calculations with correlations differ: for Fe(Se,Te), topology is lost on Te enrichment through orbital-selective Mott behaviour [C-005], [C-004]; an eDMFT study of stoichiometric FeTe finds an inversion (with the xy− band) and a surface state [C-001].

**Alternatives.** A different Te height, functional or correlation correction may reorder the bands.

**Standard practice.** State structure and method, test sensitivity (P-17).

**Strongest reading.** The paper's calculation, as plotted, gives this ordering. Whether it holds for the real material depends on inputs not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** The plotted bands show the stated ordering; inputs are in a missing supplement.

### D-02: nontrivial Z2

**Claim (verbatim).** "yielding nontrivial Z2 topology" (abstract)

**Internal evidence.** Table I: 5 odd pairs at Γ, 6 at the other seven TRIMs. Product of parities: (−1)^5 × [(−1)^6]^7 = −1, so ν0 = 1 [C-016]. The arithmetic is right. The index is meaningful only if bands 24 and 25/26 are separated at every k, which is not shown. The states "up to band index 24" lie partly above EF in Fig. 4d, so "occupied" means filling by band index.

**Literature.** Parity criterion [C-016]; dependence on correlations and height [C-005]; experimental reports of loss of the surface state near the FeTe limit in FeTe1−xSex crystals [C-004] and films [C-006] against a surface state in FeTe [C-001], [C-003]. The eDMFT study of [C-001] notes that the three-dimensional bulk Z2 is not well defined for its gapless correlated bands; the claim here is about the paper's DFT.

**Alternatives.** Trivial ordering under strong correlation [C-004], [C-006].

**Standard practice.** P-17, P-2.

**Strongest reading.** DFT as performed gives Z2 = 1 for the chosen band filling. This is a statement about the calculation; it is what the abstract sentence says ("First-principles calculations identify…").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-016
- **Summary:** The parity table gives Z2 = 1; calculation details were not available.

### D-03: calculated surface spectral function shows a Dirac state

**Claim (verbatim).** "the calculated surface spectral function in Fig. 4(e) reveals a Dirac surface state at the surface Brillouin-zone center" (pp. 4–5)

**Internal evidence.** Fig. 4e has an energy axis labelled only "t", "0", "−t", with no unit. It shows one smooth continuum above and one below, separated at Γ̄ by about 1 t around its zero, and a straight-line cone. The bulk bands of Fig. 4d, projected onto Γ̄ (kz between Γ and Z), fill the range from below −0.5 eV to about +0.43 eV apart from a window of order 10 meV at the avoided crossing near +0.06 eV. The other bands seen between M and Γ do not appear in 4e. The panel cannot be matched to 4d as drawn.

**Authors' reply considered.** Z2 = 1 implies a surface state (p. 4, Table I), and 4e could be a close-up of the roughly 10 meV spin-orbit gap, with t of that order and a shifted zero. The paper states neither a unit, a zero nor such a window (p. 5 caption), so a reader cannot tell this from an illustrative model.

**Literature.** A slab calculation for stoichiometric FeTe in other work shows a surface state inside a multiband spectrum, with energies in eV [C-001].

**Alternatives.** 4e may be a low-energy effective or tight-binding model with hopping t, intended as an illustration, or a narrow window on the gap; the text calls it the calculated surface spectral function and points to the DFT note.

**Standard practice.** Surface Green function from the DFT Wannier Hamiltonian, plotted in eV against EF (P-12, P-17).

**Strongest reading.** Parity Z2 = 1 implies a surface state should exist in the inverted gap; Fig. 4e cannot be checked to show that for the calculated FeTe band structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** The (001) surface spectral function computed from the same Hamiltonian as Fig. 4d, in eV, with the model or method stated.
- **Summary:** A unitless panel that cannot be matched to the bulk bands of Fig. 4d.

### D-04: surface state consistent with experiment

**Claim (verbatim).** "a Dirac surface state consistent with experiment" (abstract)

**Internal evidence.** The only common features are a cone at Γ. Fig. 4e has no energy unit, so neither velocity nor Dirac-point energy can be compared. The DFT inversion sits near +0.06 eV (Fig. 4d); the observed crossing guides sit near −12 meV (Fig. 4c). A shift or renormalization of about 70 meV would be needed and none is stated. The α top is above EF in DFT and below EF in experiment.

**Literature.** Another study of FeTe shifted its calculated bands by 74 meV to match the measured Dirac point, and said so [C-001].

**Alternatives.** Agreement in the existence of a Γ-centred linear feature could be coincidental.

**Authors' reply considered.** Shifts of tens of meV between DFT and ARPES are ordinary in these materials, and both show a Γ-centred cone. That supports a qualitative correspondence, which is the narrower form kept here; the paper states no shift and overlays nothing.

**Standard practice.** Overlay theory and data in the same units with the shift and renormalization stated (P-17).

**Strongest reading.** The parity analysis predicts a surface state at Γ̄, and a candidate feature is observed at Γ: a qualitative correspondence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, C-02
- **Basis:** paper: Fig. 4c–e; C-001
- **Would settle it:** An overlay of the computed surface state on the ARPES cut with stated energy shift and renormalization.
- **Summary:** No quantitative comparison is possible, and the energies differ by an unstated shift.

### D-05: previous calculations on Te content

**Claim (verbatim).** "Previous calculations have suggested that increasing Te content enhances the interlayer overlap of chalcogen pz orbitals, imparting strong kz dispersion to the oddparity pz -derived band" (p. 4)

**Check.** [C-007] attributes enhanced three-dimensionality and the inversion to Te substitution, and [C-004] describes interlayer pz overlap making the odd band dispersive. The sentence as quoted is supported. The next sentence, that this eliminates inversion near FeTe, is supported by [C-004] and not by [C-007], which studied x = 0.5 and reports that Te induces the topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007, C-004
- **Summary:** Supported by the cited works; [3] does not carry the FeTe-limit part.

### D-06: DMFT says pz lies below dxz near FeTe

**Claim (verbatim).** "Dynamical mean-field theory calculations therefore suggest that, near the FeTe limit, the pz -dominated band lies entirely below the dxz band along Γ–Z" (p. 1)

**Check.** [C-005] finds that near the orbital-selective Mott regime the topology becomes trivial because the odd and even bands merge into flat, incoherent bands at the chemical potential; it also argues the odd band is mainly Fe dxy. It supports loss of topology, not the stated picture of a pz band lying entirely below dxz. That ordering is found by the eDMFT of [C-001] for as-grown, interstitial-rich FeTe, which is not the work cited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-001
- **Would settle it:** A passage in [6] or another source giving this ordering.
- **Summary:** The source gives triviality by a different mechanism.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
