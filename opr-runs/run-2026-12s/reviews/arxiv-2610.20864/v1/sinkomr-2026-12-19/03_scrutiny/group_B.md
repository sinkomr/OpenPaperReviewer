# Group B: Heat capacity, diffusivity and thermal conductivity

### B-01: Heat capacity measured and estimated; the estimate is used

**Check.** Fig. 3 gives the Neumann-Kopp Cp (268 J/kg K at 25 °C) with a quadratic through three points; Fig. S1 shows DSC and LFA values per specimen. The text says both were done and that Neumann-Kopp was used for all κ. Sanity check: 268 J/kg K × 0.123 kg/mol (molar mass 123.2 g/mol for equiatomic metals with 0.87 C, from standard atomic weights) = 33 J/mol K per formula unit, below the Dulong-Petit limit of 1.87 × 3R = 46.6 J/mol K, as expected at room temperature. The three-point quadratic gives R² = 1 for any three points (a cosmetic remark: the p. 14 statement carries no information).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both Cp routes are shown (Figs. 3, S1) and the estimate is used for all κ, as stated.

### B-02: The measured Cp is an "independent check" on Neumann-Kopp

**Claim (verbatim).** "The experimentally determined Cp values were used as an independent check on the magnitude and temperature dependence of the Neumann-Kopp estimates rather than as specimen-specific inputs for the thermal-conductivity calculation due to the variability in the experimental measurements." (p. 14)

**Internal evidence.** Fig. S1 (read from the embedded image, ±5 J/kg K): near 50 °C, DSC gives 345, 275, 292, 331, 314 J/kg K (S1750 to S1950; mean 311), LFA gives 307, 263, 298, 235, 274 (mean 275), Neumann-Kopp 277. For one specimen the two methods differ by up to a factor 1.41 (S1900: 331 against 235). DSC values are on average 12% above Neumann-Kopp; the DSC curves are flat or fall above 250 °C, unlike the rising Neumann-Kopp curve; no uncertainty is stated for Neumann-Kopp, DSC or LFA Cp. Spread between specimens (235-345) has no relation to grain size.

**Literature.** The unstable-carbide inputs (CrC, MoC, VC, WC "with rock salt structures") are built from the elements plus graphite, an approximation the authors acknowledge (p. 8). The JANAF source (C-011) was not opened.

