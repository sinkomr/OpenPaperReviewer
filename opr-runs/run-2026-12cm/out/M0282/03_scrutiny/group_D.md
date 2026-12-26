# Group D

### D-01: Lattice heating of about 7 K

**Claim (verbatim).** "at the threshold fluence of 0.56 ± 0.04 mJ/cm2 , the estimated equilibrium lattice temperature increases by only approximately 7 K from the ambient temperature of 300 K" (p. 5)

**Internal evidence.** Note 5 is not supplied. Estimate: u = (1-R) F / δ with R about 0.25 (assumed) = 0.75 x 0.56e-3 J/cm2 / 3.1e-6 cm = 135 J/cm3. With heat capacity about 2.6 J/(cm3 K) (recalled), ΔT = 52 K if all absorbed energy reaches the lattice, and 52 x (3.87-3.20)/3.87 = 9 K if only the excess above the gap does. So 7 K matches prompt excess-energy heating, not an equilibrium temperature. No repetition rate is given, so cumulative heating cannot be estimated.

**Literature.** [41] shows BaTiO3 birefringence depends strongly on temperature [C-009].

**Alternatives.** Cumulative heating at high repetition rate.

**Standard practice.** State absorbed fluence, heat capacity, repetition rate (P-12).

**Strongest reading.** Single-pulse heating at the valley is well below the 97 K margin to Tc under either assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Note 5 and the repetition rate.
- **Summary:** Holds as prompt heating; full thermalization would give about 50 K.

### D-02: Below the Curie temperature

**Check.** Even the full-thermalization estimate (about 350 K) is below 397 K at the threshold fluence. [38] was read only as an abstract, which does not address this [C-007]. Cumulative heating is not covered (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for single pulses at the threshold fluence.

### D-03: Thermal strain bound

**Check.** Only in Note 5. A linear expansion of order 1e-5 per K (recalled) times 7 K would exceed 2e-5, so the inputs matter.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** Note 5 with the expansion coefficient used.
- **Summary:** Calculation not supplied.

### D-04: Strain comparison

**Check.** [39] reports strains as low as about 0.5% [C-012]; 5e-3 / 2e-5 = 250, more than two orders of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-012
- **Would settle it:** Correct the stated ratio.
- **Summary:** The ratio is about 250, not ten.

### D-05: Below the thermal threshold

**Check.** Reaching Tc from 300 K needs 97 K. Scaling the estimates above, that is 0.56 x 97/52 = 1.0 mJ/cm2 with full thermalization and about 6 mJ/cm2 with excess energy only. "Well below" holds under the second assumption and is under a factor of two under the first.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** State the thermal-threshold calculation.
- **Summary:** Below in both cases; how far below depends on the heating assumption.

### D-06: Low probe fluence

**Check.** No probe fluence, wavelength or spot size is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** State the probe fluence.
- **Summary:** No number to check.

### D-07: SHG needs several mJ/cm2

**Check.** [26] used an 800 nm SHG probe of 1.3 mJ/cm2 [C-001]; [37] concerns SrTiO3 interfaces and was read only as an abstract [C-011].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Give the probe-fluence figures from each source.
- **Summary:** The cited BaTiO3 study used 1.3 mJ/cm2.

### D-08: Same electronic transition

**Check.** The preprint of [22] describes multiphoton O 2p to Ti 3d excitation at 800 nm [C-002]; 3.87 eV single photons cross the same gap (A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited theory.

### D-09: Threshold above theory

**Check.** The preprint of [22] gives intensities in MW/cm2 and no threshold in mJ/cm2 [C-002]; the published text was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** Quote the predicted fluence and conversion.
- **Summary:** No predicted fluence was found to compare.

### D-10: PES modification is plausible

**Claim (verbatim).** "we consider photocarrier-induced modification of the PES to be a particularly plausible mechanism for the observed modulation of FP" (p. 5; Abstract)

**Internal evidence.** Argued from above-gap excitation, small heating and the threshold behaviour. The threshold behaviour is a smooth valley (B-02), and the paper states that screening and photothermal effects cannot be excluded.

**Literature.** Calculations [22], [23] and the film experiment [26] support that photocarriers can reduce BaTiO3 polarization [C-002] [C-008] [C-001].

**Alternatives.** Screening, photothermal change, direct carrier optics.

**Standard practice.** Structural probe of the Ti displacement (P-6, P-10).

**Strongest reading.** Carrier-driven modification of the potential is a reasonable hypothesis for a change in polar order; these data do not select it, or show how much of the signal is polar order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Time-resolved diffraction or SHG with fluence dependence.
- **Summary:** A plausible hypothesis, which the paper states cautiously and with alternatives; these data do not select it.

### D-11: Anisotropy rises above threshold

**Check.** Both Fig. 2b and Fig. 3d rise above their minima, though by different fractions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in both readouts.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
