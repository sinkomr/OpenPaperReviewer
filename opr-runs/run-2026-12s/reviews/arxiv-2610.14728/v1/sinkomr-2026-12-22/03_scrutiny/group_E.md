# Phase 3: Group E, Temperature and current dependence, mechanism

### E-01: Temperature dependence of R2ω

**Check.** Peak about 67 mΩ at 12 K. Fig. 4e retains about -7 mΩ above Tc at fixed field, which antisymmetrized sweeps do not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a,b show the maximum near 12 K and collapse near Tc.

### E-02: Robust superconductivity up to 12.7 K

**Claim (verbatim).** "Rω increases gradually with magnetic field without exceeding the normal-state resistance RN, indicating robust superconductivity." (Results, p. 9; Fig. 4a)

**Internal evidence.** Fig. 4a top: the 12.7 K curve starts near 45 Ω at zero field.

**Literature.** No outside source bears on this claim beyond standard background.

**Alternatives.** Fluctuation conductivity near and above Tc.

**Standard practice.** Statement matched to range. (P-7)

**Strongest reading.** Superconductivity persists under field well below Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Restrict the statement to the lower temperatures.
- **Summary:** At 12.7 K the resistance is 45 to 53 ohms of 59, which is not robust superconductivity.

### E-03: Fluctuations amplify γ

**Claim (verbatim).** "pronounced enhancement of γ near the superconducting transition highlights the critical role of superconducting fluctuations in amplifying the nonreciprocal response." (Results, p. 9; Fig. 4b)

**Internal evidence.** γ peaks near 11.6 K in Fig. 4b and at T/Tc ≈ 0.90 in Fig. 4e (about 11.3 K), below the zero-field TBKT = 11.9 K; at T/Tc = 1.0 it is about 10. The fit of Fig. 4f follows the data above 12.4 K, but γ there is a small part of the enhancement.

**Literature.** Theory treats paraconductivity above the mean-field temperature and vortices below it [C-005].

**Alternatives.** Vortex ratchet; division by a rapidly changing R.

**Standard practice.** Regime-specific fits. (P-4, P-6)

**Strongest reading.** γ is large in the transition region.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,e
- **Would settle it:** Fit the amplitude-fluctuation and vortex forms in their own temperature windows with uncertainties.
- **Summary:** γ peaks below Tc, in the vortex regime, and is small at Tc, so enhancement does not single out fluctuations.

### E-04: Linear below 100 µA

**Claim (verbatim).** "In the low-current regime (<100 μA), R2ω scales approximately linearly with current." (Results, p. 9; Fig. 4d)

**Internal evidence.** 9.0, 11.4, 14.3 mΩ at 50, 70, 100 µA: R2ω/I = 0.180, 0.163, 0.143 mΩ/µA, a 21% fall. γ falls from 20.2 to 17.6.

**Literature.** No outside source bears on this claim beyond standard background.

**Alternatives.** Heating or saturation already present at 50 µA.

**Standard practice.** Fit through the origin. (P-7)

**Strongest reading.** R2ω rises monotonically but sublinearly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** R2ω against I down to a few µA, with intercept.
- **Summary:** From 50 to 100 µA the signal grows 1.6-fold, not twofold.

### E-05: Weakening pinning at high current

**Claim (verbatim).** "At higher currents, the response saturates and eventually decreases, which can be attributed to the weakening of vortex pinning [41,42]." (Results, p. 9; Fig. 4d)

**Internal evidence.** 15.6 mΩ at 200 µA, 14.9 at 250 µA.

**Literature.** Itahashi et al. see a dome-like current dependence and relate it to vortex ratchets [C-004].

**Alternatives.** Joule heating; a shift of the peak field.

**Standard practice.** Independent pinning information. (P-4)

**Strongest reading.** R2ω saturates above about 120 µA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-004
- **Would settle it:** Critical-current and pinning analysis, with a heating check.
- **Summary:** Saturation is seen; a drop of 0.7 mΩ at one point and no pinning measurement do not show weakened pinning.

### E-06: Vortex ratchet contribution

**Claim (verbatim).** "R2ω follows the evolution of Rω and reaches a maximum near 12.15 K, suggesting a substantial contribution from vortex ratchet motion." (Results, p. 10; Fig. 4e)

**Internal evidence.** Maximum about 77 mΩ at T/Tc ≈ 0.97. γ is large between T/Tc 0.8 and 0.92, where resistance is small.

**Literature.** No outside source bears on this claim beyond standard background.

**Alternatives.** Thermal signals peaking with dR/dT.

**Standard practice.** Regime analysis. (P-4)

**Strongest reading.** A signal exists where dissipation is from vortices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Scaling of R2ω with vortex density and drive below TBKT.
- **Summary:** A vortex contribution is plausible, but R2ω does not follow Rω: it peaks and collapses while Rω keeps rising.

### E-07: Deviation from paraconductivity fit is vortex term

**Claim (verbatim).** "The deviation between the fitted curve and the experimental data below 12.4 K is attributed to the additional contribution from vortex rectification." (Results, p. 11; Fig. 4f)

**Internal evidence.** γs is called the saturation value at 12 K. At 12 K the data are about 82 and the dashed curve about 52, consistent with the factor (1-R/RN)². No parameter value, fit range or uncertainty is given. The curve meets the data only above 12.4 K, where γ is below about 20 (peak above 100), so it is weakly constrained.

**Literature.** Itahashi fit γs(1-R/RN)² far above an effective Tc0 (under current and field), with γs a free parameter, and ascribe the low-temperature deviation to vortex rectification [C-001]. The procedure has precedent, so a fit temperature below the zero-field Tc is not by itself an error.

**Alternatives.** Another γs or anchor changes the residual.

**Standard practice.** Stated fit range and parameters. (P-5)

**Strongest reading.** Below 12.4 K the data exceed the drawn curve; a vortex origin of the excess is plausible, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 4f; C-001
- **Would settle it:** Fit γs freely above the in-field transition, state the range and uncertainty, and test the residual against a vortex form.
- **Summary:** The curve has no stated range, parameter or uncertainty and is weakly constrained, so the size and origin of the residual are not established.

### E-08: Combined vortex and fluctuation origin

**Claim (verbatim).** "enhanced response originates from the combined contributions of vortex rectification and superconducting fluctuation paraconductivity." (Conclusions, p. 12)

**Internal evidence.** Separation rests on the Eq. (2) residual (E-07) and on temperature shading in Fig. 4e.

**Literature.** Both mechanisms are established in theory [C-005] and observed in SrTiO3 [C-001].

**Alternatives.** Thermoelectric contribution (C-01).

**Standard practice.** Quantitative decomposition. (P-4, P-11)

**Strongest reading.** The response is largest across the transition, where vortex and fluctuation effects are both expected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Fig. 4; C-005
- **Would settle it:** Independent fits in each regime plus thermal-artefact tests.
- **Summary:** The signal spans both regimes, but the two contributions are not separated or shown to be exclusive.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
