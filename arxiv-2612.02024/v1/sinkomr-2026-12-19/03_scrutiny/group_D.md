# Group D: Recombination results

### D-01: B = (1.3 ± 0.5)×10⁻⁹ cm³ s⁻¹ and C = (1.5 ± 0.5)×10⁻²⁷ cm⁶ s⁻¹

**Claim (verbatim).** "At carrier densities of ∼ 1018 cm−3 , we extract recombination coefficients of B = (1.3 ± 0.5) × 10−9 cm3 s−1 and C = (1.5 ± 0.5) × 10−27 cm6 s−1" (Conclusions, p.9; Table II)

**Internal evidence.** Table II lists the values; the uncertainties are "estimated from the range of values that still reproduce the measured kinetics of both films" (p.6) with no criterion, no fit statistic and no B–C covariance. The data shown are one fluence per film (C-02), spanning mean densities 8.6×10¹⁷ and 3.3×10¹⁸ cm⁻³ and the depth gradient inside each film (≈ 5×10¹⁷ to 7×10¹⁸). Fits of the 233 nm film agree with the spectra within about 25–30% in peak amplitude at 2000 ps (Fig. 5f: 0.44 vs 0.34×10⁻²) and better at 1 ps; fits of the 355 nm film are worse (SM Fig. S6: model above data by ≈ 30% at 845 nm and ≈ 50–100% at 675 nm; ±1×10⁻³). Inputs not propagated into ±: A (C-04), the prescribed C_S (C-09), fitted C_BF, D(t) (C-08), C_e (C-05). The N scale rests on the fluence definition (Q-1): if Φ is the pulse energy divided by the FWHM area, the peak fluence at the beam centre is 1/1.44 = 0.69 of it (Gaussian beam), which would change B by ×1.44 and C by ×2.1 if uncorrected, both larger than the quoted ± ranges.

**Literature.** Esser et al. report a quadratic process above 5×10¹⁸ cm⁻³ with trapping below (C-001); Scholz et al. a third-order coefficient 2.3×10⁻²⁹ cm⁶ s⁻¹ (C-002). The present C is 65× the latter (D-07).

**Alternatives.** First-order trapping (C-04), a change of the probe cross-section per carrier (C_S), diffusion (F-02), and the N scale can each trade off against B and C.

**Standard practice.** B and C should come from a global fit of a fluence series spanning an order of magnitude, with a joint confidence region (P-3, P-4, P-10, P-24, P-25).

**Strongest reading.** In the model with the SM inputs, B of order 10⁻⁹ cm³ s⁻¹ and C of order 10⁻²⁷ cm⁶ s⁻¹ reproduce the main features of the 233 nm film's spectra at 50 μJ cm⁻² and, less well, of the 355 nm film at 21 μJ cm⁻². The ± ranges and their independence of other inputs are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Table II, Fig. 5f, SM Fig. S6; C-001; C-002
- **Would settle it:** A global fit of the full fluence series for both films with B, C, A free, giving the joint confidence region, and the fluence definition.
- **Summary:** B and C are of the right order within the model, but ranges, fluence scale and degeneracies are unquantified.

### D-02: τ_c ≈ 10 ps near the surface

