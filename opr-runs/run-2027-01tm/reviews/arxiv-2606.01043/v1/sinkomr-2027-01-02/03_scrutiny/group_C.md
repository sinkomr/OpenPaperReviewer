# Phase 3: Group C, Electronic-structure calculations

### C-01: Z2 invariant
**Claim (verbatim).** "The resulting parity inversion at the Z point yields the non-trivial topological invariant (1; 111)" (Sec. III A, Eq. 1)

**Internal evidence.** Product over Γ, Z, 3L, 3F = (−1)^7 (+1) = −1, so ν0 = 1. Each weak-index plane holds Z and three −1 points, so ν = (111). The parity table itself is not shown.

**Literature.** The criterion is that of Fu and Kane [C-005].

**Alternatives.** PBE can misorder bands in narrow-gap tellurides; no hybrid or meta-GGA check is made, and [32] is said to predict the opposite.

**Standard practice.** Tabulated parities, structural parameters used and a functional check (P-16). The direct gap at every k is asserted; Fig. 2b shows only L–Z–S.

**Strongest reading.** Within PBE+SOC with this structure the invariant is (1;111). It is a statement about the calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III A; C-005
- **Summary:** The stated parities (−1 at seven TRIM, +1 at Z) give (1;111) under the Fu–Kane formula, for this PBE calculation.

### C-02: SOC-driven inversion
**Claim (verbatim).** "Our DFT calculations reveal a clear spin–orbit coupling driven band inversion between the Sb-p and Te-p states" (Abstract; Sec. III A, Fig. 2a,b)

**Internal evidence.** With SOC, Sb-p weight appears in valence states near −0.25 eV at Z and the conduction minimum at Z is Sb-p. Without SOC, Sb-p weight already appears in a state near −0.45 eV at Z, so the projections alone do not show cleanly that SOC creates the exchange.

**Literature.** None cited.

**Alternatives.** Orbital mixing without an inversion.

**Standard practice.** Without-SOC parities or a SOC-strength scan would show that SOC drives it (P-16); this is a note, since C-01 carries the classification.

**Strongest reading.** SOC changes the order and character of states at Z, and the SOC calculation has the parity inversion of C-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; Sec. III A
- **Summary:** Fig. 2 shows mixed Sb-p and Te-p character exchanged near Z once SOC is on.

### C-03: Hole pockets
**Check.** Fig. 2b shows the valence band just reaching above E_F between L and Z. Section III B then moves E_F down by 0.33 eV to reach the measured density, so the unshifted pockets do not account for the transport.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Sec. III B
- **Would settle it:** the corrected statement with the supporting data.
- **Summary:** The computed pocket is tiny; the measured density needs the Fermi level 0.33 eV lower.

### C-04: Density match
**Check.** The energy is selected to give the measured density, so agreement follows by construction. It is a reasonable way to set the chemical potential, but is no independent support for the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Would settle it:** the corrected statement with the supporting data.
- **Summary:** The 0.33 eV shift is chosen to reproduce the Hall density, so the match is not a test.

### C-05: Hexagonal warping of the calculated contour
**Check.** Fig. 2e shows a hexagonal contour of radius about 0.09 Å^-1. It is drawn at the calculated E_F, 0.33 eV above the level the paper assigns to the samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The calculated central contour is a warped hexagon at the unshifted Fermi level.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
