# Phase 3: Group A, Samples and oxygen supply

### A-01: Thickness and rate

**Check.** 1.49 nm/s × 67 s = 99.8 nm. No uncertainty on the step height, and no statement whether the rate was checked at the higher O₂ doses; neither affects a conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A
- **Summary:** 1.49 nm/s × 67 s = 99.8 nm; calibration method stated.

### A-02: Incident flux ratios

**Check.** Φ_O₂ = P/√(2πm k T): 1 Torr gives 3.58×10²⁰ cm⁻²s⁻¹. Φ_Ta = 16.65×6.022×10²³×1.49×10⁻⁷/180.95 = 8.26×10¹⁵ cm⁻²s⁻¹. 2Φ_O₂/Φ_Ta = 4.8×10⁻⁶, 2.2×10⁻⁴, 3.5×10⁻³, 0.019, 0.087, 19.3. These are ratios for the pre-Ar pressure; A-03 treats what reaches the film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Flux formula and all six ratios recompute.

### A-03: Background upper bound

**Claim (verbatim).** "spans a background upper bound of 4.8 × 10⁻⁶ to a maximum of 19" (Sec. I, p.5; also abstract)

**Internal evidence.** The bound is computed from the residual O₂ read before Ar admission (5.5×10⁻¹¹ Torr). The only test of the process gas admits Ar to 1×10⁻⁵ Torr, 3200 times below the 3.2×10⁻² Torr working pressure, and reports "No measurable increase" with no detection limit.

**Literature.** A prior study of Ta on c-cut sapphire reports that base pressure changes the orientation obtained [C-001], so what "no added oxygen" contains matters.

**Alternatives.** O₂ and H₂O in the Ar or released from walls and target during sputtering. At 3.2×10⁻² Torr, an impurity of 1 ppm is 3.2×10⁻⁸ Torr, 13 times the 2.5×10⁻⁹ Torr "trace" dose; 0.1 ppm is 3.2×10⁻⁹ Torr. At 1×10⁻⁵ Torr Ar the same 1 ppm is 1×10⁻¹¹ Torr, below the 5.5×10⁻¹¹ Torr background. Sputtered Ta also getters O₂, which would act the other way for the dosed films.

**Reply from the paper.** Adding only 2.5×10⁻⁹ Torr changes the orientation, which would be hard to understand if a much larger oxygen-bearing background were already present during growth. This argues against the higher impurity levels but does not bound them: the substrate is also dosed for about 5 min before Ar is admitted (Sec. IV.A), where the added and undosed cases differ by a factor of 45 whatever the gas during growth contains.

**Standard practice.** P-4, P-13: gas purity or a point-of-use purifier, or an RGA reading through a differentially pumped port at process pressure, or a film oxygen measurement.

**Strongest reading.** 4.8×10⁻⁶ is the ratio of pre-Ar residual O₂ to Ta flux. It is not an upper bound on the oxygen supplied during deposition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, Ar check at 1×10⁻⁵ Torr; C-001
- **Would settle it:** SIMS oxygen depth profiles of the undosed and 2.5×10⁻⁹ Torr films, or the Ar purity with purifier data.
- **Summary:** Impurities carried by the 3.2×10⁻² Torr process gas are not bounded by the reported checks.

### A-04: Flux ratio as upper bound

**Check.** With sticking ≤1 no more O from dosed O₂ can stay than arrives; the paper states it is not a stoichiometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II.A
- **Summary:** Holds by conservation, with the stated condition.

### A-05: Films are not oxides

**Check.** Fig. 2 shows Ta reflections at 2.23×10⁻⁴ Torr, so crystalline Ta is present. XRD does not exclude amorphous oxide, and small unassigned peaks (about 28° in some 300 °C traces) are not discussed. No composition measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Tabulated fit results for the films concerned.
- **Summary:** XRD shows crystalline Ta but cannot exclude amorphous or minor oxide.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
