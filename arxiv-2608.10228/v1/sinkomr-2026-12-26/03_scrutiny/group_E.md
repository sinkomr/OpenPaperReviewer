# Group E: Magnetic excitations

### E-01: No incommensurate fluctuations

**Check.** Scheie et al. report no resolved incommensurate peaks and a gap near 32 meV in Sr2.5Ca11.5 (preprint read) [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** The source reports this.

### E-02: RIXS suppression

**Check.** The preprint of Ref. [13] states this and attributes it to enhanced pairing [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The source reports this.

### E-03: Pairing interpretation

**Check.** Both sources use single-band Hubbard ladders with a nearest-neighbour attraction [C-007], [C-008]; Scheie et al. add that three-band models also show incommensurate peaks when doped.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-008
- **Summary:** Accurate summary of the sources.

### E-04: Holes decoupled from spins

**Claim (verbatim).** "If holes predominantly occupy π-bonded O(2) 2pz orbitals, they are effectively decoupled from the S = 1/2 Cu spins that govern the magnetic excitations." (p. 14)

**Internal evidence.** Direct Cu 3d-O 2p_c hopping on the rung vanishes by symmetry. A p_c orbital still hops to leg oxygens about 45° away (as in D-07), which bond to Cu, and couples by exchange. No calculation is given. The spin excitations of a ladder with a removed or added carrier are not computed.

**Literature.** Scheie et al. explain the same data by localized pairs [C-007].

**Alternatives.** Pair localization; impurity pinning.

**Standard practice.** A multi-orbital calculation of S(q,ω) with this occupancy.

**Reply open to the authors.** The sentence is conditional ('If holes predominantly occupy …'). The review judges the consequent: decoupling would not follow from that occupancy without a calculation.

**Strongest reading.** Direct hybridization with the two rung Cu is forbidden.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-007
- **Would settle it:** DMRG or cluster calculation including O(2) p_c.
- **Summary:** Vanishing rung t_pd does not show decoupling, and no spectrum is computed.

### E-05: Splitting magnon branch

**Claim (verbatim).** "High-energy INS [12] shows a single dispersive magnon branch near the zone center that splits into two as |LL − 1/2| grows" (p. 14, Fig. 5b)

**Internal evidence.** In Fig. 5b the intensity at 200-320 meV is broad; two separate branches are not evident, and the red model lines guide the eye.

**Literature.** The preprint of Ref. [12] describes a triplon dispersion for q⊥ = π that broadens with energy and has a kink, fits a single dispersion, and reports no splitting [C-007]. The published version was not opened.

**Alternatives.** One-triplon mode plus broadening; the two-triplon channel leaking into H = 0.5.

**Standard practice.** Constant-Q cuts showing two maxima.

**Strongest reading.** Broad high-energy spectral weight along (0.5,0,L).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-007
- **Would settle it:** Constant-wavevector cuts with error bars.
- **Summary:** Neither the figure nor the preprint of the source shows two resolved branches.

### E-06: Low weight between branches

**Claim (verbatim).** "the spectrum remains sharply bifurcated, indicating that the ladder samples two discrete magnetic environments rather than a continuum of exchange values." (p. 14-15)

**Internal evidence.** No cut or intensity ratio is given. The map has 200-320 meV intensity without an evident empty gap between the two model curves.

**Literature.** Single-band calculations of the undoped ladder already give structured high-energy spectra [C-007].

**Alternatives.** Rung parity and multi-triplon continua.

**Standard practice.** Quantified cuts.

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 5b; C-007
- **Would settle it:** Energy cuts at fixed L_L with fits.
- **Summary:** No measurement of the claimed intensity minimum is shown.

### E-07: Binary model reproduces dispersion

**Claim (verbatim).** "A binary Jdiag —equal to its normal value on hole-free plaquettes and ≈ 0 on hole-bearing ones—reproduces the measured two-branch dispersion, including the zone-boundary energies and the merging at LL = 1/2" (p. 15, Fig. 5b)

**Internal evidence.** Both calculated curves reach zero energy at L_L = 0.5, while the paper reports a robust spin gap. No J values or signs are given.

**Literature.** The undoped two-leg ladder is a gapped rung-singlet system with J_leg = 186, J_rung = 124, J_cyc = 31 meV and gap 26.4 meV [C-014]; a magnon calculation about an ordered state is not its theory. Ref. [46] computes four-spin cyclic exchange, not a binary diagonal bond [C-016].

**Alternatives.** Curves with free J values can be drawn through broad intensity.

**Standard practice.** State parameters and method; reproduce the gap and the rung-parity channels (P-18).

**Strongest reading.** With unstated parameters, two curves can be placed across the broad high-energy intensity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: Fig. 5b, p. 13; C-014; C-016
- **Would settle it:** A gapped calculation with stated parameters fitted to cuts.
- **Summary:** The model is gapless, its parameters are not given, and the two branches are not resolved.

### E-08: Insensitive to hole density

**Claim (verbatim).** "The hole density sets only the relative weight of the two branches, not their positions, so the result is insensitive to its precise value" (p. 15)

**Internal evidence.** No calculation at different densities is shown in the main text; page 15 refers to the SI for the supercell model and fit, which was not supplied.

**Literature.** In exchange-coupled magnets, excitations whose wavelength exceeds the defect spacing average over the modulation; a periodic modulation produces folded bands whose positions depend on its period.

**Alternatives.** Positions would be density independent only for excitations localized within one type of segment.

**Standard practice.** Show two densities.

**Strongest reading.** Holds at most for short-wavelength modes, or by construction if the two curves are two uniform ladders weighted by density. Which was done cannot be told without the SI.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 15
- **Would settle it:** Supercell spectra at several hole densities.
- **Summary:** The supporting supercell model is in the missing supplement; in general branch positions can depend on the fraction of modified bonds.

### E-09: Corroborating magnetic evidence

**Claim (verbatim).** "this qualitative agreement provides corroborating magnetic evidence for the orbital-selective hole localization independently inferred from RSXS and the anomalous phonon mode." (p. 15)

**Internal evidence.** J_diag → 0 on hole-bearing plaquettes is the hypothesis put in, not derived. The paper itself calls the model a heuristic illustration.

**Literature.** Scheie et al. model the same data with pairs and no O(2) orbital [C-007].

**Alternatives.** Any model that gives two bond types would do as well.

**Standard practice.** A test that could fail for a different orbital.

**Strongest reading.** The data do not rule the idea out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: p. 15; C-007
- **Would settle it:** A prediction that differs between O(2) p_z and other hole positions.
- **Summary:** An assumed exchange pattern drawn over broad data does not test the orbital.

### E-10: Explains magnetic anomalies

**Claim (verbatim).** "explains the absence of incommensurate magnetic fluctuations and anomalous magnon splitting." (abstract)

**Internal evidence.** No calculation of the low-energy response or its commensurability is shown; the splitting model is heuristic (E-07).

**Literature.** The magnetic data are from Ref. [12], which explains them by localized pairs [C-007].

**Alternatives.** Pair localization.

**Standard practice.** Calculated S(q,ω) compared with data.

**Strongest reading.** The orbital proposal is one qualitative idea that would need such a calculation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04, E-07
- **Basis:** paper: abstract, p. 13-15; C-007
- **Would settle it:** S(q,ω) with O(2) p_z holes versus the data.
- **Summary:** Neither effect is calculated in a model that respects the ladder ground state.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-09, E-10
- Registry changes made in this phase: none
