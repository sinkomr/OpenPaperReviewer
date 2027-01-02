# Phase 3: Group C, Topology

### C-01: Topologically non-trivial, gapped

**Claim (verbatim).** "Together with DFT calculations, our data unambiguously confirm a topologically non-trivial band structure with gapped Dirac points" (p. 4; p. 12)

**Internal evidence.** Fig. 2c shows maxima near Λ1 and Λ2 at about −50 meV and a dip toward Y, with the change of slope expected where a light and a heavy band avoid each other. The occupied dispersion resembles the SOC curve of Fig. 2d. The paper also states (p. 7) that "The local conduction band minima at Γ and Λ are not detected in our experiments". So neither the gap at Λ nor the order of states above it is measured, and no invariant or boundary state is observed.

**Literature.** Topological order is established by boundary states, quantized response or a computed invariant tied to a verified band structure [C-017]. Quantized edge conduction at neutrality has been reported by transport [C-001], which supports the conclusion independently of these data. Earlier DFT predicts the same phase [C-011, C-012].

**Alternatives.** An avoided crossing below EF also occurs for a non-inverted gap between the same orbitals; the measured half of the spectrum does not distinguish them.

**Standard practice.** Topology from photoemission needs unoccupied states or surface/edge states (P-24). The word "unambiguously" requires that; the summary's "strong evidence" is closer.

**Defence.** The sentence rests on DFT as well as the data, p. 7 says the conduction minima are not seen, and p. 12 says only "strong evidence". The p. 4 sentence still says "unambiguously confirm", and DFT cannot turn unobserved conduction states into an observation, so the narrower p. 12 form is what stands.

**Strongest reading.** Together with DFT, the occupied bands give evidence consistent with the SOC-gapped, inverted Dirac structure it predicts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; p. 7; C-017
- **Would settle it:** Observe the conduction-band edge at Λ (electron doping with gate or alkali dosing) and show the gap and the orbital or spin character that the inversion predicts.
- **Summary:** Only occupied states are seen; gap and topology come from DFT, so the paper's own p. 12 wording, strong evidence, is what stands.

### C-02: Number of Dirac points

**Claim (verbatim).** "gapped Dirac points at 4 equivalent momenta on the Brillouin zone boundary" (p. 4)

**Internal evidence.** The points lie on the edge ky = ±π/b. (kΛ, π/b) and (kΛ, −π/b) differ by the reciprocal vector 2π/b and are one momentum. The distinct points are Λ1 and Λ2 (±kΛ), which is what Fig. 2c,d label and p. 7 calls "two symmetry-protected Dirac crossings".

**Literature.** Tang et al. describe two Dirac cones at Λ [C-001].

**Alternatives.** None.

**Standard practice.** —

**Strongest reading.** Two inequivalent Dirac points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c,d; p. 7; C-001
- **Would settle it:** Reword to two inequivalent points (four on the zone outline, identified in pairs).
- **Summary:** Opposite edges of the zone are the same points, so there are two inequivalent Dirac points, as the paper's own Λ1,2 notation shows.

### C-03: Avoided crossing at Λ

**Check.** The dispersion in Fig. 2c turns sharply near kx = ±0.055 Å⁻¹, as the SOC curve in Fig. 2d does. Intensity is asymmetric between Λ1 and Λ2, a matrix-element effect that does not move the band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** The kink is visible and matches the calculated hybridized band.

### C-04: Λ gap versus U

**Check.** Fig. S2c at Λ: valence and conduction edges near −38 and +31 meV (U = 0) and −53 and +55 meV (U = 2.5 eV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2c
- **Summary:** Reading Fig. S2c reproduces both values.

### C-05: Gap moves to Y

**Claim (verbatim).** "and moves to Y for U ≥ 4 eV" (p. 7)

**Internal evidence.** In Fig. S2c the U = 5 eV valence band has its single maximum at Y. The conduction minima for U = 4 and 5 eV remain near kx = ±0.05 Å⁻¹, and at Y the conduction band is far above the plot window. So the smallest direct gap does not sit at Y.

**Literature.** None needed.

**Alternatives.** The sentence may mean only the valence edge, or the avoided-crossing gap.

**Standard practice.** —

**Strongest reading.** The valence band maximum on the edge moves to Y at large U.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2c
- **Would settle it:** Tabulate direct-gap minimum position and value for U = 3, 4, 5 eV.
- **Summary:** The valence maximum moves toward Y, but the conduction minima stay near ±0.05 Å⁻¹.

### C-06: QSH state robust to U = 5

**Claim (verbatim).** "we find that the quantum spin Hall state of 1T-TaIrTe4 is robust in DFT+U up to at least U = 5 eV" (p. 7)

**Internal evidence.** Fig. S2 shows bands along three lines only. The methods describe no invariant calculation. A gap that stays open along those lines as U rises is suggestive, not a demonstration.

**Literature.** Z2 order of monolayer TaIrTe4 at U = 0 is predicted in earlier work [C-011, C-012]; none of it covers U = 5 eV.

**Alternatives.** A band closing elsewhere in the zone would change the invariant unnoticed.

**Standard practice.** Invariant versus U is standard.

**Strongest reading.** No gap closing is visible along ΓX, ΓY and SY up to 5 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; SI p. 15–17
- **Would settle it:** List the Z2 invariant (parity product at the four time-reversal momenta) and the full-zone minimum gap for each U.
- **Summary:** No topological invariant, parity analysis or edge calculation is shown or described.

### C-07: Global gap values

**Check.** Read from Fig. S2, the indirect gap is about 28 and 48 meV and the direct gap at Γ about 35 and 54 meV, each ±4 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a,c
- **Summary:** Consistent with Fig. S2 within the reading error of a few meV.

### C-08: Valley splitting agrees

**Check.** 7 − (−50) = 57 meV. The agreement is within a plausible ±5 meV but no uncertainty is given and the 7 meV is extrapolated (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, S2
- **Summary:** Agrees; the experimental number includes the extrapolated 7 meV and carries no uncertainty.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
