# Group E: Alternatives and plausibility

### E-01: The measurements rule out the charge-trap model

**Check.** The scope is stated as "the charge-trap model considered in Appendix A": a trap within tunnelling distance of a gate or reservoir that exchanges a full electron, placed 0.1 nm or 1 nm below the gates in the oxide, or 1 nm above the quantum well. For those placements the simulated gate-referred shift is at least 2.4 mV against a measured shift of about 200 µV (E-02), a factor of 12 that no simulation tolerance in Appendix B (a few percent) can close. The maps cover x about -160 to -40 nm and y 160 to 290 nm, which cover the region of C-03, close to the left edge of the maps. Not examined: a trap in contact with a reservoir elsewhere, or fractional charge exchange. The first lies outside the maps and the second is a different model. Within its stated scope the claim holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** For the stated trap geometries the simulated shift is about 12 times the measured one.

### E-02: 2.4 mV against 200 µV

**Check.** Fig. 5 colour scales: 0.1 nm depth about 2420 to 2460 µV, 1 nm about 2600 to 3100 µV, 66 nm about 10000 to 50000 µV; the minimum over all maps is about 2.4 mV. Ratio 2.4 mV / 0.2 mV = 12, which is "an order of magnitude higher". The measured 200 µV is "approximately 200 µV" in [15] (C-001, no uncertainty); a 50% error in it would not change the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 minima near 2.4 mV and the 200 µV measured value give a ratio of 12.

### E-03: Dipole range consistent with measurements

**Claim (verbatim).** "Finally, the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]." (p. 2)

**Internal evidence.** The range 1 to 10 eÅ (as a dipole of one electron charge times the displacement) is the prior set of the search.

**Literature.** [18] (C-002, full text) measures the dipole projection pz along the growth direction of individual TLSs in evaporated (gamma-Al2O3, 20 nm) and oxidised (a-AlOx, 14.7 nm) alumina films: polycrystalline gamma-Al2O3 mean 2.6 D (0.54 eÅ), maximum 8.6 D (1.8 eÅ); amorphous a-AlOx projections 0.5 to 16 D (about 0.1 to 3.3 eÅ), mean 4.6 D (0.96 eÅ). The conversion is 1 D = 0.208 eÅ. The paper's search range overlaps [18] over 1 to 3.3 eÅ; the part from 3.3 to 10 eÅ is beyond what [18] observed. The inferred 3 to 4 eÅ lies at or just above the upper end of the amorphous distribution. Because pz = p |cos θ| is a projection ([18], [17]), true magnitudes can exceed pz, so values above 3.3 eÅ are not excluded. The films of [18] are not ALD alumina and are thin films for superconducting devices; the paper does not note either. The paper does not discuss that its result sits in the tail.

**Alternatives.** A defect of smaller dipole closer to the sensor or the gates would give a similar signal; the lever arms constrain this (C-04).

**Standard practice.** A comparison to a benchmark should state the overlap and the position of the result in the benchmark distribution (P-15).

**Strongest reading.** The lower part (1 to about 3 eÅ) of the searched range matches the amorphous-alumina distribution of [18]; the upper part, and the paper's result at 3 to 4 eÅ, lie at or beyond its tail, which the paper does not say.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: p. 2; paper: Abstract 5
- **Would settle it:** state the dipole distribution of ALD alumina TLS, or discuss where 3 to 4 eÅ falls in that of [18]
- **Summary:** [18] covers about 0.1 to 3.3 eÅ in projection; most of the searched range and the 3 to 4 eÅ result lie beyond it.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
