# Group E

### E-01: 49 percent and nearly zero at bump

**Claim (verbatim).** "The resulting electric-field participation ratio is approximately 49% in each substrate and nearly zero at the indium bump surface" (Sec. IV, p. 5)

**Internal evidence.** Fig. 8(d) shows field singularities at x = 100 and 142 um: island radius 100 um, gap 42 um. Fig. 1(a) and the micrographs give radius 130 um and gap 300 um. Table II's transmon value, 1.5e-6, equals the Fig. 4 upper-axis point at 42 um, while the transmon data are plotted at 6.4e-7 (the 300 um point). App. D also gives a bump radius of 100 um, equal to the simulated island radius and against an 80 um square in the device.

**Literature.** None needed.

**Alternatives.** The 49 % split is insensitive to the gap by symmetry; the MA value is not.

**Standard practice.** P-10: simulate the device as built.

**Defence pass (Phase 7).** The claim concerns the substrate split and the bump surface. The mirror-symmetric design (Fig. 1a, Fig. 8c) fixes the equal split for either gap, the buried bump lies farther inside the island edge in the built device than in the model, and Fig. 4 plots the transmon data at the 300 um participation. The geometry mismatch in Table II calls for a correction that leaves this claim standing.

**Strongest reading.** By symmetry each substrate holds close to half of the energy and the bump surface very little; the tabulated MA value does not describe the measured qubits.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d); Table II; Fig. 1(a); Fig. 4
- **Would settle it:** Table II recomputed for the fabricated geometry, including the bump surface.
- **Summary:** Symmetry and screening support the split and the small bump participation, although Table II comes from a 42 um gap model and gives no bump value.

### E-02: Au surface loss limits qubits

**Claim (verbatim).** "surface losses associated with the gold-layer, used to enable good electric contact with the indium, is likely the primary contributor to the qubit decay rate" (Abstract)

**Internal evidence.** Resonator evidence is strong for the Au stack (C-07). For qubits the link is a participation scaling whose loss-tangent values are wrong (D-05) and whose simulated geometry mixes two gaps (E-01). No qubit was varied. The paper words it as 'likely'.

**Literature.** Ex-situ Au may behave unlike the proximitized films of Chang et al. [C-003].

**Alternatives.** Au bulk or interface conduction loss; junction-region loss (junctions deposited on Au); two-level systems elsewhere; quasiparticles.

**Standard practice.** P-3, P-5.

**Strongest reading.** The ex-situ Au film is a likely major contributor to qubit decay; whether through its surface is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3f; Fig. 4; App. A
- **Would settle it:** Qubits without Au in the field region, or with in-situ Au, on the same design.
- **Summary:** The Au stack is shown to limit resonators; its surface, and its dominance in the qubits, are inferred only.

### E-03: compatibility with high coherence

**Claim (verbatim).** "These results demonstrate the compatibility of electroplated indium technology with high-coherence superconducting circuits" (Abstract)

**Internal evidence.** Only T1 is measured. 'Coherence' also covers dephasing, which a normal-metal layer or bump process could affect. The claim is otherwise supported for relaxation at Q around 1e6.

**Literature.** Rosenberg et al. reported T1 and T2,echo together, against a planar control [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-8; a planar control qubit would also separate flip-chip effects (optional, since Q itself is the evidence).

**Strongest reading.** Electroplated-bump flip-transmons reach T1 of 30 to 75 us.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; no T2 anywhere
- **Would settle it:** Ramsey and echo T2 on the same qubits.
- **Summary:** Energy relaxation of 30 to 75 us is shown, but no dephasing time is reported.

### E-04: superconducting galvanic contact compatible

**Claim (verbatim).** "electroplated indium bumps can provide superconducting galvanic interconnects compatible with superconducting qubits" (Sec. IV, p. 5)

**Internal evidence.** If about half of the capacitive current passes the island bump, a series resistance R gives Q = 1/(f^2 w C R). With f = 0.5, w/2pi = 2.8 GHz and C = 80 fF (assumed, not stated), Q = 1e6 implies R below about 3 mohm (calculation). The resonator bound (C-05) is tighter.

**Literature.** Fig. 7 behaviour resembles that of Granel et al. [C-002].

**Alternatives.** A weakly resistive contact below these bounds is not excluded; no DC measurement is reported.

**Standard practice.** P-11: a DC bump chain would be the usual direct test.

**Strongest reading.** The plated bumps provide contacts of low enough loss for Q of 1e6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 3f; Fig. 7
- **Summary:** Qubit Q of a million with the current passing through bumps bounds their resistance to a few milliohm, and Fig. 7 shows a step near indium's critical field.

### E-05: bump not the limit; dielectric instead

**Claim (verbatim).** "the measured coherence is not limited primarily by the indium bump itself, but rather by dielectric losses at the interfaces" (Sec. IV, p. 5)

**Internal evidence.** Sec. III argues from resonators being worse than qubits. That cannot bound any bump loss in the qubit, since the resonators are limited by something else. The first half is supported by other evidence in the paper (A-02, C-05, E-04). 'Dielectric losses at the interfaces' is not separated from conduction loss in Au (C-08).

**Literature.** [C-005], [C-006] establish participation scaling for dielectric surface loss, not that this loss is dielectric.

**Alternatives.** Normal-metal loss scales with surface current, which also grows for narrow geometries.

**Standard practice.** P-3, P-8.

**Strongest reading.** The measured qubit Q is not shown to be limited by the bump.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3; Fig. 8(e); Fig. 3f
- **Would settle it:** Qubits differing only in bump number or placement, and power or temperature dependence to identify dielectric loss.
- **Summary:** The bump is unlikely to limit the qubits, but the resonator comparison does not show it and does not show the loss is dielectric.

### E-06: data and code availability

**Check.** data.4tu.nl is blocked by the run's network policy and the repository is outside its GitHub scope; this says nothing about whether they exist (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: refs [40], [41]
- **Would settle it:** Opening the 4TU dataset and the repository.
- **Summary:** Links are given but neither could be opened in this run.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