**Alternatives.** The spread is measurement variability (the authors' reading, supported by the 41% disagreement between methods on one specimen), not real specimen differences.

**Standard practice.** An independent check is useful when its uncertainty is stated so that the agreement can be quantified (P-4, P-24). Here the check can confirm the magnitude only to about ±15-20%.

**Strongest reading.** Neumann-Kopp lies within the scatter of the measured Cp, which is ±15-20% at one temperature; temperature dependence is not confirmed by DSC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1 (p. 27); Fig. 3
- **Would settle it:** An uncertainty on the Neumann-Kopp Cp, from DSC on one specimen measured repeatedly, with a reference material.
- **Summary:** Measured Cp scatter (±15-20%) allows only a loose check of Neumann-Kopp, and the 'temperature dependence' is not confirmed.

### B-03: Diffusivity at room temperature and near 200 °C

**Check.** Fig. 4 (read at ±0.0001 cm²/s): near 22 °C S1750 0.0252, S1800 0.0255, S1850 0.0246, S1900 0.0250, S1950 (at ≈38 °C) 0.0252; near 195 °C 0.0280-0.0289. "~0.025" and "~0.029" are right. The five curves lie within a band of ±1.8% at room temperature; S1850 is lowest at all temperatures to 172 °C, and its error bar does not overlap S1800's at room temperature (0.0246 ± 0.0003 against 0.0255 ± 0.0005). "Overlapping error bars" is mostly correct; error bars are the SD of three flashes on one specimen (stated).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values read from Fig. 4 match the stated 0.025 and 0.029 cm²/s.

### B-04: κ of 6.8-7.1 W/m K at room temperature

**Claim (verbatim).** "Thermal conductivity values were in the range of 6.8-7.1 W m-1 K-1 at room temperature" (Abstract)

**Internal evidence.** Fig. 5 near 22 °C: 6.75 (S1850), 7.05, 7.07, 7.10 (±0.05): these fit 6.8-7.1. S1950 has no point at room temperature; its lowest point, 7.26 at ≈38 °C, is the one plotted at 28.8 µm in Fig. 6b (7.25 ± 0.1), outside the quoted range by more than the reading uncertainty. Recomputing κ = D ρ Cp from Fig. 4, Table 1 and the Fig. 3 fit gives 7.08, 7.13, 6.92, 7.12, 7.27 W/m K (S1750 to S1950; Cp(22 °C) = 267, Cp(38 °C) = 274 J/kg K): all agree with the plot within 1% except S1850, where the plotted 6.75 is 2.4% lower than the recomputed 6.92 (Archimedes density 10.53 g/cm³ would need to be 10.27). The absolute scale rests on the Neumann-Kopp Cp, whose uncertainty (see B-02) is not carried into κ: with the DSC mean (12% above) κ would be about 12% higher.

**Literature.** Ref. [10] reports κ ≈ 7-9 W/m K at room temperature for its four specimens (C-002).

**Alternatives.** The range reflects specimen-to-specimen scatter, not a quoted uncertainty.

**Standard practice.** An absolute κ carries an uncertainty from thickness, Cp, density and diffusivity (P-3, P-4); no combined value is given.

**Strongest reading.** Four specimens measured at about 22 °C give 6.75-7.10 W/m K and the fifth 7.26 W/m K at about 38 °C, on a Cp scale uncertain by about ±12%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (p. 18); Fig. 6b (p. 20); Fig. S1
- **Would settle it:** The S1950 value at room temperature and an uncertainty on κ that includes Cp.
- **Summary:** The 6.8-7.1 range omits S1950 (7.25 near 38 °C) and the absolute scale carries an unquantified Cp uncertainty.

### B-05: No systematic grain-size dependence of κ

**Claim (verbatim).** "Thermal conductivity values ... showed no systematic dependence on grain size within the investigated range." (Abstract)

**Internal evidence.** Fig. 5 and Fig. 6b: at about 22 °C (S1950 at 38 °C) κ is 7.05, 7.07, 6.75, 7.10, 7.25 W/m K at 9.3, 13.3, 18.7, 21.5, 28.8 µm: non-monotonic, Spearman ρ = +0.7, not significant for n = 5, with the S1950 point at a higher temperature (κ rises about 0.02 W/m K per K). At 195 °C κ is 9.68-10.1 with S1950 highest. Diffusivity, which has no density factor, has a negative sign of association with grain size at all six temperatures of Table S1 (see B-07, E-01). One specimen per condition and between-specimen scatter of about ±1.3% (SD) to ±1.8% in D and ±3% in κ define the resolution: an effect of about 5% or more over the factor-3 grain-size range would have been seen; a few-per-cent effect would not.

**Literature.** For grain boundaries to change κ by a percent at 10-30 µm, a thermal boundary resistance of order 10⁻⁷ m² K/W would be needed: κeff/κ = 1/(1 + κR/d) with κ = 7 W/m K and d = 9.3 µm gives 0.9992, 0.9925, 0.93 for R = 10⁻⁹, 10⁻⁸, 10⁻⁷ m² K/W, and 29 µm gives 0.9998, 0.9976, 0.976. The values of R are my assumptions (an assumed typical range for ceramic interfaces, not taken from a source; the abstract of Swartz and Pohl, C-010, covers thermal boundary resistance in general and gives no such values). On this estimate the difference between the two ends of the series is below 1% unless R exceeds about 10⁻⁷ m² K/W, i.e. a null is the expected result, which the paper partly says (pp. 19-20) and which D-04 takes up.

**Alternatives.** (i) A real small effect hidden by scatter; (ii) a real effect cancelled by co-varying composition (A-05); (iii) genuinely none. The paper's own caveat (p. 20) confines the claim to this range.

**Standard practice.** For a null, a bound on the effect size is given (P-19); none is. A positive control with a sub-µm specimen would show the measurement can see a boundary effect (P-6); none is shown, an optional addition.

**Strongest reading.** No dependence of κ on grain size was resolved between 9.3 and 28.8 µm, at a resolution of a few per cent, with one specimen per condition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4-5; Fig. 6b; Table S1
- **Summary:** κ is non-monotonic in grain size within about ±3%; no dependence is resolved, as written.

### B-06: κ differences attributed to bulk density

**Claim (verbatim).** "the remaining differences in 𝜅 are attributed primarily to small differences in bulk density rather than to a strong grain size controlled diffusivity effect." (p. 17)

**Internal evidence.** Bulk densities (Table 1) vary by ±1% (10.46-10.66) while κ at room temperature varies by ±3%. The lowest κ (S1850, 6.75) belongs to a specimen with a mid-range density (10.53; the lowest is S1800 with 10.46, κ 7.07). The rank order of density (S1800, S1750, S1850, S1950, S1900) and of κ (S1850, S1750, S1800, S1900, S1950) has Spearman ρ = 0.5 (n = 5). Diffusivity differences (±1.8%) are of the same size as density differences, and they offset in some cases (S1900 has the highest density and a D below S1800's). No calculation of the density effect is given.

**Literature.** None cited.

**Alternatives.** Small differences in D and in Cp (specimen-specific Cp varies ±15%, Fig. S1), in thickness or in defect content.

**Standard practice.** A stated attribution is checked by recomputing κ with density fixed (P-7, P-15).

**Strongest reading.** Density explains part of the 1-2% spread, not the 4-5% lower κ of S1850.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Figs. 4-5
- **Would settle it:** κ recomputed with a common density, shown against the plotted κ.
- **Summary:** Density spread (±1%) is too small and does not follow the order of κ (S1850), so the attribution is not shown.

### B-07: The diffusivity association is "isolated"

**Check.** Table S1 and the text agree (p = 0.0069, ρ = -1.0, exact p = 0.0167; I recomputed the exact two-sided p for n = 5 and ρ = ±1 as 2/5! = 0.0167). The statement "the data do not demonstrate a robust grain size dependence" is correct as written: five points per test do not give robust evidence either way. Three remarks belong to E-03: all six slopes and all six Spearman coefficients are negative (-1.3% to -4.6% of D over the 19.5 µm range); the six tests share the same specimens and are not independent; a negative association is opposite to the sign grain-boundary scattering predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The statement that the data do not demonstrate a robust dependence is true as written.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
