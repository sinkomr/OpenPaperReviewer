# Phase 3: Group D, Context, comparison and significance

### D-01: hBN loss tangent

**Claim (verbatim).** "Measurements at low temperatures and in the single-photon regime indicate a loss tangent tan 𝛿hBN < 10−5" (p. 3)

**Internal evidence.** A literature statement.

**Literature.** Wang et al. bound tan δ in the mid-10⁻⁶ range [C-002]. Antony et al. give an upper bound of 2.83×10⁻⁵ [C-003], which does not show < 10⁻⁵.

**Alternatives.** Not applicable.

**Standard practice.** Cite ref. 10 alone for the number.

**Strongest reading.** The bound holds, on ref. 10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Remove ref. 11 from this sentence or reword.
- **Summary:** Ref. 10 supports it; ref. 11 reports only an upper bound of 2.83×10⁻⁵ for its whole capacitor.

### D-02: hBN loss versus oxides

**Check.** The cited film is plasma-oxidized AlOx rather than a deposited oxide, but the ratio (≥140) holds [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Deng et al. measure 1.4–1.8×10⁻³ for thin AlOx, over 100 times 10⁻⁵.

### D-03: hBN capacitors shrink footprint

**Claim (verbatim).** "can reduce the footprint of a transmon shunt capacitor by more than two orders of magnitude by achieving participation ratios exceeding 90% within the hBN" (p. 3)

**Internal evidence.** No reference is placed on this sentence; it follows the citations of [10, 11].

**Literature.** Wang et al.: capacitor about 250 times smaller, participation 76.8–91.0 % [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Quote the range.

**Strongest reading.** Over 100-fold smaller capacitors with roughly 77–91 % participation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** State the range and cite ref. 10.
- **Summary:** The size reduction is supported; participation in the cited work ranges from 76.8 to 91.0 %.

### D-04: all-vdW coherence was an open challenge

**Check.** Balgley et al. report mean T1 of about 0.2–1.7 µs for all-vdW merged-element transmons [C-001]; D'Elia et al. report 6.5 µs for a NbSe2 qubit [C-015].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-015
- **Summary:** Earlier vdW qubits cited report about 0.2–6.5 µs.

### D-05: coherence comparable to Al qubits

**Claim (verbatim).** "These results show that lumped-element superconducting qubits based on vdW heterostructures can achieve coherence times comparable to those of conventional Al–AlOx –Al qubits" (Abstract)

**Internal evidence.** T1,avg 55 µs and T2E,avg 21 µs; T2R,avg 1.9 µs. No Al comparison is given, although an Al transmon is on the chip (Fig. 1D).

**Literature.** Mamin et al. report mean T1 of 10–90 µs for Al merged-element transmons [C-011]; Burnett et al. report mean T1 49 µs and T2* 95 µs [C-010]; Bland et al. reach time-averaged Q of 1.5×10⁷ [C-009], against Q = 2πfT1 ≈ 6.9×10⁵ here (f = 2.00 GHz).

**For the authors.** T1 and echo time are within the range of Al devices: the Al merged-element devices of Mamin et al. have mean echo times of about 20–43 µs and mean Q of 0.33–2.2×10⁶ [C-011], which includes this device (21 µs; 6.9×10⁵). The benchmark transmon of Burnett et al. has Q = 1.29×10⁶, about twice this one [C-010]. The abstract states the short Ramsey time and calls it not fundamental.

**Alternatives.** At 2 GHz a given loss tangent gives a longer T1 than at the 4–6 GHz common for Al transmons, so comparing times flatters the lower-frequency device.

**Standard practice.** A same-chip, same-cooldown Al reference would make the comparison (P-3).

**Strongest reading.** T1 and echo time within the range of typical (not best) Al devices, toward its lower part in echo time and Q, in favourable cooldowns; Ramsey time about 50 times below the cited Burnett device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-009; C-010; C-011; paper: Fig. 3G
- **Would settle it:** Coherence of the on-chip Al transmon in the same cooldowns, and a comparison in Q as well as T1.
- **Summary:** T1 and echo time fall within the range of ordinary Al devices in favourable cooldowns; Ramsey time does not, and current Al-junction devices do far better.

### D-06: reduced device footprint

**Claim (verbatim).** "while offering a reduced device footprint" (Abstract; conclusion)

**Internal evidence.** From Fig. 1C the ground-plane opening is about 115 × 160 µm; in Fig. 1D it appears as a square about 0.2 mm on a side, against a cross about 0.42 mm across for the Al transmon. Depending on which outline is used, the area is about 2 to 10 times smaller than (300 µm)² (p. 3) or the square around the Al cross. The paper states no size for its device.

**Literature.** The more-than-100-fold figure in ref. 10 is for the capacitor plate alone [C-002]; the claim does not quote it for this device.

**Alternatives.** The opening is set by the lead layout and could be shrunk; that is not demonstrated.

**Standard practice.** State the footprint and compare like with like (P-13). This is a missing number, not a fault in the claim.

**Strongest reading.** As written: the device is smaller than the planar transmon on the same chip, by a factor of a few.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, 1D, p. 3
- **Summary:** Fig. 1 shows a smaller footprint than the planar Al transmon on the same chip; no size or factor is stated.

### D-07: suppressed stray coupling

**Claim (verbatim).** "and suppressed stray capacitive coupling" (Abstract)

**Internal evidence.** The main text has no coupling data and no simulation; the author contributions mention microwave simulations, which may be in the supplement. Treated as non-headline: it is one clause of the last abstract sentence, and no result or conclusion rests on it.

**Literature.** Field confinement in a parallel-plate junction is a reasonable expectation [C-002 states reduced crosstalk as a motivation].

**Alternatives.** The long electrodes to the coupling capacitor and ground (Fig. 1C) carry stray field that was not quantified.

**Standard practice.** A simulated capacitance matrix or a two-qubit crosstalk measurement (P-13).

**Strongest reading.** Expected from the geometry, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: no measurement or simulation in the main text
- **Would settle it:** Simulated or measured parasitic coupling compared with a planar transmon.
- **Summary:** No crosstalk measurement or field simulation is presented.

### D-08: vdW as a viable qubit platform

**Check.** One device with coherent control and T1 of 10–55 µs across cooldowns is enough for viability; yield and reproducibility are separate questions not claimed here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2–4; C-001
- **Summary:** A working qubit with tens-of-µs T1 demonstrates viability.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
