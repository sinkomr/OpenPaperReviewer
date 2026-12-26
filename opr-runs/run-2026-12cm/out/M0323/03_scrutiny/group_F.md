# Group F: Abstract, title and conclusions

### F-01: Unique self-consistent parameters

**Claim (verbatim).** "By combining these measurements with photocurrent microscopy and finite-element modeling, we obtain a unique and self-consistent set of device parameters." (Abstract; p. 14)

**Internal evidence.** Two two-parameter fits to one profile and one I-V curve; no uncertainties, correlations or multiple starts; fixed inputs (flux, Vbi) not propagated; different contact conditions in the two steps unless SI interface states unify them; dark current about 1 pA against < 0.2 pA (C-06). No photocurrent map is shown: the "photocurrent microscopy" data are one I-V at one spot.

**Literature.** No literature supports uniqueness.

**Alternatives.** Other parameter sets may fit equally well.

**Standard practice.** Identifiability analysis and out-of-sample tests (P-17, P-18).

**Strongest reading.** A set of four values that approximately reproduces the two fitted curves.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 14
- **Would settle it:** Multi-start fits with covariance, and a dark-state prediction.
- **Summary:** A fitted set exists, but uniqueness is untested, no uncertainties are given, and it over-predicts the stated dark current.

### F-02: Few donor electrons mobile

**Claim (verbatim).** "only a small fraction of donor electrons remains mobile in the nanowire" (Abstract; p. 14)

**Internal evidence.** Dark current < 0.2 pA implies n below about 2×10^12 cm^-3 at µe = 22.8 (or lower mobility). The donor density 10^16 is from literature.

**Literature.** See D-01 [C-002, C-008].

**Alternatives.** Few donors rather than trapped donors.

**Standard practice.** A measured donor density (P-9).

**Strongest reading.** The dark wire holds very few mobile carriers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 10; C-008
- **Would settle it:** An independent donor or total-charge measurement.
- **Summary:** Very few mobile electrons is supported by the dark current limit; the fraction of donors is not, since donors were never measured.

### F-03: Hole transport negligible

**Claim (verbatim).** "hole transport is negligible" (Abstract; p. 14)

**Internal evidence.** Fitted ratio 11.5 orders of magnitude; the value itself is not established (C-02).

**Literature.** A published upper bound on trapped-hole diffusivity gives µ ≤ 4×10^-6 cm²/Vs [C-004], millions of times below 22.8.

**Alternatives.** Hole photocurrent would need a mobility comparable to electrons.

**Standard practice.** Sufficient for the qualitative statement.

**Strongest reading.** Holes carry a negligible part of the device current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-004
- **Summary:** Trap-hopping holes in CdS are far slower than electrons, so their current contribution is negligible whatever the exact fitted value.

### F-04: Recombination weak

**Claim (verbatim).** "recombination is weak" (Abstract; p. 14)

**Internal evidence.** See C-02: C is degenerate with the absorbed flux, the fit misses the peak shape, and there is no uncertainty.

**Literature.** Cited ref. 6 found 1 ns electron lifetime in CdS nanowires [C-002]; the model implies about 0.3 ms at the spot. Different wires and conditions, so not a contradiction.

**Alternatives.** Flux error, omitted channels, electrostatic environment.

**Standard practice.** A time-resolved measurement (P-9, P-19).

**Strongest reading.** Within the model a small C is needed to obtain the peak height.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 8, 11; C-002
- **Would settle it:** Time-resolved photoluminescence or photocurrent decay on this device.
- **Summary:** Only shown within the model: C is tied to an unstated photon flux, with no lifetime measurement and a cited nanosecond lifetime elsewhere.

### F-05: Model reproduces other conditions

**Claim (verbatim).** "The model reproduces measurements at different illumination positions and source-drain voltages" (Abstract; p. 14)

**Internal evidence.** Fig. 2a and Fig. 3 are fitting data. Independent comparisons shown: Fig. 2b dark (error to about 0.3 V) and illuminated (0.23 V, with unstated reduced bias). Further conditions are in SI Fig. S7.

**Literature.** None.

**Alternatives.** Flexibility in contact drop.

**Standard practice.** Fixed-parameter predictions with residuals (P-18).

**Strongest reading.** Trends at +2 V are reproduced semi-quantitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3; p. 10
- **Would settle it:** SI Fig. S7 with residuals and a list of adjusted inputs.
- **Summary:** Main-text comparisons beyond the fitted data show the right trends with errors up to about 0.3 V, using an adjusted bias.

### F-06: Detailed band picture

**Claim (verbatim).** "provides a detailed picture of the local band structure and carrier redistribution" (Abstract; p. 14)

**Internal evidence.** Only the surface potential is measured; quasi-Fermi levels and densities are model outputs resting on C-02 and C-06.

**Literature.** See E-01 [C-002].

**Alternatives.** A different recombination model would give different densities with similar potential.

**Standard practice.** State the model dependence (P-8).

**Strongest reading.** An illustrative band picture consistent in outline with the measured potential.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Independent data constraining carrier density.
- **Summary:** Fig. 4 is a picture within the fitted model; its densities and contact values are not tested.

### F-07: General quantitative framework

**Claim (verbatim).** "this methodology offers a quantitative framework for studying charge transport and recombination in nanoscale semiconductor devices." (Abstract; p. 14)

**Internal evidence.** One device; no uncertainties, no validation against an independently known parameter.

**Literature.** Related KPFM photovoltage methods exist [C-009].

**Alternatives.** Not applicable.

**Standard practice.** A benchmark sample or independent check is expected for a method claim (P-9).

**Strongest reading.** A promising combined measurement and modelling workflow.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 14; C-009
- **Would settle it:** Application to a device with independently measured mobility and lifetime.
- **Summary:** The measurement combination is shown; quantitative reliability of the extracted parameters is not.

### F-08: Title: properties of CdS nanowires

**Claim (verbatim).** "Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires" (Title)

**Internal evidence.** One contacted wire (p. 4); "photocurrent microscopy" appears as a single local-illumination I-V.

**Literature.** None.

**Alternatives.** Wire-to-wire variation could be orders of magnitude for surface-dominated transport.

**Standard practice.** Several devices (P-14).

**Strongest reading.** Effective parameters of one CdS nanowire device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Figs. 1-3
- **Would settle it:** The same analysis on several wires.
- **Summary:** Data are from one nanowire, its parameters are model-dependent, and no photocurrent map is shown.

### F-09: Single methods cannot do this

**Check.** Plausible: KPFM alone lacks current scale. Not demonstrated, and uniqueness fails per F-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: p. 14
- **Would settle it:** Show the degeneracy of each data set alone and its removal jointly.
- **Summary:** No single-method analysis is compared with the combined one, and uniqueness is not shown.

## Group F summary

- Verdicts: 1 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
