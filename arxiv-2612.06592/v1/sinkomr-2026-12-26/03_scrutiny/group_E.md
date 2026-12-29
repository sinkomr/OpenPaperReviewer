# Group E: Inner-core composition

### E-01: Definition of the mixing rule

**Claim (verbatim).** "We use an additive equation of state approach (Altschuler and Sharipdzhanov, 1971; McQueen, 1989), where the density of a mixture can be characterized by the mass-weighted averages of the endmember compositions." (Sec. 4.2)

**Internal evidence.** Derivation: the volume of a mixture of masses m_i is the sum of m_i/rho_i, so 1/rho_mix = sum(w_i/rho_i) with w_i mass fractions. A mass-weighted mean of densities, sum(w_i rho_i), is larger for unequal densities. The sentence does not say which is averaged. The cited sources were not opened.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** None that would change the reading.

**Standard practice.** State the equation (P-15).

**Strongest reading.** Volume-additive mixing by mass fraction is a standard estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2
- **Would settle it:** The mixing equation used.
- **Summary:** Additivity applies to specific volumes, not densities.

### E-02: Non-linearity

**Check.** At 340 GPa, read from Fig. 7: (wt% O, rho) = (0, 13.83), (23.4, 11.26), (27.6, 10.41), (30.1, 10.01). Slopes between Fe and each oxide are -0.110, -0.124 and -0.127 g/cm3 per wt%, and -0.20 and -0.17 between oxides. 1/rho is not linear either. The endmembers have different structures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** The four Fig. 7 densities are not linear in oxygen content.

### E-03: 9.9 wt% oxygen

**Claim (verbatim).** "Assuming oxygen as its only light element, we find that an inner core containing 9.9 wt% O (Fe2.6O) can account for the density deficit of the inner core relative to pure iron" (Sec. 4.2; Sec. 5)

**Internal evidence.** Recomputed from densities read from Fig. 7 (±0.05) at 340 GPa against PREM 12.89. Oxygen wt% as a quadratic in density (fit through four points) gives 10.0, which reproduces 9.9. Other equally simple choices give: density as a quadratic in wt% O, 11.6; quadratic in O/Fe, 10.7; quadratic in atomic fraction, 14.2; 1/rho quadratic in wt% O, 13.3; straight line in density between Fe and Fe0.94O, 8.5; volume-additive Fe–Fe0.94O, 7.5 wt%. Range 7.5–14 wt%. The text does not say which variable was fitted (Fig. S12 not supplied); "determine the oxygen mass fraction" (Sec. 4.2) suggests density against wt% O (11.6) and "FeOx (x = 0-1.5)" (Sec. 5) density against O/Fe (10.7). Linear mixing, which the paper rejects, aside, quadratic fits span 10.0–14.2. Fe2.6O is 9.93 wt% O, so the formula matches.

**Literature.** Fully anharmonic calculations find that an Fe + Fe2O mixture with 53 mol% Fe2O matches PREM [C-008], which is about 9 wt% O by conversion; the order of magnitude is therefore not in question.

**Alternatives.** The fit form itself. Inner-core oxides would be Fe-rich Fe_nO phases, closer to Fe than any measured endmember, so the interpolation between 0 and 23 wt% is unconstrained by data. The cited ramp diffraction on Fe0.94O covers 357–664 GPa [C-006], so its curve at 328–357 GPa is an extrapolation. Temperature (E-04) and other light elements also matter; the latter is a stated assumption.

**Standard practice.** The fit equation, propagated uncertainty from the endmember equations of state and stress (3.5% systematic), and a volume-additive comparison (P-12, P-15).

**Strongest reading.** At ramp-compression temperatures, roughly 7–14 wt% O would offset the deficit depending on the mixing model; 9.9 is one choice within that range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Sec. 4.2; C-006; C-008
- **Would settle it:** State the fitted function and show the result for volume-additive and alternative fits with uncertainties.
- **Summary:** The value depends strongly on the interpolation chosen; no uncertainty is given.

### E-04: Upper bound

**Claim (verbatim).** "This, therefore, represents an upper bound on the oxygen content of the inner core as densities along the inner core adiabat (~6000 K) will be lower than those measured in our experiments due to thermal expansivity." (Sec. 4.2)

**Internal evidence.** Direction: a hotter Fe is less dense, so its difference from PREM is smaller and less oxygen is needed; the hotter oxide is also less dense, which acts the same way. The argument about temperature is sound. It bounds only the value for a given mixing model, and E-03 shows that models give up to about 14 wt%.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** A different interpolation raising the cold value.

**Standard practice.** A thermal correction with a number, and model uncertainty (P-12).

**Strongest reading.** For a given mixing model, temperature lowers the required oxygen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Sec. 4.2, Fig. 7
- **Would settle it:** E-03's fit disclosure plus a thermal-pressure correction.
- **Summary:** The thermal correction lowers the need for oxygen, but the mixing spread is larger than the bound allows.

### E-05: Temperature estimate

**Claim (verbatim).** "previous works have estimated temperatures of ~2000-3000 K using similar target designs and pulse shapes (Fratanduono et al., 2021; Kim et al., 2022)." (Sec. 4.2)

**Internal evidence.** Neither source was opened in this run. They concern other sample materials.

**Literature.** No outside source is needed to judge this claim.

**Alternatives.** None that would change the reading.

**Standard practice.** An estimate for iron oxides.

**Strongest reading.** Ramp temperatures of a few thousand kelvin are plausible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4.2
- **Would settle it:** The cited temperature estimates.
- **Summary:** The cited works were not opened.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
