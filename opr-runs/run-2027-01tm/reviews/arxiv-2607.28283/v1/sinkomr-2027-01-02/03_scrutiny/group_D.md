# Group D: Hall fitting and XMR mechanism

### D-01: Electron-dominated Hall

**Check.** Fig. 5a shows negative ρxy(H) slopes at all temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Negative slope at all temperatures.

### D-02: 2 K carrier parameters

**Claim (verbatim).** "The obtained carrier densities and mobilities at 2 K are ne1 = 5.86(4)" (§5, p. 9; Fig. 5c–e; Table S7)

**Internal evidence.** Recomputed with the two-carrier Drude tensor from the quoted values (electrons 5.86×10²¹ cm⁻³, 328 cm²/Vs; holes 6.16×10¹⁸ cm⁻³, 6075 cm²/Vs): (a) ρ0 = 3.2×10⁻⁶ Ω cm, while the quoted MR and Fig. 4a give ρ0 = 1.85×10⁻⁵/173.6 = 1.1×10⁻⁷ Ω cm (Fig. 4c reads about 1.8×10⁻⁷): a factor of 13–30 (the H∥b 14 T value and its 150 % MR give 2.4×10⁻⁷). The measured ρxx at only 1 T (H∥c, 2 K, about 9.5×10⁻⁷ Ω cm, Fig. 4a) is already below the fit's zero-field value, and the MR mismatch does not depend on sample geometry. (b) MR at 14 T = 2 %, against 17258 % measured. (c) ρxy(4 T) = −0.40 µΩ cm, matching the data, but ρxy(14 T) = −1.48 µΩ cm, against the ordinary-Hall curve of about −2.4 µΩ cm in Fig. 6a. The standard errors quoted (e.g. 5.86(4)) come from a fit to ρxy over |H| ≤ 4 T only and do not reflect this.

**Literature.** The multi-carrier approach is attributed to [76] [C-001].

**Alternatives.** A misprinted mobility, or a fit with different values in Table S7, would change the numbers; the text values as printed cannot describe this sample.

**Reply from the paper.** The fit was made to ρxy, which it reproduces at low field (Fig. 5c). A fit of ρxy alone does not fix the parameters; any Drude reading of them must still give the measured ρ0.

**Standard practice.** Fit ρxx(B) and ρxy(B) together, or constrain σ(0) to the measured value (P-9).

**Strongest reading.** The low-field Hall slope is consistent with a majority electron density near 6×10²¹ cm⁻³.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9 values; Fig. 4a–d; Fig. 6a
- **Would settle it:** A simultaneous fit of σxx and σxy over 0–14 T with residuals shown.
- **Summary:** The quoted carriers give ρ0 13–30 times too large and 2 % MR instead of 17000 %.

### D-03: Lifshitz transition

**Claim (verbatim).** "Such an evolution may correspond to a Lifshitz transition[77] in light of the band structure of DyB4" (§5, p. 9; Fig. 5f)

**Internal evidence.** The change rests on the fitted minority carriers (about 0.1 % of the density). Fig. 5f is a schematic.

**Literature.** None for DyB4.

**Alternatives.** Fit degeneracy when a pocket carries little weight, and changes of scattering at TQ.

**Standard practice.** Quantum oscillations or ARPES across TQ.

**Strongest reading.** The low-field Hall curvature changes across TQ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5d–f
- **Would settle it:** Quantum-oscillation frequencies on both sides of TQ.
- **Summary:** Hedged, and rests on a fit that does not describe the data.

### D-04: Not compensated

**Claim (verbatim).** "The hole carrier density is about three orders of magnitude lower than that of the dominant electrons, indicating a substantial deviation from the electron-hole compensation mechanism typically used to account for XMR." (§5, p. 9)

**Internal evidence.** The densities come from the fit in D-02. With one carrier of n = 5.86×10²¹ cm⁻³ and the measured ρ0, the mobility would be about 6000–10⁴ cm²/Vs, not 328 (calculation). The review [C-005] gives MR ≈ (µ_avg B)² for compensated carriers; 17258 % at 14 T then implies µ_avg ≈ 9×10³ cm²/Vs.

**Literature.** [C-005] notes XMR can occur without compensation, with high mobility.

**Alternatives.** Near compensation of two large, high-mobility pockets gives small ρxy/ρxx and non-saturating MR, both seen here; the fit does not exclude it.

**Standard practice.** A joint fit, or quantum oscillations, to fix the pocket sizes.

**Strongest reading.** Not established either way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 9; Fig. 4; Fig. 5a; C-005
- **Would settle it:** Joint σxx/σxy fit or quantum oscillations.
- **Summary:** Rests on densities from a fit that fails the resistivity.

### D-05: Hole-pocket mechanism of XMR

**Claim (verbatim).** "the XMR observed in DyB4 is more likely to be attributed to steep linear dispersion and the emergence of the high-mobility small hole pocket at low temperatures." (§5, p. 9; §7, p. 12; Fig. 5f)

**Internal evidence.** The paper's own 2 K parameters give a hole share of the zero-field conductivity of 1.9 % and an MR of about 2 % at 14 T (two-carrier Drude calculation), four orders of magnitude below the measured 17258 %. The argument σxx ≈ σ0/(ωcτ)² applies to one pocket: conductivities of parallel pockets add, so suppressing a minority pocket cannot raise ρxx much while the majority pocket (µB ≈ 0.46 at 14 T) keeps conducting. Whatever the electron parameters, the quoted hole pocket (σ = neµ ≈ 6×10³ Ω⁻¹cm⁻¹) is under 0.2 % of the measured zero-field conductivity (4×10⁶ to 9×10⁶ Ω⁻¹cm⁻¹), so removing it cannot change ρxx appreciably. 'Steep linear dispersion' is from DFT and is not tied to the fitted pocket.

**Literature.** [C-005] lists high mobility among XMR factors, for the carriers that dominate conduction.

**Alternatives.** High mobility of the dominant carriers (near 10⁴ cm²/Vs from ρ0), with or without compensation.

**Reply from the paper.** The wording is hedged ('more likely') and a linear band can give large MR by other routes. The argument actually made (p. 9) is the Drude expression applied to the hole pocket, and the numbers above rule that out.

**Standard practice.** Show that the proposed carriers reproduce ρxx(B) (P-9).

**Strongest reading.** DyB4 has XMR; its mechanism is not identified.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9 fit values; Fig. 4a,d
- **Would settle it:** A transport model that reproduces ρ0, ρxx(14 T) and ρxy together.
- **Summary:** The paper's own carrier values give 2 % MR, not 17000 %.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
