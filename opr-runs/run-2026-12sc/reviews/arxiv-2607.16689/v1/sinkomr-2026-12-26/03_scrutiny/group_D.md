# Group D: Calculated electronic structure and topology

### D-01: Orbital character

**Claim (verbatim).** "In both phases, the Ir-5d and Sc-4d orbitals dominate the DOS close to the Fermi level EF ." (Sec. 2.6)

**Internal evidence.** Fig. 6 shows Ir d dominant and Sc d next. Sc valence in Sec. 5 is 3d, not 4d; Si is labelled 3p in text and 4p in Fig. 6.

**Literature.** Ref. 51 finds Ir-5d dominant [C-001].

**Alternatives.** None.

**Standard practice.** Met. (P-12)

**Strongest reading.** As written with Sc-3d and Si-3p.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6, Sec. 5
- **Would settle it:** Correct the labels.
- **Summary:** Orbital labels are wrong.

### D-02: Flat band at EF in the cubic parent

**Claim (verbatim).** "Interestingly, one of these flat bands is located very close to the Fermi level (just 10 meV below EF ), resulting in a sharp DOS peak near EF , with a value of about 5.19 states/(eV f.u.)." (Sec. 2.6; Fig. 6c)

**Internal evidence.** Fig. 6c shows the peak at EF. The cubic phase is not the superconducting-temperature structure of ScIr2 per A-03.

**Literature.** Ref. 51 reports a flat band along Γ-L [C-001].

**Alternatives.** DFT energy accuracy is of order tens of meV.

**Standard practice.** Convergence test for the 10 meV value. (P-12)

**Strongest reading.** A calculated feature of the cubic cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** Shown by the calculation.

### D-03: Si raises the flat band by 300 meV

**Claim (verbatim).** "Upon substituting Ir by Si atoms, the flat bands along the Γ − L direction are shifted upwards by about 300 meV in ScIr1.82 Si0.18" (Sec. 2.6; Fig. 6e)

**Internal evidence.** Fig. 6e shows the band near +0.3 eV. How Si disorder was modelled is not stated (Figs. S3, S5 missing).

**Literature.** Ref. 51 used the virtual-crystal approximation and found the flat band moving toward EF with doping [C-001]; its sign convention of EF and composition differ.

**Alternatives.** Virtual-crystal or supercell choice.

**Standard practice.** State the doping method. (P-12)

**Strongest reading.** A result of the calculation as performed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 6e; C-001
- **Summary:** Visible in Fig. 6e; method unstated.

### D-04: Antisymmetric SOC of 260 meV

**Claim (verbatim).** "the estimated band splitting due to the antisymmetric SOC is about ESOC ≈ 260 meV at the L point. This gives ESOC /kB Tc ≈ 2000" (Sec. 3, p. 8)

**Internal evidence.** The same L-point splitting is 275 meV in the centrosymmetric cubic phase (p. 6), where antisymmetric SOC vanishes by symmetry. Also, L is a time-reversal-invariant momentum in R32 too, where Kramers degeneracy holds and antisymmetric SOC must vanish (textbook symmetry, not checked against a source). So 264 meV is the splitting between SOC-split bands, not the lifting of Kramers degeneracy by broken inversion, which in Fig. 6g is the much smaller separation of each pair. Arithmetic: 260/0.138=1.9×10³ is right for that number.

**Literature.** Antisymmetric SOC is defined by lack of inversion [C-004].

**Alternatives.** None.

**Standard practice.** Report the spin splitting at EF. (P-13)

**Strongest reading.** The antisymmetric splitting is not quantified; it is far below 260 meV as far as Fig. 6g shows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: p. 6 (275 vs 264 meV), Fig. 6c,g; C-004
- **Would settle it:** Give the k-resolved spin splitting of the Fermi-surface bands in R32.
- **Summary:** The quoted splitting exists with inversion symmetry too.

### D-05: Multiple bands corroborate multigap SC

**Claim (verbatim).** "up to three and two different electronic bands crossing the Fermi level were identified in the rhombohedral and cubic structures, respectively, thus strongly corroborating the observed multigap SC" (Sec. 2.6)

**Internal evidence.** Several bands allow, but do not require, distinct gaps; interband scattering can merge them, especially in the disordered doped sample.

**Literature.** —

**Alternatives.** Single effective gap.

**Standard practice.** Measured gap values. (P-5)

**Strongest reading.** Multiband electronic structure permits multigap behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Spectroscopy resolving two gaps.
- **Summary:** Band count is not evidence for distinct gaps.

### D-06: Reduced DOS explains lower Tc

