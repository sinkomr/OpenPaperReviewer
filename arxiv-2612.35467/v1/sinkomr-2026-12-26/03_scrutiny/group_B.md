# Group B: dc susceptibility

### B-01: ZFC/FC

**Claim (verbatim).** "the overlapping ZFC and FC curves at 100 Oe indicate the absence of spin freezing" (p. 2)

**Internal evidence.** The curves are in the unsupplied SM. The text reports dc susceptibility only down to 1.8 K. The maxima in χ' and Cp are at about 0.1-0.23 K (Figs. 2c, 3b).

**Literature.** No source needed: a ZFC/FC splitting appears below a freezing temperature.

**Alternatives.** Freezing below 1.8 K would give exactly overlapping curves above 1.8 K.

**Standard practice.** Probes of freezing must reach the temperature scale in question (P-12).

**Strongest reading.** No freezing above 1.8 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 2
- **Would settle it:** ZFC/FC (or remanence) measurements below 0.5 K, down to 50 mK.
- **Summary:** dc data stop at 1.8 K, about ten times above the 0.1-0.2 K correlation scale, so they cannot test freezing there.

### B-02: Susceptibility power law

**Claim (verbatim).** "a a sub-Curie power-law behavior χ(T ) ∼ T −0.89±0.01 , possibly associated with a random distribution of exchange interactions expected in a random singlet state" (p. 2; Fig. 2a)

**Internal evidence.** The red curve runs only from about 2.6 to 3.7 K. Points read from the figure give a local exponent of about 1.2 over that window (the ends of the red curve itself give about 1.1), about 0.9 from 3.6 to 6.3 K and about 1.0 from 5 to 10 K (each ±0.2). The quoted ±0.01 has no stated range or method.

**Literature.** [40] reports power laws with data collapse as evidence of a random singlet [C-007]. [41] reports χ ∼ T^-0.6 and states its signatures are incompatible with a simple random-singlet scenario [C-008], so it does not support the expectation it is cited for.

**Alternatives.** A paramagnet with a small residual θ, C/(T+θ), has a local exponent T/(T+θ) slightly below 1; crystal-field or orphan-spin terms do the same.

**Standard practice.** Fit range, χ0 and field-temperature scaling (P-4).

**Strongest reading.** χ rises more slowly than 1/T in part of the 2-10 K window; 'possibly' random exchange.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-007; C-008
- **Would settle it:** χ(T) at low field over at least a decade below 2 K, with the fit range stated.
- **Summary:** A sub-Curie upturn is seen, but the drawn fit spans under half a decade and the local exponent varies; it does not identify a random singlet.

### B-03: Curie-Weiss fit

**Check.** From Fig. 2b, 1/χ is about 125 mol/cm3 at about 392 K, so C = (392 + 13.5)/125 = 3.24 cm3 K/mol and µeff = sqrt(8C) = 5.1 µB, matching 5.2(1) within reading error. No χ0 or diamagnetic correction is mentioned, which would shift θ and µeff somewhat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fit shown; the plotted slope reproduces µeff within reading error.

### B-04: Origin of the moment

**Claim (verbatim).** "The enhanced moment reflects the contribution from spin-orbit coupling of Co2+" (p. 2)

**Internal evidence.** Spin-only S = 3/2 gives 3.87 µB. For a tetrahedral 4A2 ground state second order gives µ = 3.89 − 1.559 λ/|Dq| [C-004]. With λ = −172 cm^-1 (assumed free-ion value) and Δ = 10Dq of 3000-5000 cm^-1 (assumed for oxygen ligands) this is 4.4-4.8 µB. Reaching 5.2 needs Δ near 2000 cm^-1. The authors could answer that large moments are common for four-coordinate Co2+: the same source says most such systems show strong orbital effects, citing moments of about 4 µB [C-004]. That supports an orbital contribution, not a value as high as 5.2.

**Literature.** [24] studies Jeff = 1/2 cobalt kagome compounds, a different ground state [C-009].

**Alternatives.** Part of the Co on octahedral 4c (A-02); a mass or background error.

**Standard practice.** Compare with the expected range for the coordination (P-11).

**Strongest reading.** The moment exceeds spin-only, so there is an orbital contribution from some of the Co.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-004; C-009
- **Would settle it:** Refined site occupancies, or Co L-edge/K-edge spectroscopy giving coordination and valence.
- **Summary:** Spin-orbit coupling raises the moment, but 5.2 µB is high for tetrahedral Co2+ and the cited work concerns other (Jeff = 1/2) cobalt kagome compounds.

### B-05: Frustration parameter

**Claim (verbatim).** "The large frustration parameter, f = |θCW |/TN > 270 indicates a highly frustrated ground state in the system" (pp. 2-3)

**Internal evidence.** θCW is fitted at 150-390 K. The paper infers crystal-field gaps of about 53 and 224 K (p. 4), which contribute to θCW for Co2+. The nearest-neighbour Co-Co distance is a/2 = 5.1 Å. Dipolar energy for two 5 µB moments at that distance is µ0 µ²/(4π r³ kB) = 0.12 K, the order of the observed 0.1-0.23 K features.

**Literature.** No outside source relied on.

**Alternatives.** Weak exchange (below 1 K) with single-ion θ; dilution near percolation also lowers the ordering temperature without geometric frustration.

**Standard practice.** Separate single-ion and exchange contributions before quoting f.

**Strongest reading.** No order is seen down to 50 mK; the size of the exchange is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 4
- **Would settle it:** The exchange scale from a fit that includes the crystal-field levels, or from the low-temperature susceptibility with the levels known.
- **Summary:** The high-temperature θCW of Co2+ includes single-ion terms (the paper infers a 53 K level), so θCW/TN does not measure frustration.

### B-06: Field suppression

**Check.** At 2 K and 1-4 T, gµBB/kBT is of order 1, so M/H falls with field as Fig. 2a shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Field saturation of paramagnetic moments at 2 K and a few tesla is expected and seen.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
