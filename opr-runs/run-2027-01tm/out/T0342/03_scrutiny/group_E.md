# Phase 3: Group E, First-principles topology

### E-01: Trivial symmetry indicators

**Claim (verbatim).** "bulk α-Bi4I4 should be classified as a trivial insulator with vanishing symmetry indicators" (p. 7)

**Check.** [54] states that α-Bi4I4 has completely trivial symmetry indicators, citing the same screening works [C-006]; [C-004] reports trivial indicator invariants from its own calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006; C-004
- **Summary:** Independent works report trivial indicators.

### E-02: Spin Chern numbers ±2

**Claim (verbatim).** "The 𝑆𝑆𝑧𝑧± SCNs are obtained to be ±2 in the spin-resolved Wilson loop spectrum for all the 𝑘𝑘𝑧𝑧 planes, and the results for the 𝑘𝑘𝑐𝑐 = 0 and 𝑘𝑘𝑐𝑐 = 𝜋𝜋 planes are presented in Fig. 4k and l" (p. 9; Fig. 4k,l)

**Internal evidence.** Figs. 4k,l show Wilson-loop spectra whose flow, concentrated near k = 0 and 2π, is compatible with a winding of 2 at both planes. Other planes are not shown. **Literature.** The spin Chern number is defined where the projected spin spectrum PsP is gapped [C-007]; the spin gap is not plotted or quoted. Because the gap and Sz ≈ 0.93 for edge states suggest weak spin mixing, the result is plausible. **Strongest reading.** Cs = ±2 at kc = 0 and π within PBE. **Standard practice.** Plot the spin gap against kz (P-27).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4k,l; C-007
- **Summary:** The two planes shown carry Cs = ±2 within the paper's calculation.

### E-03: Classification as a non-symmetry-indicated 3D QSHI

**Claim (verbatim).** "Its topology originates solely from a nonzero 𝐒𝐒𝒛𝒛 spin Chern number for each 𝐤𝐤 𝒛𝒛 plane of the crystal and is realized in bulk α-Bi4I4 with trivial symmetry indicators" (Abstract)

**Internal evidence.** E-01 and E-02 support trivial indicators and Cs = ±2 at two planes. 'Each kz plane' needs the spin gap to stay open for all kz; it is not shown. Methods state neither spin–orbit coupling (implied by the spin texture) nor the structure used, and use only PBE. **Literature.** 'Each layer with Cs = 2 per cell' is the helical-HOTI layer construction of [C-007]; [54] calculates with a hybrid functional and calls α-Bi4I4 a higher-order TI with hinge states [C-006], which is compatible with gapped side surfaces plus nonzero Cs. [C-004] calls it trivial from indicators, not from spin Chern numbers. **Alternatives.** A functional or lattice-parameter change could alter the band inversion; untested. **Strongest reading.** Within PBE, α-Bi4I4 has trivial indicators and Cs = ±2 at kc = 0 and π.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4k,l, Methods; C-006; C-007
- **Would settle it:** Spin gap over all kz; repeat with a hybrid functional, SOC and structure stated
- **Summary:** Shown at two planes in one functional; the spin gap for all kz is not given.

### E-04: Edge spin polarization 0.93

**Claim (verbatim).** "the spin textures of the edge states in the bulk energy gap are almost aligned along ±𝑆𝑆𝑍𝑍 (0.93 × ℏ⁄2) with spin-momentum locking" (p. 9)

**Check.** Fig. 3a colours the two branches by the sign of Sz; the value 0.93 appears only in the text, with no figure, and the calculation it belongs to (monolayer or side surface) is not said.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** A plot of ⟨Sz⟩ along the edge bands
- **Summary:** The number is asserted without a plot.

### E-05: Size of the calculated side-surface gap

**Claim (verbatim).** "our first-principles calculations, which show a very tiny gap (~ 6 meV) opening on the (100) side surface" (p. 8; Fig. 4h,i)

**Internal evidence.** Fig. 4i marks about 6 meV at the anticrossing near Z̄, which is also the smallest gap over the surface zone as plotted. Along Γ̄–Ȳ the anticrossing is about 26 meV. Quoting 6 meV alone describes the minimum, not the coupling. **Literature.** ARPES finds the same pattern, about 40 and 5–7 meV [C-003]. **Strongest reading.** The minimum side-surface gap is about 6 meV; it reaches about 26 meV at kz = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4i; C-003
- **Would settle it:** Quote the gap against kz
- **Summary:** 6 meV is the minimum; Fig. 4i shows ~26 meV at kz = 0.

### E-06: Electric-field splitting of edge states

**Claim (verbatim).** "the 𝑧𝑧-directed electric field can easily split these edge states of opposite edges (Supplementary Note 7)" (p. 9)

**Check.** Only in Supplementary Note 7, not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Supplementary Note 7
- **Summary:** Evidence is unavailable.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
