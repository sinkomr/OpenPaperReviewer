# Group C: Magnetoconductance in the fluctuation regime (Fig. 2b–d, 2h)

### C-01: MC at 68–78 K described by the SF model

**Claim (verbatim).** "Overall, the experimental MC in the temperature range of 68 K– 78 K is well described by the SF model." (p. 6)

**Internal evidence.** Fig. 2b–d show the SF curve (red) over the data at 68, 72 and 78 K for B08D within |B| ≤ 0.8 T; the agreement is close in all three. The range 68–78 K is represented by three isotherms. The fit has four adjustable parameters (Tc, C, τφ, D). The values of Tc, C and D are not printed (T/Tc labels imply Tc = 66.6, 66.5 and 66.9 K for the three panels, so Tc varied between curves by about 0.4 K); no residual, χ² or uncertainty is given. In the data beyond |B| = 0.8 T (Fig. 2d, up to ±1 T), the points continue below the red line's end, so the fit range was chosen by the authors.

**Literature.** Formulae from [1], [2], [47]: unopened; the AL magnetoconductance reduces to zero at B = 0 and to −e²/(16ħε) at large B, which I checked from the printed Eq. 10.

**Alternatives.** See C-05.

**Standard practice.** Show every isotherm in the stated range, residuals and parameter tables (P-3, P-10, P-22, P-23).

**Strongest reading.** At 68, 72 and 78 K the MC of B08D within ±0.8 T is reproduced by the AL+MT form with four adjustable parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d
- **Would settle it:** all isotherms in 68–78 K with residuals and a table of Tc, C, D, τφ.
- **Summary:** three isotherms fit well with four free parameters; the range 68–78 K is generalised from them.

### C-02: bounds on D

**Claim (verbatim).** "the corresponding D was constrained to the range of 10−4 –10−6 m2 /s during the fitting procedure." (p. 6)

**Internal evidence.** Eq. 13 gives D = (π/2γ) k_B Tc/(e B_c2(0)) with γ = 1.78 and Tc = 66.5 K, so D = 5.05 × 10⁻³ V / B_c2(0). The stated B_c2(0) range of 50–150 T gives D = 1.0 × 10⁻⁴ to 3.4 × 10⁻⁵ m²/s. The bound D = 10⁻⁶ m²/s corresponds to B_c2(0) = 5 × 10³ T. The range the paper imposed is therefore 30 times wider at the lower end than the range it cites as the reason, and 100 times wide in total, which allows B_c2(0) up to about 5000 T.

**Literature.** The B_c2 range is attributed to [48], [49]; not opened.

**Alternatives.** The wide bound might have been used only as a loose limit. The paper says it was the "corresponding" range.

**Standard practice.** Use the same constraint the justification gives (P-17).

**Strongest reading.** D was restricted to 10⁻⁶–10⁻⁴ m²/s, a range that includes but is not limited to the values for B_c2(0) = 50–150 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 13 and p. 6, calculation
- **Would settle it:** the fitted D values for each isotherm.
- **Summary:** by the paper's Eq. 13, 50–150 T corresponds to 3.4 × 10⁻⁵–10⁻⁴ m²/s, not 10⁻⁶–10⁻⁴.

### C-03: τφ from 4 × 10⁻¹¹ s to 4 × 10⁻¹⁰ s

**Check.** No τφ value is printed anywhere except this sentence; the three ℓφ values in Fig. 2b–d (277.81, 135.69, 28.00 nm) cannot be turned into τφ without D, which is not printed. At 78 K, ℓφ = 28 nm needs D = ℓφ²/τφ = 7.8 × 10⁻¹⁶ m²/(4 × 10⁻¹¹ s) = 2 × 10⁻⁵ m²/s, within the bounds. The fitted values themselves are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, no fitted τφ or D shown
- **Would settle it:** a table of τφ, D and Tc per isotherm.
- **Summary:** asserted range of fitted τφ with no values or uncertainties shown.

### C-04: ℓφ ≈ 278 nm at 68 K

**Claim (verbatim).** "ℓφ increases with decreasing temperature, reaching approximately 278 nm at 68 K, indicating the development of long-range phase coherence as the system approaches Tc ." (p. 6)

**Internal evidence.** By Eq. 18, ℓφ = √(Dτφ). With the paper's own bounds D ≤ 10⁻⁴ m²/s and τφ ≤ 4 × 10⁻¹⁰ s, ℓφ ≤ √(4 × 10⁻¹⁴ m²) = 200 nm. A value of 278 nm needs Dτφ = 7.7 × 10⁻¹⁴ m², for example τφ = 7.7 × 10⁻¹⁰ s at D = 10⁻⁴ m²/s, 1.9 times the stated maximum (the stated 4 × 10⁻¹⁰ s is "approximately", but a factor 1.9 is beyond rounding). Separately, the D bound spans a factor 100, so ℓφ is only known to within a factor 10 on those bounds alone. In the MT term τφ acts as a pair-breaking cutoff (δ = πħ/8k_B Tτφ), so reading ℓφ as the phase-coherence length of electrons "indicating the development of long-range phase coherence" is an interpretation, not a measurement. The rise from 28 to 278 nm between 78 and 68 K is a factor 10 in 10 K.

