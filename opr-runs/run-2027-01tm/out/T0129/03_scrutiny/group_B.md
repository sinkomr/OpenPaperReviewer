# Group B: Anomalous Hall effect

### B-01: Anomalous Hall signal present

**Check.** Fig. 1(b) shows a low-field step that follows M(H) and vanishes above the ordering temperature. This is an ordinary, clear anomalous Hall signature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a,b)
- **Summary:** Hall loops track the magnetization.

### B-02: Anomalous Hall resistivity maximum

**Check.** Vector data give 2.11 µΩ cm at 180 K, falling to 0.54 at 270 K; MS falls from about 1.05 to 0.5 µB/f.u. The attribution to the falling moment is the natural reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** The maximum and fall of the anomalous Hall resistivity are as plotted.

### B-03: Scaling exponent 1.75

**Check.** A log–log fit of the 11 plotted points gives γ = 1.75 ± 0.03, matching the quoted 1.75 ± 0.02. Temperature is the implicit variable and MS changes by roughly 15% over 2–180 K, which the quoted uncertainty does not include (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** Refitting the plotted points reproduces the exponent.

### B-04: Mixed mechanisms from exponent

**Claim (verbatim).** "This suggests the contributions from both the intrinsic Berry curvature and the skew scattering mechanisms to AHE." (Sec. II.A, p.2)

**Internal evidence.** γ = 1.75 (Fig. 1d) lies between 1 and 2, so a combination of a linear and a quadratic term describes the data. The paper itself writes on p.2 that γ = 2 indicates "intrinsic Berry curvature or side contributions", but this sentence and the conclusions then assign the quadratic part to Berry curvature alone.

**Literature.** Side jump gives the same ρxx² dependence as the intrinsic term and is hard to distinguish from it [C-006]. Tian et al. show that separating contributions needs the residual resistivity as a second variable [C-007].

**Alternatives.** Side jump; changes of magnetization with temperature; bad-metal transport (σxx = 600–1240 Ω⁻¹cm⁻¹, below the 10⁴ boundary of the dirty regime [C-008]). The data do not follow the dirty-limit σAH ∝ σxx^1.6 law, which favours a largely scattering-independent term (P-8).

**Standard practice.** Vary disorder or thickness at fixed T, or use the residual-resistivity scaling (P-9).

**Strongest reading.** A skew-like term plus a scattering-independent (intrinsic and/or side-jump) term.

**Would settle it.** Scaling across samples of different residual resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; C-006; C-007
- **Summary:** A ρ² term cannot be assigned to intrinsic alone; side jump scales the same way.

### B-05: AHC peak 0.85 at 2 K

**Claim (verbatim).** "The σAxy (T) decreases as the temperature increases (Fig 1(e)), reaching a peak value of ∼ 0.85 Ω−1 cm−1 at 2 K." (Sec. II.A, p.2; Conclusion)

**Internal evidence.** Fig. 1(e) shows 0.92 Ω⁻¹cm⁻¹ at 2 K and 0.956 at 40 K. Inverting the Fig. 1(f) point (ρA 0.603 µΩ cm, ρxx 807 µΩ cm) with Eq. (2) gives 0.93. The text says a peak of ∼0.85 at 2 K.

**Literature.** Not applicable.

**Alternatives.** A typographical or version mismatch between text and figure.

**Standard practice.** Text and figure should agree (P-6).

**Strongest reading.** The AHC is small, about 0.9 Ω⁻¹cm⁻¹ at low T.

**Would settle it.** The tabulated σxy(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(e), 1(f)
- **Summary:** Plotted values are about 0.92 at 2 K, with the maximum 0.96 at 40 K.

### B-06: AHC temperature independent

**Claim (verbatim).** "The σAxy (T) does not show an appreciable change in the entire temperature range, indicating a scattering-independent induced AHE." (Sec. II.A, p.2)

**Internal evidence.** The plotted AHC is 0.92 (2 K), 0.85–0.96 up to 140 K, 0.75 (180 K), 0.60 (200 K), 0.44 (220 K), 0.25 (250 K), 0.15 Ω⁻¹cm⁻¹ (270 K). The statements of no appreciable change "in the entire temperature range", near-constancy "up to ∼ 200 K" and only weak dependence for 200–270 K are inconsistent with these points.

**Literature.** An intrinsic AHC in a ferromagnet is expected to follow the magnetization; MS roughly halves by 270 K (Fig. 1a), less than the sixfold fall.

**Alternatives.** Reduced magnetization; changes of band structure through the transition; additional scattering (the paper's suggestion for 200–270 K).

**Standard practice.** P-6.

**Strongest reading.** The AHC is constant to about ±7% from 2 to 140 K and 19% lower at 180 K, the window (2–180 K) to which Sec. II.A, p.2 restricts the scaling analysis, so the scattering-independent reading there survives a correction of this sentence.

**Would settle it.** σxy/MS against T with uncertainties.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(e)
- **Summary:** Fig. 1(e) falls by 35% at 200 K and sixfold by 270 K.

### B-07: FM/AFM cancellation of Berry curvature

**Claim (verbatim).** "Due to the coexistence of FM and AFM order, the FM component enhances the Berry curvature, whereas the AFM component suppresses it, resulting in a reduced net Berry curvature compared to a purely FM system." (Conclusion, p.5; Sec. II.A)

**Internal evidence.** Asserted. No calculation, no purely ferromagnetic reference and no tuning of the AFM component is shown. The argument that coexisting FM and AFM order "tend to partially restore symmetry macroscopically" does not identify any restored symmetry.

**Literature.** The paper's own comparison set includes the non-collinear antiferromagnets Mn3Sn and Mn3Ge, which have large anomalous Hall and Nernst responses (Fig. 3d,e), so antiferromagnetic order does not by itself suppress Berry curvature.

**Alternatives.** Small intrinsic response because no strongly curved bands lie near EF; bad-metal damping at σxx ≈ 10³ Ω⁻¹cm⁻¹ [C-008]; polycrystalline averaging.

**Standard practice.** A first-principles AHC for the measured magnetic structure (P-5).

**Strongest reading.** The AHC is small; why is open.

**Would settle it.** Calculated σxy for the neutron-refined structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Conclusion
- **Summary:** No calculation or comparison supports the sublattice-cancellation picture.

### B-08: Fit parameters of Eq. (3)

**Claim (verbatim).** "fitted values of askew and σintxy are found to be 0.0001 and ∼ 0.71 Ω−1 cm−1, respectively." (Sec. II.A, p.2, Fig. 1(f))

**Internal evidence.** With askew = 1×10⁻⁴ and σint = 0.71 Ω⁻¹cm⁻¹, Eq. (3) at ρxx = 807 µΩ cm gives 0.081 + 0.462 = 0.54 µΩ cm; the data point is 0.60 and the drawn line 0.64. Quoted parameters lie below the data by 0.06–0.16 µΩ cm from 2 to 160 K. The drawn line, through (807, 0.64), (1108, 1.08), (1403, 1.62) and (1544, 1.91), is reproduced by a = 3.0×10⁻⁴ and σ = 0.61, which is also the unweighted least-squares fit of the plotted points. Fig. 2(a) instead uses a ≈ 1.2×10⁻⁴ and σ = 0.71.

**Literature.** Not applicable.

**Alternatives.** A mistyped or older pair of parameters. Rounding 1×10⁻⁴ allows at most 1.5×10⁻⁴, half the value of the drawn line.

**Standard practice.** Quote parameters with uncertainties that reproduce the curve (P-7, P-10).

**Strongest reading.** The fit drawn in Fig. 1(f) has σint ≈ 0.61 Ω⁻¹cm⁻¹ and a skew coefficient about three times the quoted one.

**Would settle it.** The fit file with uncertainties, and a Fig. 2(a) made from the same parameters as Fig. 1(f).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Eq. (3)
- **Summary:** The quoted parameters, also used in Fig. 2(a), do not give the fit line drawn in Fig. 1(f).

### B-09: Intrinsic share of AHC

**Claim (verbatim).** "with an intrinsic contribution of ∼ 0.71 Ω−1 cm−1" (Conclusion, p.5; Sec. II.A ("∼ 80 %"))

**Internal evidence.** The value comes from a two-term fit of 11 points (2–180 K). With the quoted σint, 0.71/0.92 = 77% at 2 K. The line drawn in Fig. 1(f) corresponds instead to σ = 0.61 (claim B-08): 66% at 2 K, with the skew term 40% at 2 K and 23% at 180 K, not ~20% or less. No uncertainty is quoted on σint.

**Literature.** The ρxx² coefficient in this form contains side jump as well as intrinsic [C-006, C-007].

**Alternatives.** Side jump; magnetization change with T absorbed into the coefficients; using ρxx(T) instead of residual resistivity for the skew term [C-007].

**Standard practice.** P-9: residual-resistivity scaling and quoted uncertainties.

**Strongest reading.** About two thirds of the low-T AHC is described by a ρxx² term of about 0.6 Ω⁻¹cm⁻¹ (the drawn fit). This is 6×10⁻⁴ of e²/ha ≈ 970 Ω⁻¹cm⁻¹ (a = 3.994 Å [C-001]), a very small number to assign to any one mechanism.

**Would settle it.** Disorder-series scaling, or a calculated intrinsic value to compare with about 0.6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), Figs. 1(e,f); C-006; C-007
- **Summary:** The non-skew term is a majority, but the drawn fit gives 0.61, not 0.71, and it may include side jump.

### B-10: Intrinsic dominates at all T

**Claim (verbatim).** "It is evident that the intrinsic Berry curvature contribution dominates over the skew scattering contribution across the entire temperature range." (Sec. II.A, p.3, Fig. 2(a))

**Internal evidence.** Fig. 2(a) plots σint ρxx² = 2.18 µΩ cm at 200 K and 2.50 at 270 K. The measured ρAxy (Fig. 1c) is 1.87 at 200 K and 0.54 at 270 K. At 270 K the two fitted terms sum to 2.73, five times the measurement. The fit was restricted to 2–180 K, and p.2 says the transition affects ρAxy above about 200 K.

**Literature.** Fixed coefficients assume constant magnetization [C-007 separates only at fixed magnetic state].

**Alternatives.** Coefficients that scale with M(T); breakdown of the model near TC.

**Standard practice.** Show the model only where it was fitted and matches the data (P-10).

**Strongest reading.** Between 2 and 180 K, the fit range stated in Sec. II.A, p.2, the ρxx² term is larger than the linear term (also with the parameters of the drawn line). Restricting the sentence and Fig. 2(a) to that range leaves the conclusions standing.

**Would settle it.** A fit with M-dependent coefficients over the full range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. 1(c)
- **Summary:** Above 180 K the "intrinsic" term alone exceeds the whole measured signal.

### B-11: Hall angle 0.1%

**Claim (verbatim).** "The θAH (T) increases with rising temperature, reaching a peak value of ∼ 0.1 % near 180 K, and then decreases" (Sec. II.A, p.3, Fig. 2(b))

**Internal evidence.** σA ρxx from Fig. 1 gives 0.074% at 2 K (plot 0.073), 0.105% at 100 K (plot 0.092), 0.129% at 160 K (plot 0.101) and 0.125% at 180 K (plot 0.101). The order of magnitude holds.

**Literature.** Not applicable.

**Alternatives.** A different ρxx data set used for Fig. 2(b).

**Standard practice.** P-6.

**Strongest reading.** The Hall angle is about 0.1%.

**Would settle it.** The tabulated ρxx(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(e,f), 2(b)
- **Summary:** The plotted angle is below σA ρxx computed from the paper’s own data.

### B-12: SH temperature independent

**Claim (verbatim).** "SH (T) shows nearly temperature independent behavior, which further reflect the Berry curvature induced AHE." (Sec. II.A, p.3, Fig. 2(b))

**Internal evidence.** Plotted SH is 1.64×10⁻³ V⁻¹ at 2 K, 1.37 at 180 K and 0.62 at 270 K: about 17% variation to 180 K, then a factor of 2.2 more. The text defines SH = ρAxy/MS, which has different units from the V⁻¹ plotted (σAxy/M has V⁻¹).

**Literature.** A side-jump term would also give a nearly constant SH [C-006].

**Alternatives.** Side jump.

**Standard practice.** P-6.

**Strongest reading.** SH is roughly constant from 2 to 180 K.

**Would settle it.** A stated definition with M units, and the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** SH is flat only to about 200 K, and flatness does not single out Berry curvature.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-05, B-08
- Registry changes made in this phase: none
