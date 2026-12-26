# Group C: Temperature dependence

### C-01: Flat σs at low temperature

**Claim (verbatim).** "σs is almost independent of temperature" (at T ≲ 0.3Tc) (p.2, Fig. 2)

**Internal evidence.** Fig. 2a: nine points below 0.9 K for x = 0.3; a straight-line fit to digitised points gives a slope of -0.0001 ± 0.0018 MHz/K. Fig. 2b (x = 0.4, five 20 mT points): -0.001 ± 0.004 MHz/K.

**Literature.** For a clean line-node gap λ⁻² falls linearly in T [C-010]. With Δ0 = 2.14 kTc that would give about -0.01 MHz/K for x = 0.3 (derivation: slope ≈ -σ0 (σs/σ) ln2 / (2.14 Tc) with σ0 = 0.090 MHz, Tc = 2.9 K, σs/σ = 0.55).

**Alternatives.** A dirty nodal gap gives a T² law [C-010], which is also flat at low T within these errors. A fit of σ0(1-(T/Tc)²) to x = 0.3 gives χ² = 34.9 for 20 degrees of freedom, against 31.2 for dirty s-wave.

**Standard practice.** P-19, P-23: the data exclude a clean linear term for x = 0.3, not a quadratic one; x = 0.4 has little power.

**Strongest reading.** σs is flat below about 0.9 K within the errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Digitised low-temperature points show no slope.

### C-02: Two-fluid temperature law

**Check.** The T⁴ form is the Gorter-Casimir empirical law, quoted here as such. A review of penetration-depth methods states it 'has no microscopic justification' [C-010]; it is not the BCS s-wave result. The wording 'well reproduced by the empirical equation' presents it as the expected curve for ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010
- **Would settle it:** Use of the BCS dirty-limit form, (Δ(T)/Δ0) tanh(Δ(T)/2kT).
- **Summary:** Empirical form, not a microscopic expectation for an s-wave superconductor.

### C-03: Deviation implies inhomogeneity

**Claim (verbatim).** "These facts suggest that the superconducting state entails some form of inhomogeneity." (p.2)

**Internal evidence.** Against a single-Tc T⁴ curve the x = 0.3 data give χ² = 41.9/20 (refit to digitised points), so that curve is indeed poor. The susceptibility insets show a gradual transition.

**Literature.** The BCS dirty-limit s-wave form [C-010] with one Tc fits the same data with χ² = 31.2/20 and Tc = 2.93 ± 0.06 K, equal to the quoted bulk 2.9(2) K. The paper's two-fluid form with a Tc distribution gives 28/19. For x = 0.4 all forms give χ² about 5.5/10.

**Alternatives.** (1) The wrong temperature law, which explains most of the excess. (2) A real Tc spread, which the gradual susceptibility suggests. (3) Coexisting insulating phase [C-002].

**Standard practice.** P-15, P-23: the model should be tested against a microscopic form before a distribution is added.

**Strongest reading.** Some transition broadening is plausible from the susceptibility. The muSR σ(T) alone does not require it: the Δχ² for adding a width to T⁴ disappears largely with the s-wave form (31.2 to 28.0).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-010
- **Would settle it:** Fits with the dirty s-wave form, with and without a Tc spread taken from specific heat.
- **Summary:** Most of the deviation is from the empirical T⁴ law; muSR alone does not require inhomogeneity.

### C-04: Equation (7) as printed

**Claim (verbatim).** "The temperature dependence of σ is then given by" Eq. (7) (p.3, Eq. (7))

**Internal evidence.** The integral runs from Tc = 0, where 1-(T/Tc)⁴ is negative without bound and P(0) > 0, so it diverges for any T > 0. With the lower limit set to T, a fit of Eq. (7) to the plotted x = 0.3 curve gives T0 = 2.90, Td = 0.76 K, not the Table I values; Eq. (7) evaluated with Table I values misses the curve by 0.0021 MHz rms. The form σ² = σ0² ∫_T^∞ [1-(T/Tc)⁴]² P dTc + σn² reproduces both curves with Table I values (rms 0.0003 and 0.0004 MHz).

**Literature.** No outside source needed.

**Alternatives.** A plotting or digitising offset is excluded by the rms of 0.0003 MHz for the second form.

**Standard practice.** P-2, P-4.

**Strongest reading.** The fits and Table I are consistent with a root-mean-square average over Tc, not with Eq. (7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7), Fig. 2, Table I
- **Would settle it:** Correcting Eq. (7) and its lower limit, or releasing the fit script.
- **Summary:** Printed equation diverges and does not produce the plotted curves; an rms average does.

### C-05: Mean and width of the Tc distribution

**Claim (verbatim).** "T0 decreases to approximately ≈0.8–0.9Tc, and Td is also broad (≈0.2–0.3T0)." (p.3, Table I)

**Internal evidence.** Table I gives T0/Tc = 0.91 (x = 0.3) and 0.84 (0.4), Td/T0 = 0.22 and 0.31, matching the text. For x = 0.4, Td = 0.68(46) K is 1.5 standard errors from zero, and a single-Tc fit is as good (χ² 5.8/10 against 5.4/9).

**Literature.** With the dirty s-wave form [C-010] the x = 0.3 data give Tc = 2.93 K with no width needed.

**Alternatives.** The values depend on the temperature law and on the averaging (C-03, C-04).

**Standard practice.** P-15, P-20.

**Strongest reading.** For the T⁴ law with rms averaging, the Table I values hold; they are model parameters, with no significant width for x = 0.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-010
- **Would settle it:** The same parameters from a microscopic gap form.
- **Summary:** Values are model-dependent and the x = 0.4 width is not significant.

### C-06: Penetration depth of about 1 µm or more

**Claim (verbatim).** "the magnetic penetration depths derived from these results all exceed ≈1 µ m." (p.3, Table I; "λ ≥ 1 µ m" in p.4)

**Internal evidence.** Recomputed from λ² = c0 γμ Φ0 / σ0 (c0 = 0.0607, γμ = 2π × 135.53 MHz/T): σ0 = 0.090 gives 1.09 µm; 0.064 gives 1.29 µm. Uncertainties propagate to ±0.012 and ±0.06 µm (table: 0.02, 0.04).

**Literature.** Prefactor consistent with the London-model width used for powder muSR.

**Alternatives.** A superconducting fraction below one would not change σ0 in this analysis in a simple way; the value is an average over crystal grains. Both make λ an effective value.

**Standard practice.** P-21: no systematic uncertainty from the Gaussian approximation or the volume fraction is included.

**Strongest reading.** An effective λ of 1.1 to 1.3 µm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Eq. (4)
- **Summary:** Arithmetic reproduces Table I.

### C-07: κ and type II

**Check.** ξ = (Φ0/2πBc2)^0.5 = 7.80 nm for Bc2 = 5.41 T, and λ/ξ = 1090/7.80 = 140. The quoted ±0.04 nm is larger than the 0.02 nm that ±0.03 T gives. Bc2 data are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic is consistent; type II follows by a wide margin.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-06
- Registry changes made in this phase: none
