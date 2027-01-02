# Group E: Quantization and interpretation

### E-01: Expected quantized value

**Claim (verbatim).** "the multifold node at Γ carries 𝐶 = ±2 (depending on enantiomer), and a finite photon-energy window in which only the Γ-point transitions contribute therefore yields" (Methods, p. 18; Results p. 5; Fig. 1b)

**Internal evidence.** The paper states on p. 5 that spin-orbit coupling splits the node into a fourfold fermion carrying Chern number +4 at the Fermi level, that the splitting is tens of meV, and that photon energies are an order of magnitude larger. In that limit the trace sums over both spin copies of the spin-1 (C = 2) fermion, giving 4. Eq. (M2) sums over bands with no spin-degeneracy factor, and the plotted bands (Figs. 1d, 4a, 4c) show no spin-orbit splitting.

**Literature.** Ni et al. on RhSi [C-003]: 'taking into account spin-degeneracy, the CPGE is expected to be quantized to a Chern number of four'. Rees et al. [C-002]: the total Berry flux at Γ is 4. Chang et al. [C-001]: the Γ photocurrent saturates at four times the Weyl value. Ni et al. on CoSi [C-004]: 'When spin degeneracy is accounted for, the total charges at the two modes are ±4'. The review by Le and Sun [C-007] treats RhSi's Γ fermion as charge ±4 (same group as C-010). One opposing statement: the supplement of Cochran et al. [C-008] reports a +2 plateau for Rh1−xNixSi from the same formula, without stating its spin treatment; that study also quotes per-band chiral charges C = (2, 2), so it is probably counting per spin.

**Alternatives.** A convention in which β0 or β is normalized per spin would give 2, but the paper defines β0 = πe³/h² and a physical current, which includes both spins.

**Standard practice.** P-16 not met.

**Strongest reading.** C = 2 is the per-spin charge of the spinless threefold model. It is not the value a measured current should reach.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Results p. 5, Eq. (M2); C-001; C-002; C-003; C-004
- **Would settle it:** A spin-orbit-coupled (or spin-degeneracy-counted) calculation of Tr[β] for the doped compound, with the normalization written out.
- **Summary:** With spin counted the Γ-node charge is 4 (trace 4β0), as the cited RhSi and CoSi papers and the paper's own p. 5 sentence state, not 2.

### E-02: Observation of quantized CPGE

**Claim (verbatim).** "Here we observe a quantized circular photogalvanic effect in the chiral topological semimetal Rh0.95Ni0.05Si." (Abstract; Conclusion)

**Internal evidence.** The case rests on a plateau height near 2 and on its flatness between two edges. The height is set by the τ fit (D-02). The comparison value omits spin (E-01). The flatness concerns Tr[β]τ and assumes constant τ (D-04).

**Literature.** Neither earlier RhSi experiment found quantization [C-002, C-003]; Ni et al. anticipate that raising E_F and lengthening the lifetime would be needed [C-003], which makes the doped crystal a well-chosen test.

**Alternatives.** A flat βτ arises for any linear-dispersion interband response with constant τ, whatever its absolute coefficient; other bands or a non-quantized weight would change the height, which is the quantity not measured.

**Standard practice.** Quantization needs an absolute value with an uncertainty, obtained without the theory under test (P-7, P-13); neither is present.

**Strongest reading.** Helicity-odd THz emission from Ni-doped RhSi with a flat theory-scaled spectrum between 2000 and 5300 nm and no signal at 6000 nm. That is consistent with Γ-node transitions; it does not show a quantized value.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02, E-01
- **Basis:** paper: Results p. 5, Fig. 3; C-002; C-003
- **Would settle it:** An absolute Tr[β] with independent τ, compared with 4β0.
- **Summary:** The absolute magnitude is fixed by theory and is compared with 2 where 4 is expected; the flat shape alone does not show quantization.

### E-03: Exclusion of conventional mechanisms

**Claim (verbatim).** "However, no single mechanism simultaneously pins the response to the near-quantized magnitude set by the topological charge, imposes sharp spectral boundaries, and enforces helicity-odd symmetry." (Results, p. 6)

**Internal evidence.** Of the three features, magnitude is not independent (D-02). Helicity-odd symmetry and spectral edges are shared by any CPGE from interband transitions with Pauli blocking, quantized or not.

**Literature.** Undoped RhSi shows helicity-odd emission with a sharp edge and no quantization [C-002, C-003].

**Alternatives.** Non-quantized CPGE from a flat, doped-band response is not excluded.

**Standard practice.** P-5: alternatives to quantization are not tested by measurement.

**Strongest reading.** The signal behaves as an interband CPGE with a finite window (given the axis correction in C-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Results p. 6; C-002
- **Would settle it:** An independent absolute magnitude.
- **Summary:** The 'pinned magnitude' is produced by the τ fit, so it excludes no alternative.

### E-04: Spin-orbit origin of the excess

**Claim (verbatim).** "Nevertheless, these residual spin-orbit effects enter indirectly, through the orbital and spin texture of the multifold wavefunctions, leading to the observed enhancement of 𝐶./0 ." (Results, p. 5)

**Internal evidence.** The next section is said to reproduce the excess, but neither Methods nor Fig. 4 states that spin-orbit coupling was included; the bands show no splitting. No decomposition isolates a spin-orbit term. C_exp and the calculation also differ by 0.22.

**Literature.** Flicker et al. and Le and Sun [C-006, C-007] attribute departures from quantization to several things, including band curvature and other bands.

**Alternatives.** Quadratic band terms, calibration or τ error.

**Standard practice.** P-16.

**Strongest reading.** The calculated plateau is slightly above 2 for an unstated reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 5, Fig. 4
- **Would settle it:** Calculated Tr[β] with spin-orbit coupling on and off.
- **Summary:** No calculation with and without spin-orbit coupling is shown, and the plotted bands show none.

### E-05: One node, two observables

**Claim (verbatim).** "Its monopole charge dictates the plateau magnitude, while the Pauli blocking of the same transitions that build the plateau sets its cutoff." (Introduction, p. 4)

**Internal evidence.** The cutoff between 207 and 234 meV fits a node about 0.2 eV deep (B-02). The magnitude is fixed by the τ fit (D-02), so there is only one independent observable from the pair.

**Literature.** Pauli blocking of Γ transitions below the node depth follows from [C-001, C-003].

**Alternatives.** As in C-05.

**Standard practice.** P-7.

**Strongest reading.** The long-wavelength edge is consistent with Pauli blocking of the transitions that carry the calculated plateau.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 5, Fig. 3
- **Would settle it:** Independent magnitude; cutoff tracked against doping.
- **Summary:** The cutoff is consistent with Γ-node Pauli blocking; the magnitude is not an independent observable.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
