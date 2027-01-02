# Group F: Calculations

### F-01: LAF ground state with 19.0 meV gap

**Claim (verbatim).** "We find that the LAF phase is the ground state at Δ = 0, with a quasiparticle gap of 19.0 meV at K/K’ and 15.35 meV globally" (p.12)

**Internal evidence.** A stated Hartree–Fock result for ε = 27 on a 2001×2001 mesh. The gap depends directly on ε; no sensitivity or reason for 27 is given. Code is not available.

**Literature.** Other mean-field work also finds LAF for pentalayer [C-010].

**Strongest reading.** The result of this calculation with these parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Accepted as a computed result for the stated ε; its dependence on ε is taken up in F-03.

### F-02: first-order LAF–LPI transition

**Check.** Fig. 4b shows the discontinuity at Δ ≈ 8.7 meV. The paper says its data do not test the order of the transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A model result, stated as such.

### F-03: calculation reproduces the key experimental findings

**Claim (verbatim).** "The calculated absorbance map in Fig. 4b reproduces the key experimental findings." (p.12)

**Internal evidence.** Qualitative match: one feature at Δ = 0, two branches moving down and up, a blue-shifting single branch at large Δ. The Δ = 0 energy (about 18 meV in Fig. 4b, 19.0 meV gap) is near 21 meV, but ε = 27, far above the hBN value of a few units, is not justified or varied, so the energy agreement is not a test. Δ is not mapped to D, so branch slopes are not compared. The D = 0 shoulder (D-03) has no counterpart in the direct-transition spectrum.

**Alternatives.** An LPI-domain model would reproduce the two branches too (E-02).

**Weight.** The paper limits the comparison to resonance energies and their evolution (p.12) and states that no one-to-one D-to-Δ mapping is imposed (Methods). The qualitative pattern, which is what the conclusion uses, stands; the unexplained ε calls for a caveat.

**Standard practice.** Show dependence of gap and map on ε and broadening, and compare slopes through a stated screening model (P-21, P-26).

**Strongest reading.** The calculation reproduces the qualitative pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p.12, Methods pp.19–20
- **Would settle it:** the gap and map for a range of ε with its origin stated, and a D-to-Δ conversion.
- **Summary:** Pattern reproduced; energies and field slopes are not an independent test.

### F-04: two-band model matches ten-band

**Check.** ED Fig. 9 shows the two sets of bands overlapping at Δ = 0 and 20 meV within ±30 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted bands agree.

### F-05: Kubo–Greenwood expression as printed

**Claim (verbatim).** "the two-dimensional longitudinal optical conductivity was evaluated using the Kubo–Greenwood expression" (Methods p.20)

**Internal evidence.** The printed prefactor is πe²/(ħ²ω) while v is defined as ħ⁻¹∂H/∂k, a velocity. With v in m/s, δ in J⁻¹ and d²k in m⁻², (πe²/ω) v² δ d²k already has units of S (C²/(J·s) = Ω⁻¹); the extra ħ⁻² double-counts. The computed absorbance (up to about 0.3) is of plausible size, so this looks like a printing error.

**Strongest reading.** The standard expression without ħ⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.20
- **Would settle it:** a corrected equation or the code.
- **Summary:** The printed formula is dimensionally inconsistent.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
