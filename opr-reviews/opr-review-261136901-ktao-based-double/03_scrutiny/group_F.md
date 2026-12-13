# Group F: Novelty, significance and outlook

Passages re-read: Abstract; pp. 2–3; p. 8; p. 9 (Notes).

### F-01: single-electron devices at CZO/KTO(100)

**Claim (verbatim).** "Here we demonstrate single-electron devices at the CaZrO3 /KTaO3 (100) interface, written by conductive atomic force microscope lithography." (Abstract; with the title "… in the single-electron limit" and p. 3 "double quantum devices to single electron limit")

**Internal evidence.** Read as "devices showing single-electron charging", the claim holds: S1 shows Coulomb blockade with EC ≈ 0.45–1.0 meV (Fig. 1, Table S1), and D1, D2 show gate-tunable charge transitions (Figs. 3, 4). Read with the title and p. 3, as devices "in the single-electron limit", it rests on E-03, which is not established.

**Literature.** Sketched SETs in LAO/STO are prior art [11] (background); in KTO, gate-tunable Coulomb-blockade resonances in side-gated constrictions were reported by [45] [C-011]. The few-electron regime is normally established by charge sensing [C-010].

**Alternatives.** Not applicable beyond E-03.

**Standard practice.** As for E-03.

**Strongest reading.** Single-electron charging devices (single and double islands) written by c-AFM at the CZO/KTO(100) interface are demonstrated; that they reach the single-electron limit is not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Figs. 1, 3, 4; title; p. 3; C-010
- **Would settle it:** as for E-03.

### F-02: such double-dot control not achieved in sketched LAO/STO; enabled by KTO

**Claim (verbatim).** "Such control of a double dot has not been achieved in sketched LAO/STO devices, despite extensive efforts, and is enabled here by the properties of KTO." (p. 3)

**Internal evidence.** "Such control" refers to setting occupation "one electron at a time starting from empty" and tuning a double dot into a single dot (p. 3). The first is not established (E-03) and the second only in part (D-04). The attribution to KTO's properties rests on the motivation (no ferroelastic domains, A-04) and on the S2 locality test (C-02), which cannot distinguish local from STO-like coupling. No sketched STO device made and measured the same way is compared.

**Literature.** [27] documents long-range gating in sketched STO waveguides [C-001]. Meucci et al. [59] report a double dot with a resolved honeycomb in an LAO/STO membrane with local top gates and call it "the first DQD realized in an oxide host" [C-002]; that device is not sketched, so it does not contradict the sketched-device statement, but it shows that STO-based interfaces can host locally gated double dots, which weakens the inference that the material is what prevented them.

**Alternatives.** Differences in writing, density, geometry or measurement could explain success in KTO; not compared.

**Standard practice.** A causal claim about the material needs a like-for-like comparison (P-7).

**Strongest reading.** Double-dot-like stability diagrams were obtained in sketched KTO devices; no counterexample in sketched LAO/STO was found in this review. That KTO's properties are what enable it is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p. 3; C-001; C-002
- **Would settle it:** sketched STO and KTO double-dot devices of the same design measured with the same protocol, with gate cross-coupling matrices compared.

### F-03: gate-defined quantum dots not yet demonstrated in KTO

**Claim (verbatim).** "Gate-defined quantum dots have not yet been demonstrated in KTO" (p. 3)

**Internal evidence.** Asserted.

**Literature.** Ref. [45], which the paper cites only as part of the case for KTO as a platform, reports in side-gated KTO constrictions "a regular pattern of conductance peaks corresponding to the Coulomb blockade", tuned by each side gate with a near 1:1 slope, while stating that "the exact orgin of the resonances is difficult to establish" [C-011]. That is a gate-tunable Coulomb-blockade island in KTO, though not one defined by design.

**Alternatives.** Not applicable.

**Strongest reading.** Quantum dots defined by design have not, to this review's knowledge, been reported in KTO; gate-tunable Coulomb blockade in KTO has been [C-011], and the paper does not mention it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** a statement in the paper placing the result relative to the Coulomb-blockade observations of [45].

### F-04: (2,0) and (0,2) directly relevant to singlet-triplet qubits

**Claim (verbatim).** "The two-electron (2,0) and (0,2) states resolved in Device D2 (Fig. 4) are directly relevant to singlet-triplet qubits [53, 54]." (p. 8)

**Internal evidence.** Rests on the absolute labels of E-04. Singlet-triplet operation also needs a resolved interdot transition with tunable tunnel coupling and Pauli spin blockade, none of which is shown; the paper says D2 is in the weakly coupled limit (E-05) and that "several steps remain" (p. 8). D2 was measured at 12 T, where the Zeeman energy (≈ 1.4 meV for g = 2, reviewer's estimate gμBB) is comparable to the S1 charging energies; the paper does not discuss the spin states at that field.

**Literature.** The (0,2)–(1,1) detuning is the operating point of singlet-triplet qubits (Petta et al., ref. [54], background, not opened; Hanson et al. [C-010]).

**Strongest reading.** If the labels were right, these charge configurations would be the ones singlet-triplet qubits use; relevance beyond that is prospective.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: p. 8; Fig. 4; C-010
- **Would settle it:** Pauli spin blockade at the (1,1)–(0,2) transition at low field.

### F-05: high permittivity screens charge noise; low microwave loss [58]

**Claim (verbatim).** "The high dielectric permittivity of KTO is also expected to screen charge noise … A charge fluctuator near the dot is screened by the substrate, and the low microwave loss of KTO [58] implies little intrinsic dielectric noise." (p. 8)

**Internal evidence.** No noise measurement; the paper says "charge noise in written KTO devices remains to be measured" and that "the interfacial electric field reduces the permittivity near the dot". The device's own capacitances indicate how much: CΣ = 160–355 aF (Table S1) for a 60–80 nm island corresponds to an effective permittivity of roughly 57–167 by the isolated-disk estimate (Group A, A-02), and lower still if the lead capacitances are counted, i.e. about 1–3 % of the bulk ~5000.

**Literature.** Geyer et al. report a KTaO3 loss tangent of "4.2×10−5 at 5.4K" at 3 GHz [C-007], which supports "low microwave loss" for bulk crystals; whether interface 2DEG devices share it is not addressed.

**Alternatives.** Not applicable.

**Strongest reading.** Bulk KTO has low microwave loss [C-007]. Screening of charge noise by a high permittivity is a hypothesis, and the device data suggest the effective permittivity near the dot is far below the bulk value.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Table S1; C-007
- **Would settle it:** a charge-noise spectrum of a sketched KTO dot.

### F-06: results herald the transition to quantum information

**Claim (verbatim).** "These results herald, in a complex oxide, the same transition from mesoscopic physics to quantum information." (Abstract)

**Internal evidence.** The abstract ties the "transition" to reaching the single-electron limit (first sentence). That limit is not established (E-03); no spin, readout or coherence measurement is reported.

**Strongest reading.** The results are a step toward few-electron oxide double dots.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Abstract; Fig. 4
- **Would settle it:** as for E-03.

### F-07: extends the c-AFM toolbox; first step toward spin and hybrid devices

**Check.** Coulomb-blockade single and double islands written by c-AFM in KTO are shown (B-01, Figs. 3, 4); calling them a first step is a modest outlook statement consistent with the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: F-02 reclassified as not headline and F-06 verdict revised in Phase 7 (see 07_verification.md); ref. [45] added to the Phase 4 reading list because F-03 turns on it)
