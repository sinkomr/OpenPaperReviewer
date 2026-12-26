# Group A: Device, fabrication and footprint

### A-01: Epitaxial junctions

**Claim (verbatim).** "by using the full epitaxially grown NbN/AlN/NbN Josephson junctions" (Abstract; Sec. 2; App. B)

**Internal evidence.** App. B gives the trilayer growth and etch; no TEM or XRD for this wafer.

**Literature.** Rests on the cited growth work [16], [17], checked here as records only; [10] reports the same junction family [C-001].

**Alternatives.** Imperfect epitaxy would not change the qubit results reported, only their attribution to crystalline barriers.

**Standard practice.** Structural data would be good to have (P-12), not required for a tier-1 process statement.

**Strongest reading.** Junctions were made by the stated epitaxial process.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B
- **Summary:** Process is described and follows published growth; no structural data from this wafer.

### A-02: Test-chip current density

**Check.** Value asserted without data. EJ/h = 47.7 GHz corresponds to a critical current of 96 nA; at 13 A/cm2 that needs 0.74 µm2, consistent with a junction about 1 µm across.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Summary:** Reported test value; 20–40 % above design, consistent in order with the fitted EJ.

### A-03: NbTiN gap ordering

**Claim (verbatim).** "NbTiN was adopted for the gap engineering because the superconducting gap of NbTiN is smaller than that of NbN [22]" (Sec. 2, p.5)

**Internal evidence.** No gap or Tc of either film is given.

**Literature.** [22] studies gap engineering in Al transmons; it has no statement on NbTiN or NbN [C-004].

**Alternatives.** The ordering may well be true for these films; it is not shown.

**Standard practice.** Measured Tc of both films (P-10).

**Strongest reading.** NbTiN wiring was chosen with gap engineering in mind.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** A source giving the gaps of these two films, or a measurement of them.
- **Summary:** The cited work concerns Al film thickness and says nothing about NbTiN or NbN.

### A-04: Smaller footprint

**Claim (verbatim).** "drastically reduced footprint of the qubit compared to capacitively shunted (C-shunt) flux qubits with a large shunt capacitor" (Abstract; Conclusion)

**Internal evidence.** Fig. 1c,d show a loop about 6 µm across and a coupler tens of µm long.

**Literature.** Fig. 1b of [10] shows pads spanning a few hundred µm [C-001].

**Alternatives.** None: the difference is geometric.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Micrometre-scale loop against pads of hundreds of micrometres in [10].

### A-05: Footprint ratios

**Claim (verbatim).** "the footprint of the qubit is drastically reduced to approximately 1/3100 (1/200 even including the coupling capacitor) that of C-shunt flux qubits [10]" (Sec. 2, p.5)

**Internal evidence.** No areas are stated. Fig. 1c shows SSFQ plus coupler spanning about 80 × 25 µm (about 2000 µm2; reading ±30 %).

**Literature.** Pads in Fig. 1b of [10] span about 240 × 490 µm, 1.2e5 µm2 [C-001]. Divided by 3100 this is 38 µm2, matching the loop; divided by 2000 µm2 it is about 60.

**Alternatives.** A tighter coupler outline (the finger region, about 1100 µm2) gives about 100; 200 needs about 600 µm2.

**Standard practice.** State the outlines (P-10).

**Strongest reading.** The qubit loop is about three thousand times smaller; with coupler about sixty to a hundred times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001
- **Would settle it:** The outlines and areas used for each footprint.
- **Summary:** 1/3100 agrees with the images; 1/200 with the coupler does not follow from Fig. 1c.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
