# Group E: DFT and tight binding

### E-01: DFT: enhanced DOS at 60 degree twin

**Claim (verbatim).** "Density functional theory calculations reveal an enhanced density of states near the Fermi level at 60◦ twin boundaries" (Abstract)

**Internal evidence.** Fig. 6h has about 0.013 states/(eV A^3) at E_F against near zero in 6f, 6g; Fig. S2c shows bands crossing E_F. Structural relaxation is not described, the longer 60 degree cell uses a different k-mesh, and only BiSbTe3 is computed.

**Literature.** Kim et al. [C-004] find in-gap states at the 60 degree twin of Bi2Te3 (their calculation without spin-orbit coupling).

**Alternatives.** Unrelaxed or strained bonds at the model boundary could create the states.

**Standard practice.** Relaxation and convergence statements (P-20).

**Strongest reading.** As a model result for the cell used, the claim stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6f-h, Fig. S2
- **Summary:** The computed cells show finite DOS at E_F for the twin and near zero for bulk and basal twin.

### E-02: computed 2D carrier density

**Claim (verbatim).** "with 2D carrier concentration in excess of 3 × 1013 cm−2" (Abstract)

**Internal evidence.** The text reads the value off Fig. 6h "in the bandgap" without an integration window, boundary area or sign. SI III gives no such step, so it cannot be recomputed. A metallic DOS does not by itself define a carrier number.

**Literature.** Kim et al. [C-004] give no areal density for their calculated boundary.

**Alternatives.** The value depends on the window and volume assigned to the boundary.

**Standard practice.** State the integration limits and area (P-14).

**Strongest reading.** The model boundary has states at E_F that could hold carriers. The stated magnitude is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p. 5; SI III
- **Would settle it:** The integration formula, limits and result per boundary area for the relaxed cell.
- **Summary:** The model boundary has states at E_F; the number 3.22e13 cm^-2 cannot be reproduced.

### E-03: agreement with Bi2Te3 reports

**Claim (verbatim).** "suggesting that the 60◦ twin boundaries contribute a 2D carrier density of 3.22 × 1013 cm−2 , consistent with earlier reports on Bi2 Te3 .16" (Sec. V, p. 5)

**Internal evidence.** No number from Ref. 16 is quoted.

**Literature.** Kim et al. [C-004] report bulk electron density rising with twin-boundary length (about 1 to 2e19 cm^-3) and mobility falling. They give no 2D density per boundary.

**Alternatives.** Not applicable.

**Standard practice.** Like-for-like comparison.

**Strongest reading.** Earlier work on Bi2Te3 found 60 degree twins act as electron sources.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** A stated conversion of Ref. 16 to areal density.
- **Summary:** Ref. 16 supports twin-related electrons qualitatively, not this number.

### E-04: transition to gapless surface states

**Claim (verbatim).** "We discuss the role of twin boundaries in facilitating a transition from a massive Dirac cone dispersion to gapless, topologically protected surface states." (Abstract)

**Internal evidence.** At lambda = 0 every hopping across the plane is removed, so the model consists of two open surfaces of a topological insulator, whose gapless states are expected. The plotted lambda = 0.6 and 0.4 cases are gapped with in-gap states. Nothing fixes lambda for a 60 degree twin, and the DFT cell of Fig. 6h is not mapped onto it.

**Literature.** Bulk-boundary correspondence: two domains with the same topological index do not require protected states at a coherent interface (general principle, no source opened).

**Alternatives.** A strongly coupled twin (lambda near 1), which the model itself shows as gapped. The metallic states of the DFT cell may be trivial.

**Standard practice.** A material-specific estimate of lambda (P-11).

**Strongest reading.** In a toy model, suppressing tunneling across a plane continuously produces in-gap states that become Dirac surface states when the two sides are disconnected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, SI IV
- **Would settle it:** A DFT-derived or STS-measured value of the coupling, or a spin-resolved band analysis of the twin cell.
- **Summary:** The model shows surfaces appear when the lattice is cut; no real twin is shown to be near that limit.

### E-05: generality of the model result

**Claim (verbatim).** "the conclusions discussed below are insensitive to these specific details and remain qualitatively robust for any topological insulator and any orientation of the twin boundaries" (SI IV, p. 13-14)

**Internal evidence.** Results are shown for one (100) plane and one parameter set on a cubic lattice; no variation is plotted.

**Literature.** The lambda = 0 limit follows for strong topological insulators; the intermediate behaviour is model dependent.

**Alternatives.** Orientation-dependent coupling in a rhombohedral lattice.

**Standard practice.** Show at least one other orientation or parameter set.

**Strongest reading.** The disconnected limit is general; the rest is shown for one case.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI IV
- **Would settle it:** Band plots for other parameters and orientations.
- **Summary:** Only one orientation and one parameter set are shown.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
