# Scrutiny: group E, Normal-state Hall analysis

### E-01: Consistency with single-crystal bands

**Check.** The film data are fitted with two electron and two hole carriers, matching the two electron and two hole bands computed for bulk PdTe in [17], which reports quantum oscillations and no Hall data [C-003]. "Consistent" is all that is claimed; E-02 covers the numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Carrier count and types match the bulk band structure of the cited study.

### E-02: Carrier densities and mobilities

**Claim (verbatim).** "Corresponding carrier densities are nh1 = 7.3 × 1020/cm3, nh2 = 2.6 × 1019/cm3, ne1 = 9.8 × 1020/cm3, and ne2 = 1.8 × 1019/cm3." (p. 4; SI p. 18)

**Internal evidence.** Inserting the quoted values reproduces σxx and σxy of Fig. S4 with a thickness of 40 nm, which the fit description does not state. SI converts with l/w = 1.2, but the channel is given as 25 μm long and 30 μm wide (l/w = 0.83); if the dimensions are right, ρxx is understated by 1.44. σxx(0) ≈ 0.50 S means ≈ 2.0 Ω/sq at 7 K, against ≈ 1.3 Ω/sq for the r0.25 van der Pauw film. Eight parameters are fitted to two smooth curves, with no uncertainties.

**Literature.** [17] gives the band count only [C-003].

**Alternatives.** Other parameter sets may fit equally well; not explored.

**Standard practice.** P-13, P-18.

**Strongest reading.** A four-carrier model with these values describes the data; the individual numbers are not shown to be unique.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; SI p. 18; Figs. 1b, S4
- **Would settle it:** Correct channel geometry and fit uncertainties with parameter correlations.
- **Summary:** The values reproduce the curves, but geometry is inconsistent and uniqueness is not shown.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
