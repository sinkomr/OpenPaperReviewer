# Group C: Single dot spectroscopy (S1)

### C-01: Well-resolved Coulomb diamonds

**Claim (verbatim).** "A single quantum dot shows well-resolved Coulomb diamonds" (abstract)

**Internal evidence.** Fig. 1c (B = 0) shows a central suppressed region with faint diagonal structure; neighbouring diamonds do not touch at zero bias, as p. 3 itself says. Fig. S2 shows small diamond-like cells on the flanks of the gap, clearer at high field. No diamond boundaries are drawn, no charging energy is given for the B = 0 data, and Fig. S3 is missing.

**Literature.** Standard diamond analysis reads charging energy and lever arms from closing diamonds [C-001].

**Alternatives.** Two dots in series produce a gap and overlapping partial diamonds; the paper proposes this itself for S1 (p. 8), in which case S1 is not a single clean dot.

**Standard practice.** Diamonds drawn on the data with the extraction shown (P-2).

**Strongest reading.** S1 shows Coulomb blockade with gate-dependent, diamond-like features and a residual zero-bias gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. S2
- **Would settle it:** Fig. 1c with the fitted diamond edges drawn, at the field used for Table S1.
- **Summary:** Blockade structure is visible, but diamonds do not close and are hard to resolve at zero field.

### C-02: Gap shrinks with back gate

**Check.** Fig. 1c and the two traces of Fig. 1a show the suppressed window narrowing at higher VBG; a narrow zero-bias minimum persists to the top of the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 1c.

### C-03: Excited-state lines from cotunneling-assisted tunneling

**Claim (verbatim).** "These lines are instead consistent with first-order tunneling through an excited state that has been populated by inelastic cotunneling [52]." (p. 5)

**Internal evidence.** Fig. 1c has diagonal lines inside the blockaded region. No inside line is matched to a gate-independent cotunneling step at the energy it requires.

**Literature.** [52] [C-005] reports sequential tunneling after excitation by inelastic cotunneling.

**Alternatives.** A second dot in series (which p. 8 invokes) also gives lines inside apparent diamonds.

**Standard practice.** Mark the cotunneling step and the line that ends on it (P-18).

**Strongest reading.** The mechanism is a possible explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-005
- **Would settle it:** A map with the matched cotunneling step and line marked.
- **Summary:** A known mechanism, but the lines are not traced to matching cotunneling onsets.

### C-04: Onset assignments and excitation energy

**Claim (verbatim).** "Squares mark the onset of inelastic cotunneling at |eVSD| = ∆(N), and circles mark the onset of first-order tunneling at the diamond edges." (Fig. 1 caption)

**Internal evidence.** Read from Fig. 1a: squares at -3.0 and +2.9 mV and circles at -4.3 and +4.8 mV (±0.1), all on local maxima of G4T. A peak is the usual signature of a diamond edge in differential conductance; an inelastic-cotunneling onset is usually a step. The main difficulty is the energy scale. Table S1 (18 T) gives EC = 0.45-1.0 meV, so eVSD = EC would be 0.45-1.0 mV for a closed diamond, several times smaller than the marked edges. An addition energy EC + level spacing could reconcile this only with a level spacing of several meV, which the paper does not state. The fields differ (0 T and 18 T) and Table S1 diamonds are not identified.

**Literature.** In the constant-interaction picture diamond half-height is the addition energy [C-001].

**Alternatives.** p. 8 attributes the gap to an accidental series dot. Then part of VSD drops across that dot and |eVSD| at a feature is not the excitation energy of the main dot.

**Standard practice.** Diamonds identified on the data and energies compared (P-17).

**Strongest reading.** Features occur at these biases; their assignment to Delta(N) and to diamond edges is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Table S1, p. 8
- **Would settle it:** Diamonds D1-D4 drawn on the data, and a model of the series-dot voltage division.
- **Summary:** The marked bias values far exceed the Table S1 charging energies and are not reconciled with the proposed series dot.

### C-05: Table S1 diamond parameters

**Claim (verbatim).** "Coulomb-diamond parameters extracted from the 18 T stability diagram." (Table S1)

**Internal evidence.** e/CSigma reproduces EC for all four rows and Cg/CSigma reproduces alpha. Cs + Cd + Cg = 248.34, 223.02, 355.44 aF for D2-D4 (within 0.2 aF of CSigma) but 161.82 aF for D1 against 160.70. Values carry five figures and no uncertainty. The diamonds are not identified; presumably Fig. S3, which is missing.

**Literature.** Not applicable.

**Alternatives.** Series-dot voltage division would bias all capacitances.

**Standard practice.** Fitted edges shown with uncertainties.

**Strongest reading.** The table is nearly self-consistent arithmetic on values that cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Fig. S3 or the fitted edges, with uncertainties.
- **Summary:** The diamonds are not shown, no uncertainties are given, and row D1 does not sum.

### C-06: No diamond doubling

**Claim (verbatim).** "we do not observe a characteristic diamond-doubling transition in the KTO(100) devices (Fig. S2)." (p. 8)

**Internal evidence.** Fig. S2 shows S1 from 0 to 18 T with no evident doubling.

**Literature.** [24] [C-012] reports the paired-ground-state signature in LAO/STO.

**Alternatives.** A series dot and unresolved diamonds could hide a doubling.

**Standard practice.** More than one device.

**Strongest reading.** No doubling is evident in S1 up to 18 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; C-012
- **Would settle it:** The same field series on a second device with resolved diamonds.
- **Summary:** Shown for one device (S1) only, not the plural devices.

### C-07: Preformed pairs not generic

**Claim (verbatim).** "Either local pairing is absent at this interface or its energy scale lies below our resolution; in both cases, preformed pairs may not be a generic feature of quantum-paraelectric oxide interfaces." (p. 8)

**Internal evidence.** One device, no resolution figure given.

**Literature.** Pairing is reported in LAO/STO [C-012].

**Alternatives.** Pairing present below resolution; a series dot masking it.

**Standard practice.** State the energy resolution.

**Strongest reading.** No pairing signature is resolved in S1. The second branch ("below resolution") does not support the conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** A stated energy resolution and a resolved-diamond device.
- **Summary:** If pairing is merely below resolution, nothing about genericity follows.

### C-08: Gap from an accidental series dot

**Claim (verbatim).** "The gap closes at higher gate voltage as the barriers of the accidental dot become transparent and it merges with the lead" (p. 8)

**Internal evidence.** No second set of lines, lever arm or model for an accidental dot is shown. The analogy to Fig. 3 region I rests on claim E-03.

**Literature.** Series-dot transport is described in [C-002].

**Alternatives.** Disordered tunnel barriers, a soft gap in the written leads, or contact non-linearity.

**Standard practice.** Identify the second dot's slopes or model the bias division (P-6).

**Strongest reading.** A series dot is a plausible cause of the gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 1c
- **Would settle it:** A two-dot fit of the S1 map yielding the second dot's charging energy and lever arm.
- **Summary:** An untested hypothesis; it is introduced with "can", but the gap closure is then stated as fact.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
