# Group E: model

### E-01: model phase changes coincide with parity changes

**Check.** The Hamiltonian of Eq. (4) was diagonalized independently (16-state Fock space, 96-point δL grid). With the Fig. 4f parameters (U=5, t=2, Γ=0.5, δΓ=0.25) the sign of Ic(δR=0) - Ic(δR=π) is positive for even and negative for odd ground-state parity (at δL=δR=0) at all 2025 points of a 45×45 (εL, εR) grid on [-2U, U]; the same for the Fig. S6a set; for the S6b set 10 of 2019 points with modulation above 2% differ. The first-harmonic phase departs from 0 or π by up to 26° (65° for S6b), so the shift is not exactly π everywhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (4)-(7), Fig. 4f
- **Summary:** Independent diagonalization reproduces the parity-sign correspondence for the stated parameters.

### E-02: model reproduces the observed sequence

**Claim (verbatim).** "This theoretical calculation reproduces the sequence of π-phase shifts observed experimentally." (p. 5)

**Internal evidence.** Fig. 4f has four reversals as the total charge goes from 4 to 0 (spacings unequal, set by U and t). Fig. 4d has about four reversals in 40 mV. No mapping from Vg to ε, no fitted parameter and no overlay is given, and the parameters are chosen by hand. A nanotube orbital structure beyond one level per dot is not in the model.

**Literature.** Not applicable.

**Alternatives.** Any alternating sign would look like agreement at this level.

**Standard practice.** Compare positions and amplitudes on a common axis, with device parameters (P-14).

**Strongest reading.** The model gives alternating signs, qualitatively like the data. The paper says the model is not quantitative (Methods C).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d,f, Methods C
- **Would settle it:** an overlay using independently measured U, Γ and t.
- **Summary:** Agreement is qualitative alternation only, with no gate-to-energy mapping.

### E-03: parameters and axis of Fig. 4f

**Claim (verbatim).** "the two dot energies are swept together, ϵL = ϵR = ϵ, mimicking the action of the global back-gate in device B" (p. 7)

**Internal evidence.** Eq. (4) with these parameters is particle-hole symmetric about ε = -U/2: diagonalization gives total charge 2 for -U < ε < 0, charge 4 below about -1.4U and 0 above about 0.4U, as Fig. S6 also places (1,1) around -U/2. Fig. 4f shows charge 2 for 0 < ε < U and 4 and 0 below -0.4U and above 1.4U: the same pattern shifted by +U.

**Literature.** Not applicable.

**Alternatives.** A different sign or offset convention for ε in the plot.

**Standard practice.** One convention for Eq. (4) and all figures (P-7).

**Strongest reading.** The calculation is right up to the label of the energy axis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (4), Figs. 4f, S6
- **Would settle it:** the plotting script's definition of the axis.
- **Summary:** The Fig. 4f energy axis is offset by U from the Hamiltonian as written.

### E-04: two pairing regimes

**Check.** The parameter sets in the Fig. S6 caption differ in Γ, t and U, not in Γ alone, which "relative to t and U" allows. Diagonalization reproduces the qualitative difference between the two diagrams.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Summary:** The two qualitative stability diagrams follow from the stated parameters.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
