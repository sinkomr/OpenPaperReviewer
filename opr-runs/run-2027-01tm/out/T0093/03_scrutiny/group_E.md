# Group E: Anomalous and topological Hall effect

### E-01: Hall decomposition

**Claim (verbatim).** "the low-temperature ordinary Hall resistivity is described by the multi-carrier model in the low-field region, while an additional field-independent AHE term is included" (§6, p. 10; Fig. 6a; Fig. S20)

**Internal evidence.** All of ρA, ρAHE, ρT and the AHC follow from this subtraction. The text (p. 10) fits the multi-carrier background at low field and adds a constant for the saturated state, without stating the high-field parameters; the background spans two metamagnetic transitions, after which the paper's own DFT predicts large band splitting. The printed 2 K parameters give −1.48 µΩ cm at 14 T, not the −2.4 µΩ cm drawn as ρOHE; the difference (≈0.9 µΩ cm) exceeds the anomalous term (0.5 µΩ cm). A field-independent constant above saturation cannot be separated from the background without an independent constraint.

**Reply from the paper.** The saturated state may have been fitted with its own carrier parameters plus the constant (p. 10; Fig. S20, not available), and a step at the transitions is visible in the raw ρxy (Fig. 6a). The step therefore stands, while the size of ρA at 14 T still rests on a fit the reader cannot see. The headline quantities survive in narrowed form (E-02), so the severity is Major.

**Literature.** The AHE ∝ M form is cited to [4] [C-004].

**Alternatives.** A different high-field background (carrier changes across the transitions) gives a different ρA, including at 14 T.

**Standard practice.** Show the raw fit, its range, and the sensitivity of ρA to the background model (P-2, P-4).

**Strongest reading.** ρxy has a step-like change in the transition window beyond a smooth background.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, p. 9–10
- **Would settle it:** Decomposition repeated with at least two backgrounds, one fitted in the saturated state, with the spread quoted.
- **Summary:** The drawn background does not follow from the printed fit; its high-field form is not shown.

### E-02: Size of the AHC

**Claim (verbatim).** "More remarkably, the maximum total AHC reaches an extremely large value of 14090" (§6, p. 10; abstract; Fig. S21)

**Internal evidence.** The 14 T values reproduce from Fig. 6b and Fig. 4a: 0.50 µΩ cm/(18.5 µΩ cm)² = 1.46×10³ (quoted 1478), and about 3.2×10³ at 10 K (quoted 3134). The maximum sits in the transition window, where ρxx is small and field dependent and ρA is the difference of a measured step and an extrapolated background; no uncertainty is given and the figure showing it was not available. At 3 K the quoted pure-AHE maximum (20332) exceeds the total (16135) by the ρT term of E-06.

**Literature.** None needed.

**Alternatives.** Background choice (E-01) and any field offset between the M and ρ specimens change ρA where it is divided by a small ρxx².

**Standard practice.** Propagate background and ρxx uncertainties.

**Strongest reading.** An anomalous Hall step of order 0.1–0.5 µΩ cm accompanies the magnetization; in a low-resistivity crystal this corresponds to a large Hall conductivity of order 10³ Ω⁻¹cm⁻¹ or more, of uncertain value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 6a,b; p. 10
- **Would settle it:** ρA with propagated uncertainty at the field of the maximum, for more than one background.
- **Summary:** An anomalous signal exists; its quoted size depends on an unverified subtraction.

### E-03: Skew-scattering scaling

**Claim (verbatim).** "The AHC at 14 T follows the scaling relation with an exponent approaching 1" (§6, p. 10; Fig. 6d)

**Internal evidence.** Several of the 14 T stars in Fig. 6d do not follow the dashed line: they fall from about 10³ to about 40 Ω⁻¹cm⁻¹ at nearly constant σxx ≈ 10⁵. From Fig. 4a and 6b, σxx(14 T) changes only by a factor of two (5.4×10⁴ to 1.07×10⁵), and σA goes from 1.5×10³ (2 K) to 3.2×10³ (10 K) and back to 5×10² (16 K) at almost the same σxx. At fixed 2 K, between 7 and 14 T ρA is constant while ρxx rises 2.8 times, so σA ∝ σxx^2.0, not ^1 (calculation). σxx at 14 T is set mainly by orbital MR, not by a scattering time.

