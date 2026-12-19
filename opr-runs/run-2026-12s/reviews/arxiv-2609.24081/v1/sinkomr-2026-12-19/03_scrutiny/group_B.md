# Group B: TDTR measurement of film thermal conductivity

### B-01: Substrate cross-plane κ

**Check.** 22 ± 2 W m⁻¹ K⁻¹ for the Fe-doped (010) substrate sits below the 27.0 ± 2.0 W m⁻¹ K⁻¹ that ref [39] reports for [010] at room temperature (C-008) and below the ≈ 29 W m⁻¹ K⁻¹ of undoped [010] crystals in ref [13] (C-015), whose abstract also says Fe-doped crystals have lower κ than undoped ones from phonon-impurity scattering. The difference to [39] is 5 against a combined ± 2.8 (about 1.8 σ), so "slightly lower" is a fair description for a doped crystal. Table S2 uses 21.8 and Fig. S4 varies ± 1.7, against ± 2 in the text (P-15, a trivial mismatch).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 22 ± 2 is consistent with doped-crystal literature values.

### B-02: Assumed volumetric heat capacity

**Check.** The assumed 2.9 MJ m⁻³ K⁻¹ is applied to the alloy as well as to β-Ga2O3. Figs. S2 and S3 show the film Cv sensitivity near zero at x = 0.206 and small at x = 0.011, so the assumption has little effect. Ref [38] (C-011) is cited; a published erratum exists for it (its content was not read), which does not affect an assumed order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cv assumption has near-zero sensitivity in Figs. S2, S3.

### B-03: Film/substrate interface conductance assumed high

**Check.** The G(film/substrate) curves in Figs. S2 and S3 are near zero (about -0.05 or smaller on a scale where kz(film) is +0.25 to +0.5), which supports leaving it out of the fit. The two layers are the same material family and the film is pseudomorphic (A-07), so a high conductance is reasonable. The assumed value is the placeholder "1E20".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. S2, S3 show negligible sensitivity to the film/substrate interface.

### B-04: Film κ for 0.01 < x < 0.20 by TDTR

**Claim (verbatim).** "the thermal conductivity of (010) oriented (AlxGa1-x)2O3 thin films for 0.01 < x < 0.20, measured using time-domain thermoreflectance (TDTR)" (Abstract, p. 1)

**Internal evidence.** Fig. 4a (read at 300 dpi, ± 0.3 W m⁻¹ K⁻¹): x = 0.011: ≈ 27 (≈ 10 to ∞); 0.035: ≈ 21 (≈ 11 to ∞); 0.137: ≈ 11 (8 to 14); 0.206: ≈ 6.5 (4.7 to 8.2). The two lowest-x values are lower bounds; the nominal 27 for x = 0.011 exceeds the 22 ± 2 of the substrate, which a film with alloy scattering should not do, so it should not be read as a value. The paper states this (p. 6, Fig. 4 caption). Order-of-magnitude check of why: series 1D resistances, film h/κ = 4.1 × 10⁻⁹ m² K W⁻¹ at x = 0.011 (112 nm, 27) and 1.3 × 10⁻⁸ at x = 0.206 (82 nm, 6.5); interface 1/G = 1.8 × 10⁻⁸ and 3.7 × 10⁻⁸; substrate over a penetration depth √(D/πf) = 540 nm (D = 22/2.9 × 10⁶ = 7.6 × 10⁻⁶ m² s⁻¹, f = 8.4 MHz) 2.5 × 10⁻⁸. The film is about 9% of the stack at x = 0.011 and 17% at x = 0.206, which is why the sensitivity at low x is poor. The check agrees with the sensitivity plots (assumptions: 1D conduction, nominal values).
**Standard practice.** Resolved values at all compositions (P-23), or an explicit statement in the abstract. The abstract states a range of x that includes two compositions with no upper bound. One modulation frequency (8.4 MHz) is used (P-24).
**Strongest reading.** κ is resolved at x = 0.137 and 0.206; at x = 0.011 and 0.035 the data give lower bounds of about 10 and 11 W m⁻¹ K⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 6, Figs. S2, S3
- **Would settle it:** Lower-frequency or thicker-film data (about 300 nm) at x ≤ 0.035, or a larger-contrast design.
- **Summary:** κ is resolved at x = 0.137 and 0.206 only; the other two give lower bounds, stated in the text.

