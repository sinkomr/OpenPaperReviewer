# Scrutiny, group D: Band interpretation

### D-01: Six Lorentzians assigned

**Claim (verbatim).** "We identify our 6 Lorentzians with interband transitions within the states of 3dz2 (L1 , L2 , L3 and L5 ) and 3dx2 −y2 (L4 and L6 ) orbitals of Ni." (Fig. 4 caption)

**Internal evidence.** No computed σ1, matrix elements or energy comparison. The arrows are drawn at chosen k points; an interband absorption integrates over all k.

**Literature.** [C-002] computes transition dipole moments for La3Ni2O7: the main in-plane peaks are dx2−y2 ↔ dz2 transitions, and O 2p → dz2 at higher energy, i.e. mixed-orbital, not within-orbital as assigned here.

**Alternatives.** Inter-orbital and O 2p charge-transfer transitions.

**Standard practice.** Compare with calculated in-plane σ1 (P-14).

**Strongest reading.** Interband transitions among Ni eg and O 2p states contribute in this range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Calculated ab-plane σ1 with dipole matrix elements for both structures.
- **Summary:** Arrows are placed by eye with no calculated conductivity or selection rules.

### D-02: Merging means antibonding degeneracy

**Claim (verbatim).** "L2 and L3 merge (see Fig. 3) meaning the splitting of the 3dz2 antibonding bands disappears within the high-symmetry crystal structure." (Fig. 4 caption)

**Internal evidence.** The text assigns L2, L3 to transitions 'from the occupied lower bonding branch to the two unoccupied antibonding bands', measured with E ∥ ab. Fig. 4 draws them on tilted-cell bands, which keep the mirror, and folded copies keep their parity.

**Derivation (this review).** Amam, Fmmm and I4/mmm keep the mirror z → −z through the inner apical O. Bonding dz2 (top + bottom) is even, antibonding (top − bottom) odd. The in-plane dipole is even, so ⟨odd|x,y|even⟩ = 0 at every k on the mirror-invariant planes (approximately elsewhere, given weak kz dispersion). The allowed bonding→antibonding dipole is z, i.e. c-axis.

**Literature.** [C-002] places the bonding→antibonding dz2 transitions in σzz and assigns the in-plane peaks to dx2−y2 ↔ dz2.

**Alternatives.** Parity mixing by disorder, or c-axis leakage through a tilted surface or high numerical aperture; neither is discussed. [C-002] attributes in-plane weight near 0.35 eV to near-Fermi-level excitations at finite kz promoted by octahedral rotations; that could change on tilt removal without being this transition.

**Standard practice.** Selection rules (P-14).

**Strongest reading.** Some in-plane interband weight near 0.4 eV changes with temperature; it is not identified as bonding→antibonding.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p.1 (Fmmm or I4/mmm), Fig. 4; C-002
- **Would settle it:** c-axis versus ab-plane polarized spectra; calculated matrix elements.
- **Summary:** The assigned transitions are bonding to antibonding, which in-plane light cannot drive by bilayer mirror symmetry.

### D-03: Bonding splitting grows

**Claim (verbatim).** "The position ω0 of L1 mode increases: the bonding bands get more split." (p.5)

**Internal evidence.** L1 is defined as a transition between 'the two bonding branches', with splitting that increases across the transition.

**Derivation (this review).** The primitive cells of Fmmm and I4/mmm hold one formula unit (2 Ni, one bilayer): one bonding and one antibonding dz2 band. Amam holds two formula units; its pairs are zone-folded copies that merge (unfold) when tilts vanish. A splitting between two bonding branches therefore cannot grow on entering the tilt-free phase, and a transition between folded partners loses its optical weight there, whereas L1 persists and more than doubles (Fig. S6(b): 4.7 → 11.8 meV).

**Alternatives.** L1 as dx2−y2 ↔ dz2 low-energy transitions or an incoherent Drude tail [C-002].

**Standard practice.** Unit-cell consistency (P-14).

**Strongest reading.** A low-energy (0.11–0.18 eV) absorption shifts up and grows on heating.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.1 (Fmmm or I4/mmm), Figs. 3(a), 4
- **Would settle it:** Unfolded calculation of σ1 for the tilted and tilt-free cells.
- **Summary:** A tilt-free cell has one bonding dz2 band, so there is no pair to split further.

### D-04: Reconstruction of 3dz2 states

**Claim (verbatim).** "These changes point to a reconstruction of the bilayer Ni 3dz2-derived electronic states" (Abstract)

**Internal evidence.** The only orbital-specific evidence is the L2/L3 merging (C-01) with the Fig. 4 assignment (D-01, D-02). Optical conductivity alone has no orbital selectivity.

**Literature.** Removal of tilts is expected on band-theory grounds to change dz2 states ([C-002], [C-006]); that is a prior expectation, not something these spectra identify.

**Alternatives.** Changes in dx2−y2 ↔ dz2 or O 2p transitions, thermal broadening, oxygen loss.

**Standard practice.** A calculated σ1(T or structure) reproducing the change (P-14).

**Strongest reading.** The optical interband response changes on heating through Tst.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 3, 4; C-002
- **Would settle it:** Calculated in-plane σ1 for Amam and tilt-free cells matching Δσ1, or polarized/orbital-sensitive spectroscopy (ARPES, RIXS) above Tst.
- **Summary:** Rests on an unresolved fit feature and an assignment that selection rules forbid.

### D-05: Contrast with pressure explained

**Claim (verbatim).** "This difference between high-pressure and high-temperature regimes could explain the strong deviation on the Drude response" (p.5)

**Internal evidence.** Hedged ('could'). It needs the bonding/antibonding scheme that fails in D-02 and D-03.

**Literature.** The pressure result (ωp 3450 → ~32,000 cm⁻¹) is in [C-001].

**Alternatives.** Different diamond-cell analysis (interface, fixed high-frequency response) or different volume and oxygen content.

**Strongest reading.** Temperature and pressure need not give the same band structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p.5; C-001
- **Would settle it:** DFT for the measured high-T lattice parameters.
- **Summary:** Builds on the band scheme of D-02/D-03; no calculation.

### D-06: Pressure contracts, heating expands

**Check.** Standard physics, introduced with 'may reflect'; consistent with the blueshift/redshift of phonons in [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5; C-001
- **Summary:** Volume effects of pressure and temperature are of opposite sign; hedged in the text.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
