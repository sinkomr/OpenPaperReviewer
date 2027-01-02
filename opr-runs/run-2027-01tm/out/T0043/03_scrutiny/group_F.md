# Phase 3: Group F, First-principles calculations

### F-01: The calculated Γ-Z crossing between different C4 representations is sh

**Claim (verbatim).** "First-principles calculations identify a symmetry-protected Weyl crossing with pronounced Berry curvature" (Abstract; Fig. 5c-e)

**Internal evidence.** Fig. 5c-e show a crossing at ≈0.125 eV between bands of different irreducible representations, dispersing in three directions with sign-changing Ω_z. Computational settings are in the missing supplement; chirality is not computed and the moment from DFT is not given (P-2, P-26).

**Strongest reading.** Within this DFT calculation, such a crossing exists about 0.13 eV above E_F; the paper itself warns its energy is uncertain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 5c-e
- **Summary:** The calculated Γ-Z crossing between different C4 representations is shown; chirality and computational details are not.

### F-02: Fig. 5f reads about 900-1000 at E_F; settings are unavailable

**Claim (verbatim).** "yield an intrinsic anomalous Hall conductivity of approximately 9.6 × 102 Ω−1 cm−1 at the calculated Fermi level" (Abstract; Fig. 5f)

**Internal evidence.** Fig. 5f gives ≈0.9 to 1.0×10^3 at E_F. The curve varies from about 800 to 1700 within 0.1 eV, and no convergence or U/functional test is shown (P-26).

**Strongest reading.** The stated value for this calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 5f
- **Summary:** Fig. 5f reads about 900-1000 at E_F; settings are unavailable.

### F-03: Order-of-magnitude agreement (factor 2) is compatible with, but does n

**Claim (verbatim).** "these calculations support a substantial intrinsic contribution to the anomalous Hall response in UPS" (p.6)

**Check.** 960/450 ≈ 2.1. σint varies steeply with energy (Fig. 5f). Compatible with intrinsic; not discriminating on its own (P-26).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** σint with correlation (DFT+U or DMFT) and a computed moment.
- **Summary:** Order-of-magnitude agreement (factor 2) is compatible with, but does not identify, an intrinsic origin.

### F-04: No calculation shows that the Weyl crossing contributes to σxy at E_F

**Claim (verbatim).** "The first-principles calculations provide a microscopic connection between the topological electronic structure and the anomalous Hall response" (Discussion, p.9)

**Internal evidence.** The crossing is ≈0.13 eV above E_F, and σint is the sum over occupied states of the whole zone in a metal with many bands at E_F (Fig. 5b). No k- or band-resolved decomposition is given; σint at the Weyl energy (≈1600) differs from that at E_F (≈950) without attribution (P-26).

**Literature.** The AHC is an integral of Berry curvature over occupied states [C-001].

**Strongest reading.** DFT gives an intrinsic AHC of the right order and, separately, a crossing above E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b,e,f; C-001
- **Would settle it:** Decompose σint(E_F) in k space and remove or gap the crossing's contribution.
- **Summary:** No calculation shows that the Weyl crossing contributes to σxy at E_F.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: splits or merges, or none: none
