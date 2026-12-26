# Group A

### A-01: equal field sharing

**Claim (verbatim).** "We develop a three-dimensional transmon architecture using electroplated indium in which the qubit electric field is shared nearly equally between two bump-bonded substrates" (Abstract)

**Internal evidence.** Table II gives 49.3 % in each substrate. The simulated cross section (Fig. 8c) is mirror symmetric, so equality is built in; the 98.6 % total is the computed content. The simulated geometry (gap 42 um) is not the fabricated one (300 um); see E-01.

**Literature.** Participation analysis as in Wang et al. [C-005].

**Alternatives.** The real device is not exactly symmetric: the bottom chip has readout coupling, the top chip the junction and Al patches. These are small perturbations of the island-to-ground capacitance (not quantified).

**Standard practice.** P-10: the simulated geometry should be the device.

**Strongest reading.** With identical metal patterns on two identical substrates 10 um apart, the substrate energy is shared equally. This holds for either gap size.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(d), Table II
- **Summary:** Mirror-symmetric design and simulation give equal energy in the two substrates.

### A-02: low participation at the bump

**Claim (verbatim).** "while maintaining low participation at the indium-bump interface" (Abstract)

**Internal evidence.** The bump sits inside two facing islands at the same potential, so the region between them is nearly field free. Fig. 8(e) shows the field there orders of magnitude below that at the island edge. In the fabricated device the bump corner is about 130 - 57 = 73 um from the island edge, against a 10 um gap, so screening is stronger still. Table II lists no bump-surface participation, although App. D says a layer was assigned to it.

**Literature.** Not needed beyond electrostatics.

**Alternatives.** Series resistance in the bump carries current and is not measured by electric-field participation; see E-04 and C-05.

**Standard practice.** P-10: the bump-surface participation should be quoted.

**Strongest reading.** The electric-field (dielectric) participation of the bump surface is very small.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(e); Fig. 1(a)
- **Summary:** Electrostatics and the simulated field show the buried bump surface sees very little field, though no number is tabulated.

### A-03: suited to hybrid qubits

**Claim (verbatim).** "The resulting geometry is well suited for future hybrid qubits, enabling the integration of distinct material platforms while minimizing sensitivity to bump-interface loss" (Abstract)

**Internal evidence.** Only Si/Si devices are made, as Sec. II states. Table II puts 49.3 % of the field energy in the top substrate. A lossy top material then limits Q to about 1/(0.493 tan d_top): keeping Q near 1e6 requires tan d_top below about 2e-6 (calculation). The paper shows no design in which the split is changed, although Sec. IV says the architecture allows it to be engineered.

**Literature.** No source is cited for a tolerable loss of the hybrid substrate.

**Alternatives.** An asymmetric design, with a narrow gap to ground on the qubit chip, would put less energy in the second substrate; the symmetric choice is not the one that minimises exposure to it.

**Standard practice.** P-5: a suitability claim normally includes the material it is for, or a loss budget.

**Strongest reading.** The design keeps electric field away from the bump surface and offers a symmetric Si/Si starting point; its suitability for lossy materials is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; Sec. II ('we will in this work focus on silicon substrates only')
- **Would settle it:** A flip-transmon with a semiconductor top chip, or a simulation with its measured loss tangent, compared with an asymmetric design.
- **Summary:** The geometry keeps fields off the bump, but puts about half the field energy in the second substrate and no second material was tested.

### A-04: square-bump yield

**Check.** No numbers of bumps, chips or failures are given anywhere (P-7). Nothing later depends on the comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2
- **Would settle it:** Counts of plated and failed square and circular bumps.
- **Summary:** A yield comparison is asserted with no counts.

### A-05: 10 um separation

**Check.** The 10 um is the deposited SiOx thickness; no post-bond gap is reported, and the oxide is under 200 nm NbTiN and 5 nm Au with a 20 um bump compressed at 196 N. The participation values assume exactly 10 um (P-2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption; App. A
- **Would settle it:** A cross-section or optical/interferometric measurement of the bonded gap and tilt.
- **Summary:** The chip separation is a design value with no measurement after bonding.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: splits or merges, or none: none
