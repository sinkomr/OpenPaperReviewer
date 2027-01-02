# Phase 3: Group F, Topology and relation to literature

### F-01: Earlier NbIrTe4 transition between 4 and 12 GPa

**Claim (verbatim).** "Previous high-pressure studies on NbIrTe4 revealed evidence for an electronic phase transition between 4 and 12 GPa, characterized by a reconstruction of the Fermi surface and a change from multiband to hole-dominated conduction [21, 22]." (Sec. I, p.2)

**Internal evidence.** Background.

**Literature.** [C-002]: electronic transition at about 12 GPa. [C-003]: Hall sign change at 4.1 GPa and a structural Td to 1T' transition near 2 GPa.

**Alternatives.** Not applicable.

**Standard practice.** Report the structural claim of [22].

**Strongest reading.** Earlier work reports a change of dominant carrier between 4 and 12 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Mention the 1T' report and say why it does or does not apply.
- **Summary:** The Hall results are there, but [22] ties them to a structural Td to 1T' transition near 2 GPa, which the paper does not mention.

### F-02: Linear conductivity at 1.5 GPa

**Claim (verbatim).** "While the low-energy optical response of TaIrTe4 at 1.5 GPa reproduces the linear-in-frequency dependence observed at ambient pressure" (Sec. IV, p.9)

**Internal evidence.** σ1 of TaIrTe4 at 1.5 GPa reads 1378, 1451, 1494, 1537, 1543 Ω-1cm-1 at 200, 250, 300, 450, 600 cm-1, and p.5 calls it 'relatively constant'. The Drude-subtracted σ1,inter of Fig. 4(e) does rise from 170 to about 450 cm-1, but its slope comes from the subtracted Drude tail.

**Literature.** [C-001] saw a linear interband part between 15 and 35 meV (about 120-280 cm-1) at 5 K after subtracting a narrow Drude term; this experiment starts at 170 cm-1 at 300 K.

**Alternatives.** Shape set by the Drude subtraction.

**Standard practice.** Fit a line to σ1,inter with stated Drude parameters and uncertainty (P-9). (P-8, P-9)

**Strongest reading.** The Drude-subtracted σ1,inter (Fig. 4(e)), which is the quantity Sec. III A compares with [43], rises with frequency between 170 and about 400 cm-1 for the fitted Drude term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Sec. III A; C-001
- **Would settle it:** Show σ1,inter below 40 meV with the uncertainty from the Drude parameters.
- **Summary:** The Drude-subtracted conductivity rises below 400 cm-1, but measured σ1 is nearly flat and the slope depends on the subtracted Drude term.

### F-03: Plateau supports nodal lines

**Claim (verbatim).** "The emergence of this flat, plateau-like response, which extends up to the diamond absorption edge in TaIrTe4 , aligns strongly with the theoretical predictions of dispersive nodal lines coexisting with Weyl points in this material family [8, 11, 58]." (Sec. IV, p.9)

**Internal evidence.** The plateau at 13 GPa is from about 600 cm-1 up. The paper's DFT σ1 has a peak near 0.25 eV (about 2000 cm-1) instead of a plateau and no nodal-line contribution is separated. Derivation by the review: a nodal line lying an energy Δ from EF contributes interband absorption only above about 2Δ (untilted, Pauli blocking); [C-006] places the ambient nodal lines about 67 meV below EF, which gives an onset near 134 meV (1080 cm-1), above where the plateau begins. Tilt, dispersion along the line and pressure shifts can change this.

**Literature.** [C-006] predicts the nodal lines; [C-007] shows linear σ1 from gapped nodal lines in NbAs2, so the shape alone does not identify one.

**Alternatives.** Overlapping broad interband transitions (L1, L2 in the fit).

**Standard practice.** Calculate σ1 restricted to nodal-line states (P-12). (P-5, P-12)

**Strongest reading.** The high-pressure σ1 has a flat region, which nodal-line states could contribute to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 7; C-006; C-007
- **Would settle it:** Band- and k-resolved DFT σ1 for TaIrTe4 under pressure with spin-orbit coupling.
- **Summary:** A plateau in one σ1 spectrum is not specific to nodal lines, and no nodal-line conductivity is calculated.

### F-04: Plateau level indicates longer nodal lines

**Claim (verbatim).** "the increase in the plateau level suggests an elongation of the nodal lines, consistent with the predicted expansion of nodal loops in TaIrTe4 under hydrostatic pressure [8]." (Sec. IV, p.9)

**Internal evidence.** σ1 at 1500 cm-1 rises in TaIrTe4 (1897 to 2320) and in NbIrTe4 (1573 to 2000). Velocities and all other interband channels also change. Suggestion wording is used.

**Literature.** [C-006] Fig. 4(b) does show larger loops under volume compression.

**Alternatives.** General interband enhancement.

**Standard practice.** Decompose the conductivity.

**Strongest reading.** The prediction of larger loops under compression is as cited.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,d); C-006
- **Would settle it:** Nodal-line-resolved conductivity versus pressure.
- **Summary:** The conductivity above 800 cm-1 rises in both compounds and in DFT for reasons not tied to nodal-line length.

### F-05: Weyl points survive compression

**Check.** [21] states that Weyl points survive volume compression and that holes dominate at large compression. Evidence: ref. [21].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [21] states that Weyl points survive volume compression and that holes dominate at large compression.

### F-06: Nodal loops expand under compression

**Check.** Fig. 4(b) of [8] shows larger loops at negative volume change, although its text stresses unchanged topology. Evidence: refs. [8], [10].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(b) of [8] shows larger loops at negative volume change, although its text stresses unchanged topology.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