**Check.** At N₀(0) = 8.0×10¹⁸ cm⁻³ (A-06): BN = 1.04×10¹⁰, CN² = 9.6×10¹⁰, A = 10⁵ s⁻¹, sum 1.06×10¹¹ s⁻¹, so τ_c = 9.4 ps; at 7.8×10¹⁸ (Phase 3 value) 9.9 ps; at 7.0×10¹⁸ (the 1 ps value in Fig. 6c) 12 ps (recomputed). Agrees with "approximately 10 ps", conditional on B and C (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** With Table II and N = 7.0–8.0×10¹⁸ cm⁻³, τ_c = 9–12 ps.

### D-03: Crossover density N* and the orders

**Check.** N* = B/C = 1.3×10⁻⁹ / 1.5×10⁻²⁷ = 8.7×10¹⁷ cm⁻³ (stated ≈ 9×10¹⁷). At ⟨N₀⟩ = 8.6×10¹⁷ (355 nm, 21 μJ cm⁻²): BN = 1.1×10⁹ s⁻¹, CN² = 1.1×10⁹ s⁻¹, "comparable". At 3.3×10¹⁸: CN²/BN = N/N* = 3.8, Auger dominates. Arithmetic follows from Table II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** N* and the stated ratios follow from Table II; they inherit its uncertainties.

### D-04: Dominant recombination order depends on density

**Claim (verbatim).** "shows that, in the density range studied here, the dominant recombination order depends on the injected carrier density." (Sec. III E, p.9)

**Internal evidence.** With B and C both non-zero the crossover at N* is a mathematical consequence. With the quoted ranges N* spans 4×10¹⁷ to 1.8×10¹⁸ cm⁻³ (0.8×10⁻⁹/2.0×10⁻²⁷ to 1.8×10⁻⁹/1.0×10⁻²⁷), inside the data's density range, so a crossover is consistent with the data. What is not shown is that both terms are needed: no fit with C = 0 or B = 0 is presented.

**Literature.** Esser et al. found a quadratic process above 5×10¹⁸ cm⁻³ and trapping below (C-001); Scholz et al. a purely third-order law at higher densities (C-002). A density-dependent order is physically plausible; it is also what a first-order trapping term plus a single higher order would look like.

**Alternatives.** (i) First-order trapping plus Auger only (C-04, C-001); (ii) B absorbing a cross-section change (C_S); (iii) diffusion.

**Standard practice.** Compare the full model with single-order and with first-plus-one-order alternatives on all fluences (P-6, P-8, P-24).

**Strongest reading.** In a model with both terms, the crossover lies near 10¹⁸ cm⁻³, inside the data range; the data have not been shown to require both.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9, Table II; C-001; C-002
- **Would settle it:** Fits of all fluences with C = 0, B = 0 and A free, compared by residuals.
- **Summary:** A crossover near 10¹⁸ cm⁻³ follows from B and C; the need for both terms is not tested.

### D-05: Comparison with Esser et al.'s B

**Check.** 1.3×10⁻⁹ / 6×10⁻⁹ = 0.22, so B is 4.6× lower (recomputed). The abstract of ref. [21] does not give the value or the "∼ 20 ps" fitting window (C-001), so the reason offered is unverified, and it is not tested by fitting the paper's own data restricted to early delays. At N = 10¹⁹ cm⁻³ the paper's total rate BN + CN² = 1.6×10¹¹ s⁻¹ corresponds to an effective second-order coefficient of 1.6×10⁻⁸ cm³ s⁻¹, 2.7× Esser's value, so the two are not far apart in the regime where Esser's process was identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-001
- **Would settle it:** The text of [21, 31, 32] giving B and the fit window, and a restricted-window fit of the paper's data.
- **Summary:** B is 4.6× below Esser's value; the stated reason is untested and unverified.

### D-06: Comparison with Scholz et al.'s k₃

**Check.** Ratio 1.5×10⁻²⁷ / 2.3×10⁻²⁹ = 65.2, as stated. The abstract of ref. [24] confirms k₃ = (2.3 ± 0.6)×10⁻²⁹ cm⁶ s⁻¹ and a third-order conclusion (C-002); the density range 10¹⁹–10²⁰ cm⁻³ and the "~100 ps" window are not in the abstract and were not verified. Films: 25 nm versus 233/355 nm; pump 390/400/650 versus 520 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratio and k₃ are confirmed; the cited density and delay ranges are not in the abstract.

### D-07: "Addresses long-standing uncertainties"

**Claim (verbatim).** "This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films." (Abstract)

**Internal evidence.** The paper gives one (B, C) pair, from two films of one recipe, with the shortcomings of D-01 and D-04. It compares with two earlier values (D-05, D-06) but does not reconcile them. The paper itself puts Scholz's data at 10¹⁹–10²⁰ cm⁻³ (p.9; not in the abstract, unverified), while its own densities are at most about 8×10¹⁸ (surface, before decay), so the two data sets may not share a density. Evaluating this paper's rate law at 7×10¹⁸ and at 10¹⁹ (the latter an extrapolation) gives BN + CN² = 8.3×10¹⁰ and 1.6×10¹¹ s⁻¹, while Scholz's k₃N² is 1.1×10⁹ and 2.3×10⁹ s⁻¹: about 70× apart (recomputed; this is the 65× ratio of the coefficients, plus the B term). "Dominant order depends on density" does not explain a factor of 65 in a coefficient that both analyses treat as constant third-order. (Phase 7 correction: Phase 3 had taken "carrier densities larger than 5×10¹⁸ cm⁻³" in Scholz's abstract as the range of Scholz's own data; that phrase refers to the bimolecular mechanism suggested earlier, C-002.)

**Literature.** C-001 and C-002; Tanguy et al. had already separated electronic and thermal contributions (C-010).

**Alternatives.** Differences of film thickness (25 nm vs 233/355 nm), pump wavelength, defect density, fluence definition, and the model's assumed inputs (C-01).

**Standard practice.** For a tier-3 resolution of a literature dispute: fits spanning the earlier regimes, on films comparable with the earlier ones, with an independent method (P-12, P-13, P-24).

**Strongest reading.** The paper reports a new, model-dependent estimate of B and C at 5×10¹⁷–7×10¹⁸ cm⁻³ that differs from both earlier reports and suggests a crossover near 10¹⁸ cm⁻³. It does not resolve the earlier disagreement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9, Table II; C-001; C-002
- **Would settle it:** The same analysis on the 25 nm film conditions of Scholz et al. and on a thick film at 10¹⁹ cm⁻³, plus a single-order versus mixed-order comparison.
- **Summary:** A new model-dependent estimate that differs from both earlier reports; its C is 65× Scholz's k₃ and the difference is not explained.

### D-08: Single-wavelength kinetics can mislead

**Claim (verbatim).** "Our results demonstrate that interpreting single-wavelength decay kinetics to infer carrier dynamics without explicit consideration of a temporally evolving effective carrier mobility and temperature-dependent changes near the absorption edge can lead to erroneous conclusions." (Sec. III E, p.8)

**Internal evidence.** No single-wavelength analysis of these data is shown, nor a comparison of its B, C with the full-model values; no earlier data set is re-analysed. What is shown is that the full model reproduces the broadband spectra, not that a simpler analysis misleads.

**Literature.** Tanguy et al. note that electronic and thermal contributions can be distinguished by probe wavelength and that intraband absorption falls with localization (C-010), which makes the caution plausible. It does not show that refs [21, 24, 29] drew wrong conclusions.

**Alternatives.** The earlier studies may have used probe wavelengths where the thermal term is small.

**Standard practice.** Show a quantitative comparison, such as extracting N(t) at one wavelength with a Drude-only model and the bias against the full model (P-6, P-8).

**Strongest reading.** It is plausible that a monochromatic analysis neglecting localization and band-edge shifts biases decay rates; the paper's own data do not demonstrate it.

- **Headline:** no. The Phase 0 map listed it as a candidate; neither the abstract nor the conclusions rest on it.
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, absence of single-wavelength analysis
- **Would settle it:** Fits of 800 nm (or any single-wavelength) ΔAbs kinetics with a Drude-only model, compared with the full-model N(t).
- **Summary:** The bias of single-wavelength analyses is asserted; no such analysis of these data is shown.
- **Severity note (Phase 7):** lowered from Major. The paper follows the sentence with a mechanism (p.9: "monochromatic probes of transient optical data will exhibit a faster effective 'amplitude' decay, especially when measured over a limited range of delay times") and the sentence is neither in the abstract nor in the Conclusions; no headline claim depends on it (D-07 is judged on its own evidence), so after "demonstrate" is softened to "suggest" every conclusion stands as written.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-01, F-02, F-04, F-05, F-07, G-05), D-03 (D-04)
- Registry changes made in this phase: none
