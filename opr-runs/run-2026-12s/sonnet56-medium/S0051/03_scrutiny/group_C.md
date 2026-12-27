# Group C

### C-01: Rashba term vanishes at a flat interface

**Claim (verbatim).** "For a bias current perpendicular to an ideally flat Nb-Pt interface the Rashba Hamiltonian, given by HR = αR (E × p) · σ, becomes zero because the inversion symmetry breaking field E and the electron momentum p become parallel." (p. 2-3)

**Internal evidence.** Fig. 2a draws E normal to the interface and the current along E. No calculation.

**Literature.** In the standard treatment the Rashba Hamiltonian is (αR/ħ)(z×p)·σ with z the interface normal and p the electron momentum, nonzero for every in-plane component [C-008]; Gor'kov and Rashba use a surface normal with two-dimensional momenta to obtain singlet-triplet mixing [C-007]. The momentum in H_R is that of each electron, not the net current: a bias shifts the Fermi surface slightly but electrons move in all directions.

**Alternatives.** Roughness may still change the effective coupling or relax selection rules for conversion; that is a different, untested statement.

**Standard practice.** P-11.

**Strongest reading.** The single product E×p vanishes for an electron moving exactly along the normal. The interfacial SOC itself does not vanish.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2-3; C-007, C-008
- **Would settle it:** Restate the role of roughness, or give a calculation showing how it changes the interfacial Rashba coupling and triplet conversion.
- **Summary:** Rashba SOC is present at an ideally flat interface: the field is the interface normal and conduction electrons have in-plane momenta.

### C-02: Roughness introduced SOC and canting

**Claim (verbatim).** "we deliberately introduced interfacial roughness to introduce finite Rashba spin-orbit coupling at the Nb/Pt interface and an out-of-plane component of magnetic moment at the Ni interface." (Abstract)

**Internal evidence.** Two deposition pressures, AFM of single Nb films and device SEM support that roughness differs. Nothing measures SOC; the magnetometry is in-plane only (A-05).

**Literature.** The premise that SOC is absent without roughness conflicts with the standard Rashba form (C-01) [C-008].

**Alternatives.** The pressure change also alters Nb microstructure and superconductivity (rough devices have broad transitions, Fig. S2), which could by itself change low-temperature transport.

**Standard practice.** P-12.

**Strongest reading.** Roughness was deliberately varied by deposition pressure.

The narrower statement stands, so the headline rule gives Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Figs. 2, 3; C-008
- **Would settle it:** Interface metrology, out-of-plane magnetometry, and an independent measure of interfacial SOC (e.g. spin-torque FMR) on both stacks.
- **Summary:** Rougher stacks were made, but neither added Rashba coupling nor an out-of-plane moment is measured, and flat interfaces already have Rashba SOC.

### C-03: Bergeret in-plane prediction

**Check.** [27] gives, for the transverse S/F(SO)/S junction, that with in-plane magnetization the long-range component needs αβ ≠ 0 (and hy ≠ hz), and none for purely perpendicular magnetization [C-002], as the paper summarizes. The same source says a lateral geometry with Rashba alone allows arbitrary orientation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The source states the long-range component needs both Rashba and Dresselhaus for in-plane magnetization in the transverse geometry, and vanishes for purely perpendicular.

### C-04: Satchell canted condition

**Check.** [28] adapts the Bergeret-Tokatly criterion to their Pt system and states it needs hx ≠ 0 and hy or z ≠ 0 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Satchell et al. apply the criterion to a Rashba metallic system and require both in-plane and out-of-plane exchange components.

### C-05: Why Satchell saw no triplets

**Check.** [28]'s conclusion names "the multi-domain magnetic state" and, alternatively, conversion "so poor that it falls below our experimental detection" [C-003]. The paper omits the second and attributes the first to micron-sized junctions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Quote both explanations.
- **Summary:** The source offers the multi-domain state and possibly very poor conversion efficiency; it does not give junction size as the reason.

### C-06: Spin moment set by current alone

**Claim (verbatim).** "In our device geometry the direction of the induced triplet spin magnetization in Pt does not depend on the magnetization direction of the ferromagnet, rather depends it on the direction of the applied bias current [34]." (p. 2)

**Internal evidence.** Fig. 4c draws parallel in-plane M_S in both Pt layers for +I. No derivation or measurement of M_S.

**Literature.** [18] treats a supercurrent flowing in the plane of a Rashba 2D contact: for Rashba coupling it gives only a uniform in-plane polarization perpendicular to the current, with no spin current; the out-of-plane accumulation at lateral edges (the spin-Hall analogue the paper invokes) arises for cubic Dresselhaus coupling, not Rashba [C-004]. The paper itself excludes Dresselhaus coupling in bulk Pt (p. 3). [34] asserts a current-set moment in vertical Nb/Pt/Nb junctions and infers it from diode behaviour and a small spin-valve signal; it does not derive the in-plane direction for this geometry [C-001].

**Alternatives.** Derivation (reviewer): with interface normal n and supercurrent density J, the lowest-order current-induced spin polarization allowed for Rashba coupling is proportional to n × J, and a spin-Hall accumulation at a surface of normal n from current J is likewise along J × n. For J parallel to n both vanish. Where J has an in-plane part (lead corners of the pillar), the two Pt layers face Nb on opposite sides (normals +z and -z), so the same in-plane J gives opposite moments, not the parallel ones of Fig. 4c. Random local normals from roughness average toward zero.

**Standard practice.** P-11. A tier-3 mechanism needs the symmetry worked out.

**Strongest reading.** Some current-induced spin polarization could exist where the current has in-plane components; its sign and size in these devices are unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; p. 2; C-001, C-004
- **Would settle it:** A geometry-specific calculation including both Pt layers and the real current path, or a measurement of the Pt spin polarization under bias.
- **Summary:** For current normal to flat interfaces symmetry gives no in-plane interfacial spin moment, and the two Pt layers have opposite normals; neither is addressed.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
