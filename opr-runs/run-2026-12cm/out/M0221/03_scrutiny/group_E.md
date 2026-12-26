# Phase 3: Group E

### E-01: Bandwidth and matching problem

**Check.** [C-002] reports GHz-class to 40 GHz bandwidths, and kΩ graphene against ~100 Ω antennas is a mismatch by Eq. (1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited work and Eq. (1).

### E-02: Capacitive trade-off

**Claim (verbatim).** "the capacitive elements introduce a trade-off between responsivity and bandwidth" (p. 1)

**Internal evidence.** Asserted with citation only.

**Literature.** [C-002] reports a bandwidth–responsivity trade-off but attributes it to the optical bandwidth of the resonant antenna cavity; its RC estimate exceeds 50 GHz and equal capacitance gives different bandwidths.

**Alternatives.** Not applicable.

**Standard practice.** Cite the mechanism the source found.

**Strongest reading.** A bandwidth–responsivity trade-off was reported for such receivers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Reword the sentence.
- **Summary:** The cited paper assigns the trade-off to the antenna cavity, not capacitance.

### E-03: No comparison in nanogap studies

**Claim (verbatim).** "those studies did not provide a direct comparison with other antenna designs such as bow-ties and dipoles." (p. 1)

**Internal evidence.** Asserted with citations.

**Literature.** [C-006] has no measured antenna comparison. [C-003] (preprint) measures two detectors side by side, a narrow dipole and a wide dipole that it calls a patch, both capacitively coupled to the junction. That is a comparison of two nanogap antenna designs, not of a nanogap antenna with a bow-tie or a conventional dipole. Reference 27 was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Check each cited study.

**Strongest reading.** These studies did not compare a nanogap antenna with a bow-tie or a conventional dipole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-006
- **Would settle it:** Reword to say no comparison with non-nanogap antennas.
- **Summary:** No bow-tie comparison, but reference 26 does compare two capacitively coupled dipole widths.

### E-04: Earlier antenna comparisons

**Claim (verbatim).** "Few studies have compared different antenna designs for graphene THz detectors, and eventually attributed differences in responsivity to differences in carrier mobility and impurity density, with little dependence on antenna geometry" (p. 1)

**Internal evidence.** Asserted with citations.

**Literature.** [C-005] ascribes NEP differences mainly to residual carrier density, finds mobility much weaker and bow-tie and dipole similar. [C-004] (abstract only) uses three antennas for different matching conditions and shows no such attribution.

**Alternatives.** Not applicable.

**Standard practice.** Check each cited study.

**Strongest reading.** One cited study found residual density decisive and two antenna types similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-004
- **Would settle it:** The full text of reference 28.
- **Summary:** Holds for impurity density in reference 29; not shown for mobility or for reference 28.

### E-05: Origin of graphene photovoltage

**Claim (verbatim).** "In graphene, the photovoltage arises mainly from the hot-carrier thermoelectric effect12–14 at an induced p–n junction12 or a graphene–metal Schottky junction" (p. 1)

**Internal evidence.** Background statement.

**Literature.** [C-006] supports the p–n junction case; [C-007] shows contact-asymmetry PTE with two metals and does not describe a Schottky junction.

**Alternatives.** Other mechanisms (resistive mixing) exist, as the word "mainly" allows.

**Standard practice.** None.

**Strongest reading.** PTE at p–n junctions or asymmetric metal contacts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** Say "graphene–metal contact".
- **Summary:** Reference 13 is a dissimilar-contact device, not a Schottky junction.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