**Reply from the paper.** The low-temperature stars (about 2–10 K) do follow the dashed line in Fig. 6d, and the caption itself places DyB4 below the usual skew-scattering range, calling the regime unconventional. The claim therefore holds for that subset only; it does not show that scattering sets the AHC.

**Literature.** Nagaosa et al. [C-004] place skew-scattering dominance at σxx ≳ 10⁶ Ω⁻¹cm⁻¹ and an approximately σxx-independent regime at 10⁴–10⁶, where DyB4 lies.

**Alternatives.** σA ≈ ρA/ρxx² with a field- and T-dependent ρxx from ordinary MR produces apparent power laws.

**Standard practice.** Vary disorder at fixed magnetization and low field (P-12).

**Strongest reading.** Over the lowest temperatures, σA(14 T) and σxx(14 T) rise together.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d, Fig. 6b, Fig. 4a; C-004
- **Would settle it:** σA against zero-field-like σxx across crystals of different residual resistivity.
- **Summary:** Only the low-temperature points follow the line; the exponent does not identify skew scattering.

### E-04: Cooperative origin of the AHC

**Claim (verbatim).** "large anomalous Hall conductivity arising from cooperative intrinsic Berry curvature and skew scattering" (Abstract; §6, §7)

**Internal evidence.** Neither part is isolated. The computed intrinsic value (400–600) is for the CFM state with an adjusted Fermi level and is smaller than the measured values; the excess is assigned to skew scattering on the basis of E-03, which holds only for the low-temperature points and does not isolate a scattering term. No fit separates σ_int from σ_skew (for example ρAH = a ρxx + b ρxx²).

**Reply from the paper.** §6–§7 word the mechanism as 'likely', and the computed intrinsic value (Table S5, Fig. 3e) gives the Berry-curvature part a basis in theory. The large AHC is judged separately (E-02). The attribution stated in the abstract is not shown for either part: the computation says a Berry-curvature term should exist, not how much of the measured value it is, and nothing isolates skew scattering.

**Literature.** [C-004] describes the separation through the dependence on residual resistivity.

**Alternatives.** Error in the ordinary-Hall background; large ordinary MR entering ρxx; other extrinsic terms.

**Standard practice.** Scaling with controlled disorder.

**Strongest reading.** The origin of the anomalous Hall signal is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d, §3, §6; C-004
- **Would settle it:** Samples of varied residual resistivity, analysed in a common magnetic state.
- **Summary:** Skew scattering is not shown and the terms are not separated.

### E-05: AHC among the largest

**Claim (verbatim).** "Such a large value of AHC is among the largest ones observed in the reported AHE systems" (§6, p. 10)

**Internal evidence.** As plotted, 1.4–1.6×10⁴ is below the MnGe film (≈4×10⁴) and La3MgBi5 (≈4×10⁴) but above most entries.

**Literature.** The comparison values were not checked against their sources.

**Alternatives.** See E-02.

**Standard practice.** Compare values with uncertainties.

**Strongest reading.** If the subtraction holds, the value is high among reported ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 6d
- **Would settle it:** As for E-02.
- **Summary:** Conditional on the subtraction.

### E-06: Residual Hall peak of 0.3 µΩ cm

**Claim (verbatim).** "Besides, the topological Hall resistivity is extracted to be approximately 0.3" (§6, p. 11; Fig. 6a,c)

