# Group D: Thermodynamic model

### D-01: Two-dimensional Debye limits

**Check.** Eq. (5) goes as T² at low T and tends to 2NkB at high T, as stated. Whether a 2D model is the right one is a separate matter (E-01). N is not defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The limits follow from Eq. (5).

### D-02: ∆Uth at Tc

**Check.** Integrating Eq. (5) with N = 16 (the In atoms of one (8×2) cell), 159 and 86 K gives 221.4 and 272.4 meV, a difference of 51.0 meV. N = 16 is inferred from the match; the paper does not state it. The number is a model output.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced exactly with N = 16.

### D-03: ∆Svib at Tc

**Check.** The same integration gives 3.563 and 5.195 meV/K, a difference of 1.631 meV/K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced exactly.

### D-04: ln 4 as upper bound

**Claim (verbatim).** "the four symmetry-related configurations provide an upper bound for the configurational entropy Smaxconf = kB ln 4" (p.4)

**Internal evidence.** Four equivalent registries of the ordered structure give a fourfold ground-state degeneracy. An entropy of kB ln 4 per (8×2) cell needs every cell to choose independently of its neighbours, which the text argues against. It is a bound only if the independently choosing unit is no smaller than one cell; the cell holds two neighbouring wires, and this is not discussed. The paper notes that the actual value is lower.

**Literature.** [43] reports a formation energy of 309 meV for one kind of neutral phase-flip defect, supporting the statement that some walls within a wire are costly [C-004].

**Alternatives.** If disorder is only the relative phase of whole wires, the entropy grows with the number of wires, not with area, and is close to zero per cell (speculation, assuming long ordered wires).

**Standard practice.** An estimate from correlation lengths (P-4).

**Strongest reading.** kB ln 4 is a generous ceiling under the assumption of independent cells; the realistic value is likely much smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; C-004
- **Would settle it:** correlation lengths along and across the wires near Tc
- **Summary:** A ceiling only under an unstated independence assumption.

### D-05: Streaks as evidence for four configurations

**Claim (verbatim).** "Experimental evidence for these four configurations is provided by the extended streaks observed at the half-order positions of the (8×2) reconstruction" (p.4)

**Internal evidence.** Fig. 2a shows ×2 streaks. Streaks show missing order in one direction, here the registry between neighbouring wires (the paper's reading, and a review's [C-003]). That bears on the two-fold shift of one wire against the next. It does not show the two mirror-related hexagon orientations, and it does not show disorder cell by cell.

**Literature.** [23] not opened [C-008].

**Alternatives.** Streaks from a two-fold registry disorder alone.

**Standard practice.** A diffuse-intensity analysis (P-7).

**Strongest reading.** The streaks are evidence that wires take different ×2 registries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p.4
- **Would settle it:** a structure-factor analysis separating mirror and shift disorder
- **Summary:** Streaks show registry disorder, not all four configurations.

### D-06: Size of the configurational term

**Claim (verbatim).** "At Tc , this upper bound corresponds to Tc Smaxconf = 4.8 meV/(8×2)" (p.4)

**Internal evidence.** kB ln 4 × 125 K = 0.08617 meV/K × 1.386 × 125 K = 14.9 meV. Fig. 3d prints 14.8 meV. The value 138 meV in E-01 follows from 14.9, not 4.8 (with 4.8 it would be 148 meV).

**Literature.** Not applicable.

**Alternatives.** A dropped digit in the text.

**Standard practice.** Not applicable.

**Strongest reading.** The correct figure is about 14.9 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d and p.4
- **Would settle it:** correcting the number in the text
- **Summary:** Text says 4.8 meV; the figure and arithmetic give 14.8–14.9 meV.

### D-07: Shift of Tc without the configurational term

**Check.** Holding ∆E0 = 137.9 meV and removing Sconf moves the crossing from 125 to 115.8 K, matching −9 K and the 116 K of Fig. 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04
- Registry changes made in this phase: none
