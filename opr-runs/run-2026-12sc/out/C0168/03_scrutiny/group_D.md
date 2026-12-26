# Group D: compression

### D-01: P1dB reaches −100.9 dBm

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** Fig. 3(b) shows the maximum near 23.43 GHz; text and abstract agree. It is the best of 53 points; 7–3 and 8–2 go down to −111.8 and −109.9 dBm, which the introduction states. The power scale rests on G_rest and on |Γ_bg|² = 1 (supplement II). The gain at which each point was taken is presumably about 20 dB but the compression traces are not shown.

**Literature.** [C-009] quotes −108 dBm average and −93 dBm best for a 4–12 GHz array-mode amplifier; [C-002] quotes −85 dBm at 23 dB gain for a K-band kinetic-inductance amplifier. The value is plausible.

**Alternatives.** An input-attenuation error would shift all points together.

**Standard practice.** P1dB at stated gain with an absolute power uncertainty (P-12).

**Strongest reading.** Under the stated calibration, the best operating point compresses at −100.9 dBm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 3; absolute scale rests on the stated calibration.

### D-02: the ±0.26 dB uncertainty

**Claim (verbatim).** See registry (p. 3).

**Internal evidence.** Supplement II adds S11,bg, G_rest and step terms in quadrature and says it excludes offsets from the unit-background-reflection assumption and source-power calibration. The values of the terms are not given. G_rest comes from the same receive-chain calibration that rests on modelled cable loss (supplement III.A), and 0.26 dB is small for an absolute power at 23 GHz at a cryogenic reference plane.

**Literature.** None needed.

**Alternatives.** The true uncertainty may be dominated by the excluded terms.

**Standard practice.** A budget with each term and the systematic ones (P-2, P-3).

**Strongest reading.** ±0.26 dB is the statistical and step part of the uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: supplement II
- **Would settle it:** a term-by-term budget including line loss and background reflection.
- **Summary:** Excludes systematic terms, as the supplement says.

### D-03: Kerr model captures the scale

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** This review digitised Fig. 3 (reading error about 0.2 dB per point). Theory minus experiment: 7–3 mean +2.3 dB, rms 3.2 dB, largest 9 dB (n = 36 where a curve exists); 8–2 mean +0.4 dB, rms 4.5 dB, largest about 12 dB (n = 17); pooled median absolute difference about 2 dB, rms 3.7 dB. Point by point the correlation between curve and data is about zero, and a single constant would fit the data better (rms 2.2 dB). So the model gives the level, roughly −105 dBm, and not the frequency dependence.

**Literature.** [C-005] shows that Kerr-based estimates and higher-order effects both matter for SNAIL amplifiers.

**Alternatives.** Pump depletion or omitted processes, which the paper names; also the exclusion of virtual transitions with |V/Δ| > 0.1, which removes the largest terms.

**Standard practice.** State the size of the disagreement.

**Strongest reading.** The calculation, with the gain matched to data, gives P1dB within a few dB on average. That is the claim as worded ("overall … scale"). It should not be read as identifying the Kerr shift as the measured limit at each frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Level agrees to about 2 dB (median); no point-by-point correlation.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