**Internal evidence.** ρT = ρA − Rs·M peaks at 4.6 and 5.8 T (2 K), each where the ρA step lags the scaled M step by a few tenths of a tesla (Fig. 6a). M was measured on a different specimen shape from the about 0.15 mm transport plates, and no demagnetization correction is described. With µ0Ms ≈ 1.65 T, so µ0M ≈ 0.4 T midway through the first step and ≈1.25 T midway through the second, a difference in demagnetizing factor of 0.2–0.4 (rectangular-prism estimate, shapes partly unknown) shifts the applied transition field by about 0.1–0.2 T and 0.25–0.5 T, comparable to the lags in Fig. 6a and enough to produce much of the two peaks. In the plateau, where a field offset does not act, |ρA| ≈ 0.13 against |ρAHE| ≈ 0.26 µΩ cm.

**Literature.** Kimbell et al. [C-002] note that assuming AHE ∝ M is not valid when regions or components have different coefficients.

**Alternatives.** (1) Field offset from demagnetization. (2) An anomalous Hall coefficient that differs between magnetic phases or follows ρxx(H), which changes strongly here. Either reproduces a residual without spin chirality.

**Standard practice.** Measure M and ρxy on the same crystal, or correct both to internal field (P-10).

**Strongest reading.** A residual of up to 0.3 µΩ cm remains after subtracting one coefficient times M; part of it (about 0.1) persists in the plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a,c; §8 sample geometry; C-002
- **Would settle it:** M(H) and ρxy(H) on the same polished plate.
- **Summary:** A residual exists; its peaks can arise from a field offset between specimens.

### E-07: Chirality-driven THE

**Claim (verbatim).** "and scalar-spin-chirality-driven topological Hall responses." (Abstract; §6, §7)

**Internal evidence.** The link to chirality is that ρT is nonzero in the fields assigned to NCP and NCFM. No calculation of the expected Hall signal, and no test of a phase-dependent Rs or a demagnetization offset, is shown. The NCFM assignment is itself uncertain (A-03).

**Reply from the paper.** A residual of about 0.1 µΩ cm remains in the plateau, where a field offset does not act and where the refinement is said to give nonzero chirality (§2). That does not carry the claim: the refinement and chirality values were not available (A-06), a single Rs is assumed across different magnetic phases, and Rs itself comes from the unsecured high-field background (E-01). A Hall residual is not yet a topological Hall response, so no narrower form of the headline statement is established.

**Literature.** [C-002] is cited by the paper for the fragility of THE textures; it also warns that the subtraction used here can mimic a THE.

**Alternatives.** As in E-06.

**Standard practice.** Same-specimen M, and a phase-resolved AHE model.

**Strongest reading.** A Hall residual coincides with the intermediate-field window.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 6a,c; C-002
- **Would settle it:** Same-crystal M and ρxy with demagnetization correction; the residual should survive.
- **Summary:** Ordinary artefacts of the subtraction are not excluded.

### E-08: THE opposes AHE

**Claim (verbatim).** "the topological Hall contribution does not enhance the anomalous Hall response in DyB4. Instead, it partially compensates for the AHE contribution" (§6, p. 11)

**Internal evidence.** ρT and ρAHE have opposite signs by construction of ρT = ρA − ρAHE whenever ρA is smaller in magnitude than Rs·M.

**Literature.** None.

**Alternatives.** A smaller Rs in the intermediate phase gives the same result.

**Standard practice.** As E-06.

**Strongest reading.** |ρA| is below Rs·M in the intermediate window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 6a
- **Would settle it:** As for E-06.
- **Summary:** Follows from the subtraction, not an independent finding.

### E-09: Weak coupling limits THE

**Claim (verbatim).** "This discrepancy may be attributed to the relatively weak coupling between the highly localized Dy-4f moments" (§6, p. 12)

**Internal evidence.** No estimate of the coupling or of the expected emergent field is given.

**Literature.** None for the value in DyB4.

**Alternatives.** Short-period textures with cancelling chirality; momentum-space effects; the residual not being a THE. The resistivity drop below TN (Fig. 4c) indicates that the moments scatter carriers substantially.

**Standard practice.** Quantitative estimate.

**Strongest reading.** A hedged suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6; Fig. 4c
- **Would settle it:** A calculation of the net chirality and exchange coupling.
- **Summary:** Hedged suggestion without a quantitative test.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-07
- Registry changes made in this phase: none
