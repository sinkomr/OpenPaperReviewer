# Scrutiny, group A: Samples and structure

### A-01: Growth method

**Check.** A routine CVT route that follows ref. [54]. Composition values come from EDS in Fig. S2, which was not supplied; see A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** Standard growth; compositions rest on EDS data not supplied.

### A-02: EDS compositions

**Check.** Fig. S2 was not supplied, and no measured x with uncertainty is quoted in the text. Table 1 also labels one row GdPS0.35Se0.65, outside the stated range (Q-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Table 1
- **Would settle it:** EDS values with uncertainties for each measured crystal.
- **Summary:** The EDS evidence is in Fig. S2, which was not available.

### A-03: Reproducibility across crystals

**Claim (verbatim).** "Multiple measurements were performed on identical samples as well as on samples with nearly identical compositions immediately after crystal growth and phase identification to ensure reliable and reproducible properties" (Results, pp. 5-6)

**Internal evidence.** No replicate is shown and no count or spread is given. The x = 0.1 zero-field ρ at 2 K is about 0.28 Ω cm in Fig. 2a, 0.235 in Fig. 4a and 0.12 in Fig. 5a. Temperatures differ slightly (1.8-2 K) and the crystals are not identified.

**Literature.** The parent-compound paper [C-001], Table S1, gives in-plane ρ(2 K, 0 T) of 31.2, 74.3 and 208.2 mΩ cm for three crystals of undoped GdPS: a spread of about a factor of 7.

**Alternatives.** Differences between compositions could be crystal-to-crystal differences (P vacancies, handling in air).

**Standard practice.** A trend in x needs several crystals per composition, or at least their spread (P-17). Checklist: P-7, P-17, P-19.

**Strongest reading.** Repeated measurements were made; their agreement is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4a, 5a; C-001
- **Would settle it:** A table of ρ(2 K), ρ(300 K) and MR for every crystal measured.
- **Summary:** No replicate data or spread are shown; the same composition differs between figures by about a factor of two.

### A-04: Space-group change

**Claim (verbatim).** "the refinement indicates a change of space group from Pnma for pristine GdPS to Imma for high-Se samples with x ≥ 0.25" (Results, p. 6; Table 1)

**Internal evidence.** Table 1 gives Pnma at x = 0.1 and Imma at x = 0.25 and at a row labelled GdPS0.35Se0.65. No R factors, reflection statistics, Se occupancies or position uncertainties are given. If the third label is a transposition of x = 0.35 the range "x ≥ 0.25" has two points; as printed, no x = 0.35 structure is listed. Cell volume rises 489.9, 495.5, 503.1 Å^3, as expected for the larger ion.

**Literature.** No outside source tests this assignment.

**Alternatives.** The extra Imma symmetry could reflect disorder that averages chain orientations, or weak h+k+l odd reflections missed in the refinement.

**Standard practice.** A space-group change is normally supported by R factors for both models and the systematic absences (P-27). The paper says the Pnma-type model gave a very high R but gives no number. Checklist: P-3, P-21, P-27.

**Strongest reading.** Single-crystal refinement of one x = 0.25 crystal (and one further Se-rich crystal) was better described by Imma.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 7
- **Would settle it:** Deposited CIF files with R factors, occupancies and absences for Pnma and Imma.
- **Summary:** Imma coordinates are tabulated, but no refinement statistics or occupancies are given and the third row is labelled x = 0.65.

### A-05: Chain to dimer

**Claim (verbatim).** "characterized by a modification of P-layers from arm-chair chain-like (Fig. 1d) to dimer-like (Fig. 1e)" (Results, p. 6)

**Internal evidence.** P-P distances computed from Table 1 with the space-group operations: x = 0.1 has neighbours at 2.28 and 2.34 Å, then 3.04 Å (a chain). x = 0.25 has one at 2.28 Å and two at 2.70 Å; the third row has 2.27 and 2.72 Å. This is a dimer-like arrangement.

**Literature.** None needed.

**Alternatives.** Averaged positions in a disordered net could differ from local bonding; the paper itself notes this.

**Standard practice.** Bond lengths with uncertainties would normally be listed. Checklist: P-4.

**Strongest reading.** The tabulated average structure is dimer-like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 1
- **Summary:** Distances computed from Table 1 give one short P-P neighbour in the Imma cells and two in the Pnma cell.

### A-06: Powder XRD

**Check.** The evidence is Fig. S1 only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Fig. S1.
- **Summary:** Powder patterns are in Fig. S1, which was not supplied.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
