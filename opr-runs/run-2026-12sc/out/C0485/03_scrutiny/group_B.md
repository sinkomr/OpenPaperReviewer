# Phase 3: Group B, Zero-field transport and coupling strength

### B-01: Junction A: Ic and hysteresis

**Claim (verbatim).** "the critical current Ic is determined to be 1.12 mA, and Junction A exhibits clear hysteresis, indicative of underdamped Josephson dynamics" (§3.1, p. 6, Fig. 1c)

**Internal evidence.** Fig. 1c shows A switching near 1.25 mA and returning near 1.09 mA. Fig. 1d gives 1.17 mA at 2 K and Fig. 2a about 1.35 mA at zero field (±0.05); the text gives 1.12 mA.

**Literature.** Hysteresis with retrapping is expected for underdamped junctions, and was reported for a near-0° NbSe2 junction [C-001].

**Alternatives.** Self-heating after a flake or constriction switches also gives hysteresis; Junction D shows hysteretic jumps at a similar current while already resistive (Fig. 1c).

**Standard practice.** One Ic with sweep conditions (P-3, P-9).

**Strongest reading.** A switches hysteretically at 1.1 to 1.35 mA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 1d, 2a
- **Would settle it:** Repeated sweeps with stated criterion, and a flake critical-current measurement.
- **Summary:** Hysteresis is visible; the current differs between figures and its interpretation as junction dynamics is open.

### B-02: McCumber parameter of A

**Claim (verbatim).** "The resulting value β = 7.1 confirms that Junction A operates in the underdamped regime" (§3.1, p. 6)

**Internal evidence.** With Ic = 1.12e-3 A, Rn = 5.21 Ω, C = 0.25e-12 F: 2e/ħ = 3.04e15 A⁻¹·V⁻¹·s⁻¹; 2eIc/ħ = 3.40e12 s⁻¹ Ω⁻¹ F⁻¹ per unit; β = 3.40e12 × (5.21)² × 0.25e-12 = 23.1. The quoted 7.1 is 3.3 times smaller. C = ε0A/d = 8.85e-12 × 17.01e-12 / 0.6e-9 = 0.251 pF, so the capacitance corresponds to εr = 1, which is not stated.

**Literature.** β > 1 as the hysteretic regime is standard (textbook result).

**Alternatives.** A different Rn or C may have been used; none is stated. A larger εr raises β further.

**Standard practice.** Inputs that reproduce the result (P-4).

**Strongest reading.** β exceeds 1 on the stated inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.1 p. 6
- **Would settle it:** The inputs actually used for β.
- **Summary:** The stated inputs give β = 23, not 7.1; the underdamped label survives.

### B-03: Junction D overdamped

**Claim (verbatim).** "Junction D with θtwist ≈ 30o exhibits a much lower β value (= 0.14), indicating overdamped, non-hysteretic behavior" (§3.1, p. 6)

**Internal evidence.** With the same C = 0.25 pF and Ic ≈ 22.8 µA (mean of Fig. 1d), β = 0.0173 × (Rn/Ω)². IcRn = 0.26 mV implies Rn = 11.4 Ω and β = 2.2; Vc = 0.17 mV (Fig. 5a) implies 7.5 Ω and β = 1.0; β = 0.14 needs 2.8 Ω. D's area and hence C are not given. Fig. 1c shows D with hysteretic jumps near ±1.2 mA; the small-current branch cannot be resolved on that scale.

**Literature.** Farrar et al. found non-hysteretic NbSe2 junctions at intermediate angles [C-001].

**Alternatives.** A much smaller C or a different Rn.

**Standard practice.** Rn, area and a zoomed I–V for D (P-4).

**Strongest reading.** D is weakly coupled; its damping is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1 pp. 6-7; Fig. 1c; Fig. 5a
- **Would settle it:** D's I–V on a ±50 µA scale in both sweep directions, with Rn and area.
- **Summary:** Inputs for D are not given, the value does not follow from its quoted IcRn, and Fig. 1c shows hysteretic jumps for D.

### B-04: Heating and hysteresis

**Claim (verbatim).** "hysteresis tends to decrease with reduced dissipated power, suggesting that both intrinsic Josephson dynamics (as predicted by the RCSJ model) and self-heating effects contribute to the switching behavior" (§3.1, p. 6)

**Internal evidence.** No values of Ic²Rn or of retrapping ratios are tabulated.

**Literature.** Self-heating hysteresis is well known in weak links; not checked here.

**Alternatives.** The trend could come from β alone, since both scale with Ic.

**Standard practice.** Retrapping ratio against power, or a sweep-rate and temperature study.

