# Group A: Device and circuit

### A-01: coherence length

**Check.** sqrt(πħD/(8 kB Tc)) with D = 1.67 cm²/s and Tc = 0.128 K gives 62.6 nm, and w/ξ = 8 µm / 62.6 nm = 128; both agree. D itself is not derived in the paper, and the paper states that ξ was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The dirty-limit estimate reproduces from the stated D and Tc.

### A-02: large w/ξ limits the number of pairs

**Claim (verbatim).** "…this large ratio places the device in a regime in which only a limited number of vortex–antivortex pairs are generated" (p. 2)

**Internal evidence.** Asserted. No estimate links w/ξ to a pair number. The paper's own histograms reach 30 or more steps (Fig. 4(b), largest entries about 15 nV at 0.45 nV per step).

**Literature.** Zotova and Vodolazov [C-001] study films up to tens of ξ wide and report that the number of pairs in one pulse can be large (at least 90 for their longest, high-inductance film) and depends on the kinetic inductance.

**Alternatives.** The number may be set by the current budget, at most Ib·L/Φ0 (14 at 3 µA, 28 at 6 µA), and by the circuit, not by w/ξ.

**Standard practice.** A scaling argument or a second width would be needed (P-5).

**Strongest reading.** In this device the step number is finite, from zero to a few tens.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; Fig. 4(b); C-001
- **Would settle it:** Step statistics for strips of different width at matched Ib/Ic.
- **Summary:** No argument or data tie the large width ratio to a small number of pairs.

### A-03: number of events depends on w/ξ (cited)

**Claim (verbatim).** "The number of such events is expected to depend on the ratio between the strip width and the superconducting coherence length" (p. 1)

**Internal evidence.** Imported from [8].

**Literature.** The arXiv version of [8] [C-001] gives the width dependence of the detecting current; no statement that the number of pairs depends on w/ξ was found in it. The published version was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [8] supports width dependence of the threshold for pair nucleation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The passage of the published [8] that states it.
- **Summary:** The preprint of the cited work lacks the statement and the published version was not read.

### A-04: readout inductance and time constant

**Check.** 9.8 nH / 21.4 mΩ = 458 ns, against 445 ns measured: consistent. The noise-spectrum fit behind L is not shown (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** L/Rs matches the measured decay time.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
