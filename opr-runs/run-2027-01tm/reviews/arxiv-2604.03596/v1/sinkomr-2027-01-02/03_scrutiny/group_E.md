# Group E: First-principles calculations

### E-01: computed octahedral rotation

**Check.** The rotation is read from a relaxed slab, shown in Fig. 5b. The cell uses LFO a = 5.56, b = 5.67 Å, whereas films on STO have a·√2 = 5.52 Å both ways (and the quoted bulk LFO b is 5.565 Å). CIFs are not available. The number holds for that cell, not demonstrably for the strained film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 8
- **Would settle it:** Relax with in-plane constants fixed to STO.
- **Summary:** Computed for a cell that is not at the STO strain state.

### E-02: Nb displacement and screw axis

**Check.** The 0.46 Å shift and the screw axis along b are properties of the relaxed coordinates, which are in CIF files that were not supplied. Fig. 5c,d do not allow them to be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Supply the CIFs and the symmetry analysis.
- **Summary:** Coordinates not available.

### E-03: Weyl semimetallic phase from strain and interface

**Claim (verbatim).** "interfacial lattice distortions in the SNO layer that drive the emergence of a twofold degenerate Weyl semimetallic phase protected by screw axis lattice symmetry" (Abstract; Sec. III D, p. 10, Fig. 5)

**Internal evidence.** Heterostructure bands show crossings among many bands. The Weyl analysis is done on a separate bulk SNO crystal that repeats the interfacial distortion in every cell, which is not the bilayer. The slab cell is not strained to STO: with √2·3.905 = 5.52 Å, the cell used (5.56 × 5.67 Å) is 0.7 % and 2.7 % larger, and relative to cubic SNO (5.69 Å) is compressed only 2.2 % and 0.3 %, against 2.9 % in both directions experimentally. The touching at (0.5, 0.16, 0) is ≈ 0.2 eV above E_F; a gap plot on a 0.01 eV scale is shown and no topological charge is computed.

**Literature.** A Weyl node is defined by a nonzero Berry flux (chirality) around an isolated two-fold touching [C-005]. Ok et al. report a Dirac (not Weyl) state in strained SNO/STO [C-003].

**Alternatives.** A small gap or a nodal line would give similar peaked curvature.

**Standard practice.** P-14, P-15.

**Strongest reading.** A hypothetical bulk SrNbO3 with this distortion has a near or actual two-band touching ≈ 0.2 eV above E_F.

**Reply considered.** Layer-projected bands (Fig. S9, unavailable) are said to place W1 in the interfacial layer, which motivates the surrogate cell. That cell repeats the interfacial distortion in every layer and still has no computed charge.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 8–10, Fig. 5; C-005
- **Would settle it:** Chern number on a closed surface around the point, computed for an STO-strained interface cell.
- **Summary:** No Weyl phase is shown for the strained bilayer.

### E-04: Berry curvature confirms a node

**Claim (verbatim).** "This is further confirmed by Berry curvature calculations, which show opposite sign Berry curvature peaks for the upper and lower band characteristic of a Weyl node." (Abstract; p. 9-10, Fig. 5f,h)

**Internal evidence.** Fig. 5h shows sharp Ω peaks of opposite sign for the upper and lower bands.

**Literature.** Opposite curvature for the two bands of a nearly degenerate pair follows from the two-level form of Eq. (6) whether the gap is zero or small (calculation: the numerator changes sign when n and n′ are exchanged, the denominator does not). Chirality is the flux through a closed surface [C-005].

**Alternatives.** A gapped avoided crossing gives the same two-band sign pattern.

**Standard practice.** P-14.

**Strongest reading.** Curvature is concentrated at ky ≈ ±0.14 (the text says ±0.16).

**Reply considered.** The text says the bands touch at a single point (p. 9, Fig. 5f,g). A gap plot at finite resolution does not distinguish a touching from a small gap; the sign pattern of Ω adds nothing to that distinction.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 5h; C-005
- **Would settle it:** The chirality of each node.
- **Summary:** The sign pattern shown also occurs for a gapped crossing.

### E-05: W1 and W2 as a pair

**Claim (verbatim).** "Together, they create a Weyl pair with exactly opposite Berry curvatures" (Sec. III D, p. 10, Fig. 5g,h)

**Internal evidence.** Fig. 5h shows the upper-band Ω negative at −ky and positive at +ky, that is, odd in k, and the paper states no time-reversal breaking was included. W1 (0.5, 0.16, 0) maps to (0.5, −0.16, 0) by k → −k plus a reciprocal vector.

**Literature.** With time reversal, a node at k0 implies one at −k0 with the same chirality, so there must be at least four [C-005]. W1 and W2 therefore cannot be an opposite-chirality pair that closes the count.

**Alternatives.** Only if the calculation broke time reversal, which the text denies.

**Standard practice.** P-14.

**Strongest reading.** W1 and W2, if they are nodes, are time-reversal partners with equal chirality.

**Reply considered.** The curvatures are indeed opposite, as time reversal requires. The claim also calls the two points a Weyl pair, which the paper (p. 2) defines as opposite chirality; the missing partner nodes are needed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 9–10, Fig. 5h; C-005
- **Would settle it:** List all nodes with their chiralities.
- **Summary:** Time-reversal partners have equal chirality, so these two are not a Weyl pair.

### E-06: computed anomalous Hall conductivity

**Check.** The value is reported without a plot. The unit ħ/e Ω⁻¹ cm⁻¹ belongs to a spin Hall conductivity; an AHC is in Ω⁻¹ cm⁻¹, and the printed prefactor (−e/NV_c) lacks e/ħ. As a statement that the computed effect is very small it can be taken at face value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Correct formula and units; show AHC against energy.
- **Summary:** Smallness reported, with wrong units and prefactor.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