**Strongest reading.** Heating may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1 p. 6; Fig. 1c
- **Would settle it:** Ir/Ic versus power and β for all junctions.
- **Summary:** No table or plot of hysteresis against dissipated power; heating is plausible but not tested.

### B-05: AB reference value

**Check.** πΔ/2e = 1.5708 × (1.1 to 1.3) mV = 1.73 to 2.04 mV. The AB relation is the standard tunnel-junction result [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.1 p. 7
- **Summary:** Recomputes to 1.73 to 2.04 mV.

### B-06: IcRn of A to C

**Claim (verbatim).** "we find that the junctions A–C exhibit the IcRn values of 4.6–6.2 mV at 2 K, exceeding the AB reference range" (§3.1, p. 7)

**Internal evidence.** A: 1.17 mA × 5.21 Ω = 6.1 mV; the text's Ic gives 5.8 mV. Fig. 5a plots 6.4, 5.9 and 6.3 mV for A, B, C (±0.1), so the text's 4.6 to 6.2 mV matches neither its lower end nor its upper end. Rn and Ic per junction are not tabulated.

**Literature.** See B-07 for the limits.

**Alternatives.** The switching current may belong to a flake, contact or lead, and the high-bias slope may include series resistance; see E-01.

**Standard practice.** A table of Ic, Rn and area per junction (P-3, P-14).

**Strongest reading.** The measured products of switching current and differential resistance are about 6 mV and exceed AB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.1 p. 7; Figs. 1d, 5a
- **Would settle it:** Table of Ic and Rn per junction with a flake critical-current check.
- **Summary:** The product of switching current and high-bias slope is about 6 mV, but the range conflicts with Fig. 5a and the current is not shown to be the junction's.

### B-07: Attribution to ballistic transparency

**Claim (verbatim).** "Such enhancement is often associated with highly transparent Josephson interfaces and transport approaching the clean short-junction or ballistic limit" (§3.1, p. 7)

**Internal evidence.** The paper's Δ = 1.1 to 1.3 meV gives a ballistic short-junction maximum at T = 0 of IcRn = πΔ/e = 3.5 to 4.1 mV. Derivation: each transparent channel carries at most eΔ/ħ [C-009] and has resistance h/2e²; the product is (eΔ/ħ)(h/2e²) = πΔ/e. A to C (5.9 to 6.4 mV, Fig. 5a) are 1.4 to 1.8 times above it.

**Literature.** Beenakker and van Houten give the eΔ0/ħ step independent of junction parameters [C-009] (abstract).

**Alternatives.** Rn overestimated (series resistance), or Ic not that of the interface.

**Standard practice.** Compare with the ballistic limit and check Rn and Ic (P-11).

**Strongest reading.** The values are anomalous and unexplained; the sentence's word "approaching" cannot describe values above the limit.

A clean single-gap estimate could be raised somewhat by a larger gap on some bands, but Δ would need to reach about 1.9 to 2.0 meV, above the paper's own range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-009; paper: §3.1 p. 7
- **Would settle it:** Independent determination of the junction Rn and Ic.
- **Summary:** The measured values exceed the ballistic short-junction limit as well, so transparency cannot account for them.

### B-08: Junction D weakly coupled

**Claim (verbatim).** "Junction D shows a significantly reduced value (IcRn = 0.26 mV at 2 K), consistent with suppressed and weak coupling" (§3.1, p. 7)

**Internal evidence.** Fig. 1d: D about 22 µA against about 1 mA, a ratio near 50. Fig. 5a plots 0.17 mV (±0.05), the text 0.26 mV.

**Literature.** Suppressed coupling at intermediate angle agrees with Farrar et al. [C-001].

**Alternatives.** A poor interface in this one device would also suppress Ic.

**Standard practice.** One value per quantity (P-3).

**Strongest reading.** D's zero-voltage current and IcRn are more than an order of magnitude below the others.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.1 p. 7; Fig. 5a
- **Would settle it:** The Rn used for D in each place.
- **Summary:** D is far weaker than the others; its IcRn is 0.26 mV in the text and about 0.17 mV in Fig. 5a.

### B-09: Josephson energy ratios

**Check.** At 2 K, kBT = 2.76e-23 J. A: EJ = 1.055e-34 × 1.12e-3 / 3.20e-19 = 3.69e-19 J, EJ/kBT = 1.3e4. D (22.8 µA): 2.7e2. Both match the stated orders 10⁴ and 10². Whether A's current is the junction's is judged in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.1 p. 7
- **Summary:** The orders of magnitude recompute; they assume the measured current is the Josephson current.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-08
- Registry changes made in this phase: splits or merges, or none: none
