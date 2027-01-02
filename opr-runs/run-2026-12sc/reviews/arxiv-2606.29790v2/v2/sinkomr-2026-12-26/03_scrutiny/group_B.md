# Group B: Lumped-element design and its limits

### B-01: Ideal lumped values of Table I

**Claim (verbatim).** "The derived lumped element values are listed in Table I." (Sec. II-A, p. 2, Table I)

**Internal evidence.** Recomputed here (calculation): the ladder of Fig. 1 with the Table I values, the stated symmetry, lossless elements and 90 Ω ports. The response has at most about 0.23 dB insertion ripple and 0.2 dB-level bandwidths of 45.05, 39.75 and 39.70 GHz (targets 45, 40, 40). The achieved centres are about 148.4, 219.2 and 269.2 GHz, 0.8 to 1.6 GHz below target.

**Literature.** Network synthesis [13], [14] and the transformation of [12], not opened here [C-012]; the recomputation does not rely on them.

**Alternatives.** A transcription error in Table I would distort the response; the recomputation shows none of consequence.

**Standard practice.** Recomputation (P-4).

**Strongest reading.** Table I gives the stated 0.2 dB Chebyshev response and bandwidths, with a centre offset of about 1% at most.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 1
- **Summary:** Recomputed circuit reproduces the ripple and bandwidths; centres sit about 1% low or less.

### B-02: CPW line parameters of Table II

**Check.** Calculation: L/l = Z0·√εeff/c and C/l = √εeff/(Z0·c) reproduce all eight entries (e.g. 137.0 Ω, 9.9 gives 1.44 pH/µm and 0.077 fF/µm), and Table III follows by multiplying by 35 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Eqs. (1), (2)
- **Summary:** All entries recompute.

### B-03: IDC capacitance of 35 µm structures

**Check.** No simulation output is shown. A closed-form interdigital-capacitor estimate recalled from memory, not opened in this run [C-013], gives about 20 and 8 fF for 11 and 5 fingers, close to the stated 21 and 9 fF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. II-B
- **Summary:** Values agree with a textbook-type estimate.

### B-04: Shunt capacitance shortfall

**Check.** Tables I and III: required shunt values reach 62.6, 27.9 and 18.8 fF against 11.8 and 10.0 fF available. A 35 µm inductor line adds only about 1.4 to 1.5 fF at each end (Table II); the IDC parasitics are not listed, so for 270 GHz the margin rests partly on the paper's statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables I, II, III
- **Summary:** Table values show the shortfall; parasitics of the IDC are not tabulated.

### B-05: 150 GHz series capacitance too large

**Check.** Table I requires 44.1 fF (Cb01, Cb12); Table III gives about 21 fF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables I, III
- **Summary:** Required value is about twice the available one.

### B-06: CPW cannot meet lumped-element requirements

**Claim (verbatim).** "under the constraint of our 2 µm process rule, the CPW structure is unable to meet the requirements for lumped element BPF design." (Sec. II-C, p. 3; Abstract)

**Internal evidence.** Follows from Tables I to III within the stated choices: λg/8 size limit at 350 GHz (35 µm, which recomputes: λg ≈ 272 µm at εeff 9.9), 2 µm rule, widths of 52 and 28 µm, Ls = 1 pH/□, 90 Ω ports and the Fig. 1 topology.

**Literature.** No outside source is needed.

**Alternatives.** Other topologies, port impedances or films could change the required values; the paper does not claim to have excluded them beyond its stated constraints.

**Standard practice.** A feasibility statement states its constraints (P-8); Secs. II and II-C do.

**Strongest reading.** For this topology and these constraints, lumped elements cannot supply the required values.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables I–III, Sec. II
- **Summary:** Holds within the constraints the paper states.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-05
- Registry changes made in this phase: none