**Literature.** Not needed.

**Alternatives.** Different D than the bounds, or a larger τφ than quoted.

**Standard practice.** Print fitted parameters and uncertainties (P-3, P-4, P-17).

**Strongest reading.** The SF fit returns an ℓφ that rises steeply toward Tc and is of the order of 10²nm at 68 K; the printed value of 278 nm is not reproducible from the stated bounds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 18 and p. 6, calculation
- **Would settle it:** the fitted D and τφ at 68 K.
- **Summary:** √(10⁻⁴ × 4 × 10⁻¹⁰) = 200 nm, below the stated 278 nm; the sentence's three numbers cannot all hold.

### C-05: SF are "the dominant mechanism governing MC across the transition regime"

**Claim (verbatim).** "that establish SF as the dominant mechanism governing MC across the transition regime." (Abstract)

**Internal evidence.** SF fits are shown for B08D at 68, 72, 78 K and for B18 at 80, 90, 95, 100 K (Figs. 2b–d, S2b–e; the B18 fit parameters are not given). Four points weaken "establish": (i) B08D at 68 K has R = 42 ± 6 Ω (Fig. S3b) against R_N = 246 Ω from the linear fit (A-05), so G is 5.9 times G_N (range 5.1–6.9) and ΔG(0.8 T) = −11.5 mS is 48 % of G(0). The fit is therefore applied where the fluctuation term is not a small correction, at the edge of the Gaussian regime (the printed MT formula applies for ε ≪ 1, p. 6). Size alone is not inconsistent: a single-sheet AL excess e²/16ħε is about 0.7 mS at ε = 0.021 (Phase 7 estimate), and roughly 20 bilayers in 35 nm would give the observed order, but the number of planes and the bar geometry that set it are not given (see iv). (ii) Tc, C, τφ and D are free, and the amplitude C was "introduced to improve the agreement" (p. 6) and is not reported; at ε = 0.02 the MT prefactor β_LdS = π²/4(ε − δ) ≈ 120, so an unreported C sets the magnitude. (iii) The SF model fails at 80 K (Fig. 2e, red curve) with no combined SF+WAL fit shown, although Eq. 8 defines one. (iv) The only alternative tested is a one-parameter −aB² (D-04). The geometry (L/W) and the number of conducting planes in a 35–100 nm film, which scale the AL and MT amplitudes, are not given.

**Literature.** [C-005] separates SF and WL contributions with reported coefficients; [C-006] finds fluctuation signatures to about 20 K above Tc in overdoped crystals, so SF near Tc in BSCCO is plausible; neither establishes dominance in these films.

**Alternatives.** An inhomogeneous film with a Tc distribution (a transition about 35–60 K wide, B-03), where field suppresses local Tc [C-003]; vortex flux-flow magnetoresistance close to Tc; heating; normal-state magnetoresistance of a pseudogapped metal. Nothing in the paper excludes them.

**Standard practice.** Independent determination of Tc and D (from R(T) and B_c2 data), global fits across isotherms, residuals, and a fit with SF+WAL jointly (P-8, P-11, P-12, P-27).

**Strongest reading.** The negative MC of B08D at 68–78 K and of B18 at ≈ 80–100 K has the cusp shape that an AL+MT form with four adjustable parameters reproduces, and the parameters stay inside the stated bounds. This is consistent with a fluctuation-dominated MC near the transition, and not shown to be unique.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b–e, S2, S3b; p. 6; C-003; C-005
- **Would settle it:** a global SF+WAL fit across isotherms with Tc and D fixed from independent data, and a test of an inhomogeneous-Tc model.
- **Summary:** fluctuation-type fits describe the cusp; dominance is not established against inhomogeneity, vortex MR and fit freedom, and the fits go outside Gaussian validity.

### C-06: coexistence of SF and WAL near 80 K

**Check.** Fig. 2e shows the SF curve far below the data at 80 K and an HLN curve passing through them with α′ = 3.76. Coexistence is inferred from the two separate failures. The sum model (Eq. 8) is defined but a joint fit to the 80 K curve is not shown, so "contribute simultaneously" is not tested; α′ = 3.76 is as consistent with a single non-WAL mechanism as with a mixture. The wording is hedged ("suggest").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a joint SF+HLN fit at 80–82 K with parameter uncertainties.
- **Summary:** coexistence is suggested from two failed single-term fits; the combined model is not fitted.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04 (D-09, G-01), C-05 (D-08, G-03, G-04)
- Registry changes made in this phase: none
