# Group A

### A-01: Half-photon minimum

**Check.** Standard Caves limit [C-001, C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** Textbook limit; confirmed in two opened sources.

### A-02: Phase-preserving noise expression

**Claim (verbatim).** See registry A-02.

**Internal evidence.** Dividing Eq. 5 by G_s with G_i = G_s as the text states gives 1/4 + n_th + (γ/κ) terms; Eq. 6 as printed, with the factors (1 − 1/G_s) and (1 − 1/2G_s), follows only for G_i = G_s − 1. Eq. 4 writes b_in(ω_i) where b_in(ω_s) is meant, and Eq. 5 has an unbalanced parenthesis.

**Literature.** Ref. 8 [C-003] gives the same structure.

**Alternatives.** None: algebra.

**Standard practice.** P-15.

**Strongest reading.** The large-gain limit used with the data (1/4 + γ/2κ in quadrature units) is correct.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. 4-6
- **Would settle it:** State G_i = G_s − 1 and correct Eq. 4.
- **Summary:** Eq. 6 assumes G_i = G_s − 1 although the text says equal gain.

### A-03: Noiseless limit of phase-sensitive gain

**Check.** Eq. 10 vanishes for n_th, γ → 0; the opened degenerate-amplifier paper states the same [C-003]. The γ/κ (G_PS+1) term in Eq. 9 drops a cross term that vanishes relative to G_PS at large gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; paper: Eq. 10
- **Summary:** Eq. 10 and established theory.

### A-04: Source vacuum taken as ħω/4

**Claim (verbatim).** See registry A-04.

**Internal evidence.** The quadrature vacuum variance is 1/4; Eqs. 9-10 divide the amplified-quadrature variance by G_PS = 4G_s, so ħω/4 = 72 mK is the vacuum noise per unit coherent-tone gain. Fig. 3c draws this line. Eq. 11 and the text on p. 5 give T_Q = ħω/2 = 144 mK without saying that the phase-sensitive budget uses ħω/4 instead (noted under B-03).

**Literature.** Refs. 8 and 28 refer phase-sensitive noise to the degenerate (quadrature) gain against 1/4 photon [C-003, C-005]; ref. 27 likewise writes the output along the amplified quadrature as 4G_1 times the input-referred noise [C-006].

**Alternatives.** Referring to the noise gain of both sidebands, as a broadband hot-load Y-factor would, doubles every phase-sensitive temperature. That is a different quantity, not the one the paper defines.

**Standard practice.** P-19.

**Strongest reading.** ħω/4 is the vacuum-limited noise for a tone at exactly ω_p/2 with optimum phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 9-10, Fig. 3c; C-003; C-005
- **Summary:** Standard single-quadrature vacuum, consistent with Eqs. 9-10 and with refs 8 and 28.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