**Claim (verbatim).** "As a consequence, each flat band in the cubic phase (see Figure 6c) splits into two bands along the Γ − L direction (Figure 6g), resulting in a significantly reduced DOS near EF , which explains the lower Tc values in the first SC dome." (Sec. 3, p. 7)

**Internal evidence.** Calculated DOS: cubic ScIr2 5.19, cubic doped 2.66, R32 ScIr2 2.65 states/eV f.u. (p. 6; Fig. 6). The doped sample (Tc 3.3 K) and the rhombohedral parent (1.6 K) have the same DOS. DOS therefore does not explain the Tc difference.

**Literature.** Ref. 51 relates Tc to γn [C-001].

**Alternatives.** Disorder, phonons, lattice instability.

**Standard practice.** Compare DOS with Tc across x. (P-5, P-6)

**Strongest reading.** The rhombohedral distortion lowers the calculated DOS of ScIr2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 6e,g
- **Would settle it:** Computed DOS and Tc at matched compositions and structures.
- **Summary:** The paper’s DOS values are equal for samples whose Tc differ twofold.

### D-07: Strong correlations on flat bands

**Claim (verbatim).** "In the ScIr2−x Si x family, electrons on the flat bands exhibit strong correlations and large effective masses." (Sec. 2.6)

**Internal evidence.** DFT-PBE shows no correlations. From the paper’s numbers, γ_band=2.359×2.65=6.3 mJ/mol-K² against 14.8 measured (λ≈1.4) and 2.66→6.3 against 16.6 (λ≈1.6), if γn and DOS share a mole definition (not stated). The split between electron-phonon and electronic enhancement is not determined (λ≈1.4 would be large for Tc=1.6 K, so an electronic part is possible but not shown).

**Literature.** Ref. 51 argues correlations from non-Fermi-liquid C/T in its doped sample [C-001], which the Debye-type subtraction here (β, δ only) does not include.

**Alternatives.** Electron-phonon mass enhancement.

**Standard practice.** Measured masses, Wilson or Kadowaki-Woods ratio. (P-5)

**Strongest reading.** Mass enhancement of order 2.5 over PBE, origin open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6, Sec. 5; C-001
- **Would settle it:** ARPES bandwidth or a quantified electron-phonon λ.
- **Summary:** Asserted; no measurement or calculation of correlations.

### D-08: X-point Dirac crossing approaches EF

**Claim (verbatim).** "Upon Si doping, such a band crossing shifts up to reach almost the Fermi level" (Sec. 2.6; Fig. 6e)

**Internal evidence.** −369 meV plus a shift of about 300 meV leaves about −70 meV; Fig. 6e is consistent.

**Literature.** —

**Alternatives.** Virtual-crystal assumption.

**Standard practice.** State the value. (P-12)

**Strongest reading.** Crossing moves to within roughly 0.1 eV of EF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 6c,e
- **Summary:** Consistent with the plotted bands.

### D-09: Weyl points from the Dirac point

**Claim (verbatim).** "the Dirac point splits into two Weyl points with topological charges C = ±1. Interestingly" (Sec. 2.6)

**Internal evidence.** Charges are assigned from symmetry tables; no Berry-flux calculation is shown, and the existence of R32 is untested (A-04). In R-3m there are no Weyl points.

**Literature.** Yu et al. allow charge-1 and charge-3 Weyl points in space group 155 [C-005].

**Alternatives.** R-3m.

**Standard practice.** Computed chirality. (P-12)

**Strongest reading.** Allowed if the structure is R32.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: p. 6; C-005
- **Would settle it:** Determine inversion symmetry and compute charges.
- **Summary:** Conditional on an untested space group and not computed.

### D-10: Arcs span the whole surface zone

**Claim (verbatim).** "The giant helicoid Fermi arcs that span the entire surface Brillouin zone are a clear hallmark of topological chiral crystals" (Sec. 2.6; Fig. 7b)

**Internal evidence.** Fig. 7b plots kx,ky within ±0.4 1/Å (taken to include 2π) and the bright contours lie within about ±0.25 1/Å. With a≈7.35 Å cubic [C-001], a_hex≈5.2 Å and the surface zone boundary is near 0.70–0.81 1/Å, so the plot does not reach the zone boundary. No arc is traced between projected Weyl points.

**Literature.** Ref. 51 lattice constant [C-001].

**Alternatives.** Trivial surface states.

**Standard practice.** Full-zone map with projected charges. (P-12, P-6)

**Strongest reading.** Surface-state contours near Γ̄ are calculated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: Fig. 7b; C-001
- **Would settle it:** Full-surface-zone calculation with the projected Weyl points marked.
- **Summary:** The plotted window covers only the central part of the zone.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07
- Registry changes made in this phase: none