### B-05: Monte Carlo uncertainty

**Internal evidence.** Fig. S4: N = 1000, inputs varied: Al κ ± 10 W m⁻¹ K⁻¹, thickness ± 3 nm (not stated whether the Al layer, the film or both) and substrate κ ± 1.7. Not varied or not stated: fit noise or repeat-to-repeat scatter (the number of spots per film is not given), film in-plane κ (set equal to cross-plane in Table S2, whereas the substrate's in-plane value is half its cross-plane value), substrate in-plane κ (10.9 fixed), pump-probe spot size, film Cv and G(film/substrate). The error bars are called "95% Monte Carlo bounds" but are one-sided 95% bounds on each side, which make a 90% two-sided interval (P-4, P-19, P-25). The sensitivity to Al thickness (≈ -0.7 to -1.4, Fig. S3) is larger than that to film κ (≈ 0.25-0.45), so an uncertainty in Al thickness matters; ± 3 nm of 80 nm is 3.8%.
**Literature.** Ref [40] derives analytic and MC-style precision estimates for TDTR; its abstract was read (C-012).
**Strongest reading.** The uncertainty reflects the listed inputs and is somewhat understated; conclusions that need the bound (the x = 0.206 upper bound against the VCA, C-04) are sensitive to it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4, Table S2, p. 6; C-012
- **Would settle it:** Repeat TDTR at several spots and on a second film per x; include the film in-plane κ, spot size and film Cv in the budget.
- **Summary:** The Monte Carlo covers three inputs; error bars are 90% two-sided, not labelled as such.

### B-06: Upper limit unbounded at x = 0.011 and 0.035

**Check.** Fig. 4a shows unbounded arrows at both compositions, Figs. S2, S3 explain the loss of sensitivity at low x, and the resistance estimate in B-04 reproduces it. The statement is supported and is a limitation the paper makes itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a, S2 and a resistance estimate agree that low-x κ is not bounded above.

### B-07: Steady decline of κ with x

**Claim (verbatim).** "For increasing Al composition (x), we observe a steady decline in (AlxGa1-x)2O3 thermal conductivity" (Abstract, p. 1)

**Internal evidence.** The nominal values 27, 21, 11, 6.5 fall monotonically. By the paper's own bounds, the lower bounds at x = 0.011 (≈ 10) and x = 0.035 (≈ 11) lie above the x = 0.206 upper bound (≈ 8.2), so a decrease from x ≤ 0.035 to x = 0.206 is resolved. The interval at x = 0.137 (8 to 14) overlaps both the x = 0.035 lower bound and the x = 0.206 upper bound, and the two lowest-x values overlap each other, so the steps between neighbouring compositions are not resolved, and neither is the functional form.
**Alternatives.** The x = 0.206 film is the thinnest (82 nm against 112-130 nm) and was grown with different O2 flow and time (S1), so thickness (a size effect) varies together with x at the highest x. The effect on a 17% share of the stack cannot be assigned from the paper.
**Strongest reading.** κ at x = 0.206 is lower than at x ≤ 0.035, and κ at x = 0.137 lies between; a steady monotonic decline is consistent with the data but not shown by them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 7
- **Would settle it:** Resolved κ at several compositions between 0 and 0.15 with bounds that do not overlap, with films of one thickness.
- **Summary:** A decrease from x ≤ 0.035 to 0.206 is resolved; intermediate steps are not.

### B-08: Raw ratio signal falls with x

**Check.** Fig. 3 (read at 300 dpi, ± 0.2 on a log axis): at 100 ps the -Vin/Vout ratio is ≈ 4.8, 4.5, 3.5 and 3.0 for x = 0.011, 0.035, 0.137, 0.206; the curves converge at long delay. Four distinct traces, distinct noise. The caption's colour names (black, red, blue, green) do not match the plotted colours (navy, blue, teal, light green): cosmetic (P-17). The fall depends on both κ and G (Fig. 5) and on film thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The raw ratio falls from 4.8 to 3.0 across the series.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-07
- Registry changes made in this phase: none
