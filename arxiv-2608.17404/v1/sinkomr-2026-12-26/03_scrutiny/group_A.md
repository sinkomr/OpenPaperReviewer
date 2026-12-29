# Phase 3: Group A, Devices, methods and scales

### A-01: Geometry optimises proximity effect

**Claim (verbatim).** "This geometry optimises the proximity effect on the TI surface" (Abstract)

**Internal evidence.** No comparison with another junction geometry is shown; no induced gap, transparency or IcRN value is given for these devices.

**Literature.** The earlier preprint by the same group reports a transparency of about 0.76 and calls side contact a working route; it makes no optimisation comparison [C-002].

**Alternatives.** Side contacting may be one good geometry among several.

**Standard practice.** An optimisation claim needs a comparison or a figure of merit (P-3).

**Strongest reading.** Side-contacted TI nanowires carry a sizeable supercurrent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-002
- **Would settle it:** A figure of merit (induced gap, IcRN) against another contact geometry.
- **Summary:** No comparison supports 'optimises'; the narrower 'gives a working proximity effect' is what is shown.

### A-02: Global and local probing in one device

**Claim (verbatim).** "enables simultaneous probing of global superconducting properties — via the critical current through the nano-SQUID — alongside the local states at the ends of the nano-SQUID via tunnel junctions" (Abstract; p.3)

**Internal evidence.** Figs. 3 and S2 show Ic(Bx) and tunnel spectra at two ends of the same devices B and C; device A has one tunnel probe. 'Simultaneous' means the same device; whether Ic and spectra were taken at the same gate voltage and cooldown is not stated (VG is absent for Fig. 3).

**Literature.** No outside source needed.

**Alternatives.** None relevant.

**Standard practice.** Gate voltage of the Fig. 3 data should be stated (P-7).

**Strongest reading.** Both kinds of probe work on the same devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, S2
- **Summary:** Ic and end spectroscopy are shown on the same devices.

### A-03: Surface-dominated supercurrent

**Claim (verbatim).** "This h/2e periodicity and the almost complete revival of Ic for an integer flux quantum demonstrate that the surface state is dominant such that there is a negligible bulk contribution to the supercurrent [21]." (p.2-3)

**Internal evidence.** Device A: Ic is about 3.1 µA at zero field and 2.7 µA at one flux quantum (Fig. 1e), minima about 0.9 µA. Revival is near 90 %.

**Literature.** [21] shows the same period and, in one device at VG ≈ -20 V, Ic vanishing at the minima, which it takes as the test for no bulk channel [C-002].

**Alternatives.** A bulk channel would add flux-insensitive current; the finite minima here can also come from unequal top and bottom junctions. Revival and period alone do not separate these.

**Standard practice.** Vanishing minima at balanced gate is the sharper test (P-4); shown in [21], not for device A.

**Strongest reading.** Supercurrent is mostly carried by two paths enclosing the cross-section.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-002
- **Would settle it:** Ic(Bx) at the gate voltage that balances the two surfaces, for devices A to C.
- **Summary:** Surface dominance is plausible; 'negligible bulk' rests on [21], not on the two observations named.

### A-04: Device B cross-section

**Claim (verbatim).** "the device in Fig. 3a (device B), which has an approximately 70% larger cross-section than the device in Fig. 1" (p.4)

**Internal evidence.** Table S1: A 21×70 nm², B 36×70 nm²; ratio 1.71. The field periods differ by 2.31 T/1.00 T = 2.3, so the flux-enclosing areas (about 900 and 2070 nm²) differ by more than the geometric ones; a surface-state depth of 2 to 3.5 nm would explain it.

**Literature.** [21] uses about 2.5 nm depth [C-002].

**Alternatives.** None for the geometric ratio.

**Standard practice.** The effective areas should be stated.

**Strongest reading.** Geometric cross-section is 71 % larger.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Geometric ratio is 1.71.

### A-05: Tunnel-contact resistance

**Claim (verbatim).** "The resulting tunnel contacts typically exhibit resistances exceeding 100 kΩ, ensuring that electron tunneling dominates the transport." (Methods, p.5)

**Internal evidence.** h/e² = 25.8 kΩ. High-bias conductance in the deposited data [C-003] gives: device A 18 to 37 kΩ (Figs. 1f, S1c); device B TJ1 about 65 kΩ (Figs. 3b, 4a), TJ2 150 to 250 kΩ; device C TJ1 16 to 17 kΩ, TJ2 35 to 38 kΩ. Colour scales show the same: up to 2 e²/h in Figs. S1 to S3. Only one of five junctions exceeds 100 kΩ. Any series line resistance left in would make the true junction resistance lower still.

**Literature.** Not needed.

**Alternatives.** A different definition of contact resistance is not offered.

**Standard practice.** Tunnelling spectroscopy is normally read as local density of states only when G is well below e²/h (P-9, unverified judgement). That rule is for a single channel: a contact on a nanowire can carry several, so total G does not by itself fix the transparency of each.

**Strongest reading.** One junction (device B, TJ2) is in the stated range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 3b, 3c, S1, S2, S3; C-003
- **Would settle it:** Table of normal-state resistance for all five junctions, and a transparency estimate for each.
- **Summary:** Four of five junctions are 16 to 65 kΩ, not above 100 kΩ; the reported spectral features do not depend on the stated value.

### A-06: MBS localisation length

**Claim (verbatim).** "we estimate the experimental localisation length of the MBSs to be a few 100 nm, which is shorter than the 1.3 − 2.5µm length of our devices" (p.5)

**Internal evidence.** Neither gap nor velocity is stated. The boundary modes are protected by the topological gap, which the spectra do not resolve: states lie down to near zero bias and there is no hard gap.

**Literature.** [21] uses vF = 5.5×10⁵ m/s [C-002], so ħvF ≈ 362 meV·nm and ξ = ħvF/Δ gives 0.40 µm for Δ = 0.9 meV (the induced gap scale), 1.2 µm for 0.3 meV and 3.6 µm for 0.1 meV. The abstract of [3] does not give a velocity [C-004].

**Alternatives.** End modes may overlap, or not exist.

**Standard practice.** State Δ and vF and take Δ from the gap that protects the end mode (P-2).

**Strongest reading.** If the protecting gap equals the full induced gap (about 0.9 meV in [C-002]), ξ is about 0.4 µm, a few 100 nm, shorter than the devices. The paper names these inputs ("induced superconducting gap", "typical Fermi velocity") without giving values. Its conclusion that a bulk transition does not guarantee isolated boundary modes (p.5) holds also if ξ is longer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-002; C-004
- **Would settle it:** A measured or computed topological gap at the gate voltages used, and ξ from it.
- **Summary:** Holds only for a gap near the full induced gap; none is shown.

### A-07: Data deposit

**Claim (verbatim).** "the data that support the findings of this study are available at the online depository zenodo with the identifier 10.5281/zenodo.21988906" (Data availability, p.7)

**Internal evidence.** The record was opened in this run: it resolves to 10.5281/zenodo.21988907 and holds CSV files for the figure panels and simulation code [C-003]. Experimental raw files and the circuit-correction code are not in it.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Meets P-1 for plotted data.

**Strongest reading.** Figure data are public.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Figure data and simulation code are deposited.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: splits or merges, or none: none
