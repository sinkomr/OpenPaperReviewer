# Group E: Molecular-field exchange model

### E-01: Two-neighbour model forces θCW = −3TN

**Check.** With J3 = 0, Eqs. (4)-(5) give TN = 10.5(2j1 + 4j2) and θCW = −10.5(6j1 + 12j2) = −3TN; recomputed. The structure factors γ1 = γ2 = −1/3, γ3 = 1 for k = (0, 1/2, 1/2) were recomputed from cos(π(δy + δz)) over the 6, 12 and 8 neighbours and agree with Eqs. (A6)-(A9). The general MFT form (A1)-(A3) matches Johnston (C-001).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: J3 = −0.00842 meV and J1 + 2J2 = 0.15507 meV

**Check.** Recomputed: TN/10.5 = 4.380952, |θCW|/10.5 = 10.015238; 3 × (A15) − (A16) gives −32 j3 = 3.127619, so j3 = −0.097738 K = −0.008422 meV; then j1 + 2j2 = (4.380952 + 8j3)/2 = 1.799524 K = 0.15507 meV. Correct. No uncertainty is given (P-3, P-4): j3 = −(3TN − |θCW|)/336, so ±1 K in TN and ±5 K in θCW move j3 by about ±0.017 K, ±18% (in quadrature). Values hold within the molecular-field model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: J3 is ferromagnetic

**Check.** Within the model J3 < 0 exactly when |θCW| < 3TN, i.e. f < 3. With f = 2.29 the margin (3TN − |θCW| ≈ 33 K) is larger than plausible errors in TN (44-46 K in the literature, C-006) and θCW, so the sign is robust within MFT. Whether MFT is adequate is a separate question that the paper flags ("phenomenological estimates").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: C-type favoured over G-type when J1 − 4J2 + 4J3 < 0

**Check.** Recomputed from Eq. (B1): JC = −2J1 − 4J2 + 8J3, JG = −6J1 + 12J2 − 8J3, and JC < JG reduces to J1 − 4J2 + 4J3 < 0; substituting gives j2 > 0.23476 K and, with j1 > 0, j2 < 0.89976 K (Eq. 7 prints 0.23475, Eq. B7 0.23476, a rounding difference). Only G-type is compared; a check made here shows C-type is also below A-type (JA = 2J1 − 4J2 − 8J3, so JC < JA when J1 > 4J3, always true for J1 > 0 > J3) and below ferromagnetic order, so the conclusion is not weakened by the omission. Incommensurate wavevectors were not checked by the paper or here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: The J1-J2-J3 MFT gives a consistent description

**Claim (verbatim).** "The molecular-field analysis incorporating competing nearest-, next-nearest-, and third-nearest-neighbor exchange interactions (J1, J2, and J3) provides a consistent phenomenological description of the experimentally determined characteristic magnetic temperatures and the reported C-type antiferromagnetic ground state." (Abstract)

**Internal evidence.** The algebra is correct (E-01 to E-04). Three parameters are fitted to two numbers, so consistency is guaranteed by construction and is not a test of the model; the paper states this ("only two independent constraints on the three exchange parameters"). The claim is worded as "phenomenological" and "consistent", which is what is shown. The "reported C-type" structure rests on [17], whose k = [1/2, 1/2, 0] is equivalent to (0, 1/2, 1/2) under cubic symmetry (C-006).

**Literature.** C-001 for the MFT formalism; C-006 for the structure.

**Alternatives.** Any multi-shell model with at least three parameters would be equally "consistent"; the paper does not claim uniqueness.

**Standard practice.** Independent exchange constants (inelastic scattering, high-field magnetization, DFT mapping) would turn the description into a test (P-47); optional for the claim as worded.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (4)-(9), App. A, B; C-001; C-006

## Group E summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (C-03)
- Registry changes made in this phase: none
