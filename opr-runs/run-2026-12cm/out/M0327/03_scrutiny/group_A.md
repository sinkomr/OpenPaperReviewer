# Phase 3: Group A, Material, structure and calculations

### A-01: ambient properties of EuCd2P2

**Check.** The abstracts of [25] and [26] and the introduction of [31] report antiferromagnetic order at 10.6-11.5 K with a large resistance peak above it [C-003, C-006, C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ambient antiferromagnetism near 11 K and CMR are reported by the sources whose abstracts were read.

### A-02: no structural transition in XRD

**Claim (verbatim).** "High-pressure X-ray diffraction reveals no structural transition" (Abstract; Results, p6)

**Internal evidence.** Fig S3a shows continuously shifting reflections to about 7 GPa in two media; Fig S3b shows a monotonic V/Z to 15 GPa. The data are at room temperature, which the S3 caption and Note 5 say; the abstract and Results do not.

**Literature.** No external source is needed for what the patterns show.

**Alternatives.** A low-temperature structural or isostructural change would not be seen at 300 K. A subtle isostructural anomaly would need lattice parameters with error bars; only V/Z is plotted.

**Standard practice.** Le Bail volumes without uncertainties or an equation-of-state fit (P-2). Adequate for the statement that no symmetry change is seen.

**Strongest reading.** No crystallographic symmetry change at 300 K over the pressures measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks move smoothly and V/Z is monotonic in room-temperature XRD.

### A-03: structure stays smooth where transport is anomalous

**Claim (verbatim).** "The anomalous transport therefore develops within a smoothly evolving crystallographic structure, with no evident pressure-induced structural transition over the measured range." (Results, p6)

**Internal evidence.** Methods and the Fig S3 caption state room temperature. The transport anomaly and the loops are at about 16-80 K.

**Literature.** Not applicable.

**Alternatives.** Magnetostructural distortion on cooling, not probed.

**Standard practice.** Low-temperature XRD would be needed to speak of the structure in which the effect occurs.

**Strongest reading.** The pressure evolution of the room-temperature structure is smooth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig S3 caption; Methods p9
- **Would settle it:** Powder XRD at 20-40 K at 4.5-6 GPa.
- **Summary:** Diffraction is at 300 K; the anomalous transport is at 16-80 K.

### A-04: FM and A-AFM enthalpy crossing

**Claim (verbatim).** "Compression tunes the energy difference between the A-type antiferromagnetic and ferromagnetic configurations, which cross near 2 GPa as the interlayer coupling Jout changes sign" (Results, p6; Fig 6)

**Internal evidence.** Fig 6b: FM minus A-AFM goes from +0.10 meV/atom at 0.8 GPa to 0.00 at 2 GPa and -0.32 at 14.9 GPa (+-0.02, plot). Jout changes sign in the same interval.

**Literature.** A comparable A-AFM to FM change near 2 GPa is reported for EuCd2As2 [C-007].

**Alternatives.** The crossing pressure depends on U, functional and k mesh; no variation is shown (P-15).

**Standard practice.** Convergence and U-dependence tests would be expected for differences of 0.1 meV/atom. The claim is only about the calculation as set up.

**Strongest reading.** Within r2SCAN+U (U = 4 eV), the two collinear orders cross near 2 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The computed curves cross at about 2 GPa and Jout changes sign between 0.8 and 2 GPa.

### A-05: closely competing FM and AFM configurations

**Claim (verbatim).** "first-principles calculations show closely competing ferromagnetic and antiferromagnetic configurations" (Abstract)

**Internal evidence.** Fig 6b: |H(FM) - H(A-AFM)| is at most 0.32 meV/atom; C- and G-type orders are 0.7-1.4 meV/atom higher.

**Literature.** An independent calculation for stoichiometric EuCd2P2 gives FM 0.29 meV per formula unit above A-AFM at ambient pressure [C-004], about 0.06 meV/atom, consistent in sign and scale.

**Alternatives.** Small differences may be within functional and U uncertainty; that would not remove the near degeneracy.

**Standard practice.** No convergence test (P-15); not decisive for the qualitative statement.

**Strongest reading.** As written, for the two orderings with ferromagnetic layers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** FM and A-AFM lie within 0.32 meV/atom at all pressures computed.

### A-06: near-degeneracy created by pressure

**Claim (verbatim).** "They establish that pressure tunes EuCd2 P2 into a regime where several magnetic configurations are nearly degenerate" (Results, p6)

**Internal evidence.** Only FM and A-AFM are within 0.1 meV/atom; their splitting is +0.10 meV/atom at 0.8 GPa and -0.11 at 5.9 GPa, the same size. The paper itself says the calculations do not explain the onset above 4.5 GPa.

**Literature.** At ambient pressure [C-004] finds the same two orders 0.29 meV per formula unit apart.

**Alternatives.** Near-degeneracy may be a property of the compound at any pressure, so it does not by itself account for a pressure onset.

**Standard practice.** The comparison needed is the trend of the splitting through 4.5 GPa, which is shown and is featureless.

**Strongest reading.** FM and A-AFM are nearly degenerate over 0.8-6 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig 6b
- **Would settle it:** State the narrower result: FM and A-AFM remain within 0.1 meV/atom from 0.8 to about 6 GPa.
- **Summary:** Two orders, not several, are nearly degenerate, and they already are at 0.8 GPa, where no loops appear.

### A-07: plotted exchange constants

**Claim (verbatim).** "Density-functional-theory calculations of the in-plane (Jin ) and out-of-plane (Jout ) Ising couplings between Eu2+ ions, plotted as JS 2" (Fig 6a caption)

**Internal evidence.** With the paper's model (six in-plane, two out-of-plane neighbours) and 5 atoms per Eu, E(FM)-E(A) = -2 Jout S^2/5 per atom and E(G)-E(A) = 4 Jin S^2/5 per atom. At 5.9 GPa the plotted Jin S^2 = 13 and Jout S^2 = 4.2 microeV give -1.7 and 10 microeV/atom; Fig 6b shows about -110 and 1000 microeV/atom. The plotted values are closer (within a factor of about 2-3) to J with S^2 = 49 divided out, which would make the axis label wrong.

**Literature.** Not applicable.

**Alternatives.** A different normalization of the Hamiltonian; none is stated that would give a factor near 100.

**Standard practice.** The fit formula should be given.

**Strongest reading.** The sign change of Jout and Jin > Jout hold; the magnitudes as labelled do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 6a, Fig 6b, Methods p11
- **Would settle it:** State the Hamiltonian and normalization used to get J from the total energies and correct the axis.
- **Summary:** The plotted JS2 (a few microeV) are 60-100 times too small to give the enthalpy differences of Fig 6b.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
