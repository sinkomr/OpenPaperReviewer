# Phase 3: Group A, Samples, sensor and background physics

### A-01: Yb doping does not alter the magnetism

**Check.** The ensemble transition at about 288 K in Fig. S8 lies at the value reported for undoped LaCrO3 [C-002]; no undoped control was made, which the claim as hedged does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ensemble TN matches undoped literature

### A-02: Ensemble Néel temperature

**Check.** Fig. S8 shows a sharp step centred near 288 K; Tiwari et al. report TN near 290 K [C-002]. No uncertainty or criterion for TN is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the SQUID data and agrees with literature

### A-03: Particle size range

**Claim (verbatim).** "1% ytterbium-doped LaCrO3 microcrystals with characteristic lengths of 10-50 µm (Fig. 1) were synthesized" (Sec. III A, p. 3)

**Internal evidence.** The Fig. 1 inset, the figure cited, shows Particle 1 with a 2 µm bar: its footprint is about 5 × 6 µm. Fig. S9 gives the same for P1 and P3 against 10 µm bars, while P4 spans about 60 µm.

**Literature.** No external source needed.

**Alternatives.** The range may describe the batch loosely; the images still put measured particles outside it on both sides.

**Standard practice.** A size for each of P1–P5 would be normal (P-3).

**Strongest reading.** The particles span roughly 5 µm to several tens of µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 inset; Fig. S9
- **Would settle it:** A table of the dimensions of P1–P5 and the size distribution of the batch.
- **Summary:** Particle 1 measures about 5 µm on the paper's own scale bar

### A-04: Detection limit

**Check.** The background of the 298 K maps in Fig. S12 is consistent with noise of this order. The figure is a per-pixel value; averages over many pixels resolve less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible and consistent with the maps

### A-05: Temperature calibration

**Claim (verbatim).** "All temperatures have a ±0.4 K calibration uncertainty of the offset term in the linear function [43]" (Fig. 2 caption)

**Internal evidence.** The ±0.4 K comes from the spread of the zero-field splitting over fourteen data sets at a nominal 298.15 K (supp. 2.3.1). The thermometer is relative: the reference state is assigned 298.15 K, and no independent reading of the diamond in that state under laser illumination is reported.

**Literature.** The coefficient −74.2(7) kHz/K is as reported by Acosta et al. for 280–330 K [C-004]; over 16 K its 1% error adds about 0.15 K.

**Alternatives.** Laser heating of the diamond in the reference state would shift every temperature by a common offset; Fig. S2 shows diamond and set temperatures differ by several kelvin at low set points. Nothing in the paper bounds the offset.

**Standard practice.** An independent thermometer at the diamond in the reference state (P-23, P-25).

**Strongest reading.** Temperature changes are reproducible to about 0.4 K; the absolute offset is not bounded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: supp. 2.3.1; Fig. S2; C-004
- **Would settle it:** The diamond temperature in the reference state measured by an independent sensor or by extrapolation to zero laser power.
- **Summary:** ±0.4 K is repeatability; the absolute anchor at 298.15 K is assumed

### A-06: Particle hotter than diamond

**Claim (verbatim).** "reducing the excitation laser power, a known source of heating, by an order of magnitude increased the apparent TN by ∼ 3 K, indicating that the particles dissipate heat less effectively than the diamond does" (Sec. IV A, p. 6)

**Internal evidence.** Fig. S2 right: onsets read about 286 K at 110 mW and 289–290 K at 14 mW, while the diamond reading changes by about 1 K. The 14 to 110 mW ratio is 7.9, close to the stated order of magnitude. The 3 mW curve does not move further.

**Literature.** None needed.

**Alternatives.** A change in particle position between runs; the four powers were taken in one data set.

**Standard practice.** One particle, one run; repeating it would help (P-17).

**Strongest reading.** For Particle 1 in the later mounting, the particle runs at least about 3 K above the diamond reading at 110 mW.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Onset moves about 3 K between 110 and 14 mW in Fig. S2

### A-07: Canted moment

**Claim (verbatim).** "The canting angle β between spins on the two sublattices is expected to be small, β ∼ 0.5◦ [34], producing a small net ferromagnetic moment aligned along the c-axis" (Sec. II, p. 2; value used as Mnet ≈ 4 × 10^3 A m^-1)

**Internal evidence.** The angle is as cited. The paper defines β between the two sublattices and Mnet = 2 Mstag sin(β/2). With Cr3+ at 3 µB and a volume of 58.6 Å³ per Cr (assumed values), each sublattice has 2.4e5 A/m, so Mnet = 2 × 2.4e5 A/m × sin(0.26°) ≈ 2.1e3 A/m. The paper uses 4e3 A/m, which corresponds to 0.5° of tilt per sublattice.

**Literature.** Kim and Min give 0.52° as the canting angle between adjacent spins from a model calculation, tan⁻¹(D/J) [C-001].

**Alternatives.** A different definition of Mstag could account for the factor; the text's definition (MA − MB)/2 does not.

**Standard practice.** State the definition and the number used (P-4).

**Strongest reading.** A small canted moment of order 10³ A/m. The later estimates (critical radius, rotation field, 2.5 mT) keep their conclusions with either value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Would settle it:** The arithmetic from β to Mnet, stated.
- **Summary:** The cited 0.52° gives about 2×10³ A/m, half the value used

### A-08: Single-domain size

**Check.** With K = 1e4 J/m³, an exchange stiffness of order 1e-11 J/m (assumed) and Mnet = 4e3 A/m, Rc ≈ 36√(AK)/(µ0 M²) ≈ 0.6 mm; a smaller M raises it. K is borrowed from YCrO3 [37], not read here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude reproduces

### A-09: Rotation field

**Check.** K/Mnet = 1e4/4e3 = 2.5 T, or about 5 T with Mnet = 2e3 A/m; both are far above 1 mT. K is for YCrO3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic holds by three orders of magnitude

### A-10: Why fields are only microtesla

**Claim (verbatim).** "This discrepancy can be explained by a combination of experimental and intrinsic factors." (Sec. IV A, p. 6)

**Internal evidence.** Incomplete ordering, in-plane moments, standoff and domain cancellation are listed. Only standoff is estimated: exp(−2π × 0.5) = 0.043, about 23×, as stated. The 500 nm standoff is not measured.

**Literature.** Standard magnetostatics; standoff effects are discussed for the technique in [C-006].

**Alternatives.** A smaller canted moment (A-07) or low net alignment from fine domains would also reduce the field.

**Standard practice.** A forward model of a particle of measured shape would test the budget (P-24).

**Strongest reading.** Several ordinary effects can each reduce the field; their sizes are mostly unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A
- **Would settle it:** A forward stray-field calculation for one particle with measured shape and standoff.
- **Summary:** Factors are plausible but not quantified together

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
