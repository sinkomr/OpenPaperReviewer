# Group A: Samples and structure

### A-01: Cubic C15 phase at room temperature

**Claim (verbatim).** "Room-temperature powder x-ray diffraction (XRD) refinements confirm their cubic crystal structure with a space group F d 3̄m" (Sec. 2.1, p. 3)

**Internal evidence.** The refinements are in Fig. S1, which was not supplied.

**Literature.** Cubic C15 ScIr2 is reported in Ref. 51 [C-001].

**Alternatives.** Secondary phases (Ir3Si5 is mentioned on p. 9) cannot be judged.

**Standard practice.** Refinement plot and phase fractions. (P-6)

**Strongest reading.** Consistent with the literature structure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Supply Fig. S1 with phase fractions.
- **Summary:** Evidence is only in the missing supplement.

### A-02: Resistivity anomaly near 190 K

**Claim (verbatim).** "at TS ≈ 190 K, ScIr2 exhibits a clear anomaly in ρ(T ), which is easily visible in the derivative of resistivity with respect to temperature" (Sec. 2.1, p. 3; Fig. 1b)

**Internal evidence.** In Fig. 1b (enlarged) dρ/dT steps gently down near 190 K by an amount comparable to other undulations between 50 and 180 K. No uncertainty on TS.

**Literature.** Ref. 51 [C-001] was not found to report a transition.

**Alternatives.** Smoothing artefacts or a broad crossover.

**Standard practice.** Specific heat or dilatometry at TS (P-5). (P-4)

**Strongest reading.** A weak slope change near 190 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** Specific heat, magnetisation or lattice parameters through 190 K.
- **Summary:** The feature exists but is weak, not clear.

### A-03: Cubic-to-rhombohedral transition

**Claim (verbatim).** "The parent ScIr2 undergoes a structural phase transition from a high-T cubic- to a low-T rhombohedral phase" (Abstract; Sec. 2.1; Fig. 1c,d)

**Internal evidence.** At 80 K the cubic model gives RF 10.5%, RwF 39.3%, χ² 19.7 and the rhombohedral one 2.2%, 5.48%, 1.02 (Fig. 1c,d): the cubic model fails clearly. The high-temperature cubic phase rests on room-temperature powder data (Fig. S1).

**Literature.** Nothing opened contradicts it.

**Alternatives.** A lower-symmetry (non-rhombohedral) cell or twinning could also improve on cubic; a single ~20 µm crystal was used.

**Standard practice.** Temperature series with lattice parameters. (P-6, P-11)

**Strongest reading.** ScIr2 is not cubic at 80 K and a rhombohedral model describes it well.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d
- **Summary:** The 80 K refinement rejects the cubic model decisively.

### A-04: Low-temperature phase lacks inversion (R32)

**Claim (verbatim).** "Our SXRD measurements reveal a new structural phase transition in ScIr2 , from the high-T cubic phase (centrosymmetric) to the low-T rhombohedral phase (noncentrosymmetric)" (Sec. 2.1, p. 3; Introduction; Conclusion)

**Internal evidence.** Only two models are compared: Fd-3m and R32 (Fig. 1 caption). The usual rhombohedral distortion of an Fd-3m Laves phase is centrosymmetric (R-3m, No. 166), a supergroup of R32; no comparison with it is reported. No Flack parameter, inversion-twin fraction or R values for R-3m are given. A gain from Fd-3m to R32 shows rhombohedral distortion, not loss of inversion.

**Literature.** No opened source determines this structure.

**Alternatives.** R-3m with anisotropic displacement parameters; a twinned cubic-derived cell.

**Standard practice.** Refine all rhombohedral subgroups and test inversion (Hamilton ratio, Flack parameter; heavy Ir gives a usable anomalous signal) (P-11). (P-11, P-5)

**Strongest reading.** A rhombohedral distortion at 80 K (A-03); the space group among R-3m, R3m, R32 is not established from what is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d and caption
- **Would settle it:** Refine R-3m against the same 80 K data and report R values, Flack parameter and twin laws.
- **Summary:** The centrosymmetric rhombohedral alternative is not tested.

### A-05: Kagome net persists

**Claim (verbatim).** "while the Ir kagome layer remains, albeit slightly distorted" (Abstract; Sec. 2.1; Fig. 1g)

**Internal evidence.** Bond lengths and angles are in Table S1, not supplied; the structure drawing has no distances.

**Literature.** None opened.

**Alternatives.** None.

**Standard practice.** Quoted Ir-Ir distances. (P-6)

**Strongest reading.** A small distortion is expected for a small rhombohedral strain.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g
- **Would settle it:** Supply Table S1.
- **Summary:** Coordinates are only in the missing supplement.

### A-06: Chiral chain and topological chiral crystal

**Claim (verbatim).** "the low-T phase of ScIr2 exhibits an Ir chiral chain; therefore, it can be classified as a topological chiral crystal" (Abstract; Sec. 2.6; Fig. 7a)

**Internal evidence.** The classification holds only if the space group is R32 (A-04). Also, rhombohedral R32 contains both 3_1 and 3_2 screw axes (crystallographic fact, not checked against a source in this run), so one drawn chain does not by itself fix a handedness.

**Literature.** Yu et al. list space group 155 among those with charge-3 and charge-1 Weyl points [C-005], conditional on the group.

**Alternatives.** Centrosymmetric R-3m, in which there is no chirality.

**Standard practice.** Absolute-structure determination. (P-11, P-12)

**Strongest reading.** If the phase is R32, it is a Sohncke-group crystal with symmetry-allowed Weyl points.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Sec. 2.1, Fig. 1c,d, Fig. 7a; C-005
- **Would settle it:** Establish absence of inversion (see A-04) and the absolute structure.
- **Summary:** Rests on an untested space group.

### A-07: Si doping suppresses the transition

**Claim (verbatim).** "Since the structural phase transition at TS in ScIr2 is highly sensitive to disorder, it is quickly suppressed by Si-doping." (Sec. 2.1; Figs. S7, S8)

**Internal evidence.** Main text shows only x=0 and 0.18; the doped crystal is cubic at 80 and 280 K (p. 3). The disorder mechanism and the threshold x≳0.15 need Figs. S7, S8.

**Literature.** None opened.

**Alternatives.** Electron or hole doping rather than disorder.

**Standard practice.** Series in x. (P-5)

**Strongest reading.** No transition is seen at x=0.18.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Supply Figs. S7, S8 and a disorder-only control.
- **Summary:** The sensitivity to disorder cannot be judged from the main text.

### A-08: Actual Si content 0.18

**Claim (verbatim).** "the actual Si concentration is slightly lower than the nominal value, namely, ScIr1.82 Si0.18" (Sec. 2.1, p. 3)

**Internal evidence.** No uncertainty; one ~20 µm crystal stands for the bulk. Fig. 1a plots the ρ(T) point of this material at x=0.18 and the M and µSR points at x=0.25.

**Literature.** None.

**Alternatives.** Ir3Si5 secondary phase (p. 9) takes up Si, consistent with less Si in the main phase.

**Standard practice.** EDX or ICP analysis. (P-2, P-6)

**Strongest reading.** The main phase is probably Si-poor relative to 0.25.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1a
- **Would settle it:** Composition analysis of the measured pellet with uncertainty.
- **Summary:** Refinement table not available; one sample appears at two x in Fig. 1a.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: A-04, A-07
- Registry changes made in this phase: none
