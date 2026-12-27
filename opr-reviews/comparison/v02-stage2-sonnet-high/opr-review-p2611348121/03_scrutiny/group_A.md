# Group A: Device model and simulation set-up

Sources opened for this group: C-001 (Ye et al. 2024, ref. [15]), C-003 (Hung et al. 2022, ref. [18]), C-004 (Kepa et al. 2023, ref. [16]), C-005 (Sarabi et al. 2016, ref. [17]).

### A-01: the "exact device"

**Claim (verbatim).** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using selfconsistent Schrodinger-Poisson simulations." (p. 2)

**Internal evidence.** The stack in the text (8 nm well, 50 nm SiGe spacer, 2 nm Si cap, 15 nm ALD oxide) and Fig. 1a (0, 15, 17, 67, 75 nm) agree with each other and sum correctly. Fig. 2d gives the plan-view gate layout with the gate edges. The paper does not say how the gate layer topology is modelled, where the gate-edge positions come from, what the gate metal thickness is, or which gate voltages were used ("settings chosen for consistency with experiment").

**Literature.** Ref. [15] (C-001), supplement "Device fabrication": Device 1 has a 2 nm Si cap, a 15 nm ALD Al2O3 dielectric and "four (three) layers of overlapping aluminum gates"; "Between neighboring overlapping layers, a thin oxide layer is thermally formed". The main text of [15] gives the well as 8 nm and "approximately 50 nm beneath the surface". The stack therefore agrees. The overlapping multi-layer geometry and the thermal inter-gate oxide are not mentioned in the paper under review.

**Alternatives.** If the real overlapping gates and inter-gate oxides differ from the model, the lateral potential landscape at 6 to 10 nm depth changes, and the surviving cluster moves. Nothing in the paper rules this out.

**Standard practice.** A simulation presented as the "exact device" normally states the geometry source and shows its sensitivity (P-2, P-8). The stack is reproduced; the lateral geometry is not documented.

**Strongest reading.** The layer stack and plan-view gate layout of the device in [15] are reproduced in a self-consistent Schroedinger-Poisson model. That the model is "exact" in the sense that matters for nanometre localization is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1a, Fig. 2d; C-001
- **Would settle it:** a statement of the 3D gate model (layers, thicknesses, inter-gate oxide, source of gate edges) with a sensitivity test of the final cluster to edge shifts of a few nm
- **Summary:** The stack matches [15]; the gate-layer geometry behind the nanometre precision is not documented.

### A-02: point charge switching between two locations

**Check.** The sentence states a modelling assumption and draws the consequence. It is a stated assumption, an ordinary choice in this field, and the next sentence acknowledges that a real defect may not be a single moving charge. The effect of a fractional charge or a different charge arrangement is a limitation the paper states; it enters the dipole magnitude, which is quoted as a displacement of an elementary charge. See C-03 for that consequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clearly stated, conventional model assumption, with its limitation acknowledged.

### A-03: monopole treatment "consistent with" refs. [16, 17]

**Check.** Ref. [16] (C-004) models charge noise as point charges displaced by up to 1 nm at the oxide/semiconductor interface ("typical lenghtscales of isotropically distributed displacements of these charges, δr ≤ 1 nm"), and computes the resulting energy shift of the dot. Ref. [17] (C-005) describes a TLS as a charge in a double well and writes the tunnelling dipole as a distance between the wells ("2p/q"). Both treat a defect as a charge moving between two points, in line with the sentence. They are cited for the convention, not for any value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both cited works use a moving point charge; the citation fits the convention it is cited for (relevant sections read).

### A-04: the 1 to 10 Å range "consistent with what has been measured" [18]

**Claim (verbatim).** "the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]." (p. 2)

**Internal evidence.** A displacement d of an elementary charge e gives a dipole of d x e. The range is 1 to 10 eÅ, which is 4.8 to 48 D (1 eÅ = 4.80 D). The inferred 3 to 4 eÅ is 14 to 19 D.

**Literature.** Ref. [18] (C-003) measures dipole moments p_z, projected on the growth direction, of individual TLSs in alumina films in a resonator. Polycrystalline gamma-Al2O3: mean 2.6 D (0.54 eÅ), maximum 8.6 D. Amorphous AlOx: mean 4.6 +/- 0.5 D (0.96 eÅ), range "0.5 to 16 D", with about 10 % of TLSs above 8.6 D. So the measured range reaches about 3.3 eÅ; the searched range reaches three times higher, and the inferred 3 to 4 eÅ lies at or above the largest value measured in [18]. [18] measures a projection, so true dipoles can be larger, and its samples are films in superconducting resonators, not the ALD oxide of this device.

**Alternatives.** Not a causal claim. The relevant alternative is a defect with a smaller effective charge moving a longer distance, which gives the same dipole with different electrostatics (see C-04).

**Standard practice.** A search range is justified by measured values for the host material (P-26). The lower part of the range is; the upper part is not.

**Strongest reading.** Part of the searched range (up to about 3 eÅ) matches dipoles measured in alumina TLSs. The range 1 to 10 eÅ extends well beyond them, and the inferred dipole lies at the high end of what [18] reports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: p. 2, p. 4
- **Would settle it:** a statement of the measured dipole distribution for ALD alumina and where 3 to 4 eÅ falls in it, or a discussion of whether a multi-charge or larger-displacement defect is meant
- **Summary:** Only the lower part of 1 to 10 eÅ matches [18]; the inferred 3 to 4 eÅ sits at or above its maximum.

### A-05: excluded potential accounts for screening changes

**Check.** The excluded potential (potential at the charge with its self-potential removed) evaluated at both positions is a standard way to obtain the response of the TLF energy to a gate. The lever arm is a derivative with respect to gate voltage, so the (gate-independent) self-energy drops out and what remains is the change of the environmental potential with gate voltage, which is the intended quantity. The claim is a statement of what the method does; no test is shown (for example a comparison with a direct calculation of the total energy difference), but none is needed for a routine electrostatic step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard electrostatic step that does what the sentence says; no test shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (C-01, C-03)
- Registry changes made in this phase: none
