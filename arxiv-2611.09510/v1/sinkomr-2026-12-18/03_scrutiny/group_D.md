# Group D: Weak-antilocalisation analysis (Fig. 2e–g)

### D-01: HLN describes 82–90 K

**Claim (verbatim).** "The ∆G(B) curves in the temperature range of 90–82 K are well described by the HLN model, as shown in Figs. 2(g) and 2(f), yielding excellent agreement with the experimental data." (p. 5)

**Internal evidence.** Two isotherms of B08D (82, 90 K) are shown, fitted over |B| ≤ 0.8 T with two parameters (α′, ℓφ). The black curves follow the data closely. A residual is shown for 82 K only (Fig. S6b, amplitude about 0.05 µS against ΔG(0.8 T) = −2.65 ± 0.05 µS, i.e. 2 %; D-05 and E-06 on its structure). For B18 one HLN fit is shown, at 110 K (Fig. S2a, α = 0.58), with point scatter of about ±1 µS on a signal of −6.5 µS and no ℓφ reported. The maxima at B = 0 in Figs. 2f, g are rounded, not cusp-shaped.

**Literature.** HLN form [43], [C-008] record only.

**Alternatives.** A two-parameter function with a low-field quadratic limit fits any smooth negative-MC maximum (D-04).

**Standard practice.** Every isotherm in the stated range, residuals, parameter uncertainties (P-10, P-22, P-23).

**Strongest reading.** At 82 and 90 K in B08D (and 110 K in B18) the negative MC is fitted by the two-parameter HLN form within ±0.8 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, g; S2a; S6
- **Would settle it:** HLN fits and residuals at every isotherm between 80 and 110 K.
- **Summary:** HLN form fits two isotherms of one sample (one more in another); the stated range is generalised from them.

### D-02: α′ below unity

**Claim (verbatim).** "The extracted prefactor α′ remains below unity (0.85 at 82 K, 0.15 at 90 K) throughout this temperature range [Fig. 2(e)]" (p. 5)

**Internal evidence.** Figs. 2f and 2g print α′ = 0.85 and 0.15, as quoted; Fig. 2e prints 3.76 at 80 K, so the figure reference is to the wrong panel (Q-16). Only two temperatures are shown for "throughout this temperature range". Sign: Eq. 9 as printed is −α′(e²/πh)[ln(h/8πBeℓφ²) − Ψ(1/2 + h/8πBeℓφ²)]. I evaluated it with the printed fit parameters (80 K: 3.76, 21.9 nm; 82 K: 0.85, 27.5 nm; 90 K: 0.15, 34.8 nm) and get ΔG(0.8 T) = +6.8, +2.8, +0.86 µS, positive. The plotted fit curves and data are −6.7, −2.65, −0.78 µS: same magnitude within about 10 %, opposite sign. In the convention of [C-004] (Δσ = α e²/πh [Ψ − ln]), WAL has α = −1/2 per channel and a positive α is WL.

**Literature.** [C-004].

**Alternatives.** A sign typo in Eq. 9, or α′ reported as an absolute value.

**Standard practice.** State the sign convention and the fitted sign (P-24).

**Strongest reading.** |α′| = 0.85 (82 K) and 0.15 (90 K) from two fits; the sign convention of Eq. 9 and the stated values are not consistent as printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e–g; Eq. 9; C-004
- **Would settle it:** state the sign and give α′ for every isotherm.
- **Summary:** values match Figs. 2f, g for two isotherms; wrong panel cited and Eq. 9 gives the opposite sign for positive α′.

### D-03: α′ "consistent with transport dominated by WAL"

**Claim (verbatim).** "consistent with transport dominated by weak antilocalization (WAL)" (p. 5)

**Internal evidence.** Four things bear on a WAL assignment. (i) Size: a single coherent channel gives |α| = 1/2 [C-004]; the fits give 0.15, 0.85 and, at 80 K, 3.76. α′ changes by a factor 5.7 between 82 and 90 K, whereas for a fixed number of channels it should be nearly constant; "below unity" is not a WAL criterion. (ii) Sign: D-02. (iii) ℓφ rises with temperature: 21.9, 27.5, 34.8 nm at 80, 82, 90 K, i.e. ℓφ ∝ T^(+2.5) between 82 and 90 K (ln(34.8/27.5)/ln(90/82) = 2.5), the opposite of dephasing that strengthens on warming (ℓφ ∝ T^(−p/2), p ≥ 1 for electron–electron or electron–phonon dephasing; unverified standard result, P-25). (iv) ℓφ is 22–35 nm against a film thickness of 35 nm (B08D), so the 2D form is at its limit (D-09). The characteristic field B_φ = ħ/(4eℓφ²) is 0.34, 0.22, 0.14 T, so the ±0.8 T fit window extends 2–6 times beyond it, which is acceptable for HLN.

**Literature.** [C-004]; [C-005] has a WL (positive-MC) term, not a WAL window above SF.

**Alternatives.** A fluctuation or pseudogap-related negative MC that has the same low-field curvature.

**Standard practice.** A WAL assignment is normally supported by a stable |α| near 1/2 per channel and by ℓφ(T) that falls with T (P-24, P-25).

**Strongest reading.** The HLN form fits with parameters that do not behave as WAL parameters should; "consistent with" a quantum-interference origin is not supported by the fitted values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e–g; Eq. 9; C-004
- **Would settle it:** HLN fits across 80–110 K showing a stable α and ℓφ(T) falling with T, with the tilt-field (in-plane field) check that separates 2D interference from orbital MR.
- **Summary:** α′ varies 5.7× in 8 K, sign is inverted in Eq. 9, and ℓφ rises with T, none of which fits WAL.

### D-04: quadratic versus HLN

**Check.** Figs. 2e–g show a dashed |B|² curve (one parameter) lying visibly below the data near ±0.8 T at 82 and 90 K, while the two-parameter HLN curve follows them; at 80 K both curves nearly coincide. Over |B| ≪ B_φ the HLN form is itself quadratic, so the difference is only in the range |B| ≳ 0.3 T. No fit statistic or information criterion is given. The quadratic comparison tests an empirical form, not a classical orbital MR; the Lorentz MR of this film is far smaller (R_xy/R_xx ≈ 6 × 10⁻⁴ × L/W at 1.7 T, so (μB)² ≈ 10⁻⁷ at 0.8 T for L/W = 1, against an observed |ΔG|/G ≈ 6 × 10⁻⁴ at 82 K, an orders-of-magnitude gap).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** at 82 and 90 K a pure −aB² is visibly worse than HLN; this does not test physical alternatives.

### D-05: "below 80 K the HLN model fails"

**Claim (verbatim).** "However, below 80 K, the HLN model fails to adequately describe the experimental MC." (p. 5)

**Internal evidence.** Fig. 2e, at 80 K, shows the HLN curve (black, α′ = 3.76, ℓφ = 21.9 nm) passing through the data over ±0.8 T about as closely as at 82 K; what "fails" is the physical value of α′ (>1), as the next sentence says. No HLN fit below 80 K is shown. The SF curve is the one that fails at 80 K. So the success of HLN at 82–90 K (D-01) does not separate the regimes: the same function also fits at 80 K with a prefactor the paper calls unphysical.

**Standard practice.** A function that fits where its parameters are unphysical is evidence of flexibility (P-11).

**Strongest reading.** At 80 K the HLN form fits the shape with an unphysically large α′ = 3.76; no data below 80 K are fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** HLN fits the 80 K shape; the failure is in α′, and nothing below 80 K is shown.

### D-06: the cusp "can be attributed to WAL-like signature well described by HLN"

**Claim (verbatim).** "a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework." (Abstract)

**Internal evidence.** The paper defines "WAL-like" as "the functional form that describes it" (p. 5), so the narrow reading is a fit statement. Evidence: HLN fits at 82 and 90 K (B08D) and 110 K (B18; one noisy panel, no ℓφ; its α = 0.58 is near the single-channel 1/2, but one isotherm cannot show the stability that D-03 asks for). Against attribution to WAL: D-03 (α′ varying 5.7× in 8 K and sign inverted in Eq. 9; ℓφ rising with T; ℓφ ≈ t), D-05 (the same form fits at 80 K with α′ = 3.76), the "cusp" at 82–90 K is a rounded maximum, and the control (E-01–E-03) was not measured in this temperature window. The SI also reports at 105 K (B18) a ΔG of −48 mS (Fig. S2f), larger than the sample's total conductance (about 4.5 mS), so that panel is not usable as support (Q-7).

**Literature.** [C-004] for the sign and size of a WAL prefactor; [C-005] for the precedent, which is WL with positive MC.

**Alternatives.** SF or pseudogap-related negative MC with a rounded low-field maximum; classical MR of a granular or inhomogeneous film; heating of an inhomogeneous film; instrumental offsets. The paper tests only −aB² (D-04).

**Standard practice.** WAL assignment: a stable α, ℓφ(T) decreasing with T, a tilted-field or in-plane-field test of 2D interference, and a matched control in the same temperature window (P-6, P-8, P-24, P-25).

**Strongest reading.** At 82 and 90 K (B08D) and 110 K (B18) the low-field negative MC is fitted by the HLN functional form with two parameters; the fitted parameters do not behave as those of weak antilocalisation, and a quantum-interference origin is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, g; S2a, S2f; Eq. 9; C-004; C-005
- **Would settle it:** HLN fits across 80–110 K on several samples with stable α and ℓφ(T) falling, plus an in-plane-field measurement.
- **Summary:** HLN is a good functional fit at two isotherms; its parameters are not WAL-like, so WAL is not established.

### D-07: "quantum interference effects dominate the low-field transport"

**Claim (verbatim).** "Upon cooling below ∼ 90 K, the transport enters a WAL regime spanning approximately 80 K to 90 K. In this temperature range, the MC is well described by the HLN model, indicating that quantum interference effects dominate the low-field transport." (p. 6)

**Internal evidence.** The regime is defined by the failure of the SF model at 80 K and the HLN fit at 82–90 K (D-01, D-05); at 90 K the HLN ΔG(0.8 T) is −0.78 µS against G ≈ 3.8 mS, 2 × 10⁻⁴ of G. "Dominate" is a statement about relative size of mechanisms, which a fit of one function cannot show; the parameters are not WAL-like (D-03), and a Tc-fluctuation contribution at T/Tc = 1.2–1.35 is not excluded (D-08).

**Alternatives.** As D-06.

**Strongest reading.** In 80–90 K the MC of B08D is small (2 × 10⁻⁴ to 6 × 10⁻⁴ of G at 0.8 T) and describable by HLN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e–h; D-03
- **Would settle it:** the D-06 test, with a joint fit that bounds the SF share at 82–90 K.
- **Summary:** a fit success does not show that interference dominates; the parameters argue against it.

### D-08: SF "does not exist" in the WAL window

**Claim (verbatim).** "In the narrow temperature window well above Tc where SF does not exist" (Abstract)

**Internal evidence.** The window is placed at 80–90 K (T/Tc = 1.2–1.35) for B08D and 100–110 K (T/Tc = 1.31–1.44) for B18 (Fig. S2 text: "Above 100 K … superconducting fluctuations are absent"). The boundary is set by where the SF fit stops working, not by an independent measurement. The samples disagree on it: SF fits describe B18 at 90–100 K (T/Tc = 1.18–1.31; Fig. S2b–d) while B08D at 90 K (T/Tc = 1.35) is assigned "no SF". AL/MT/DOS corrections fall off as powers or logarithms of ε and do not vanish at a sharp temperature.

**Literature.** [C-006] reports for overdoped Bi2212 crystals (Tc = 66 K) a critical region extending "up to 20 K above Tc" and a spectral gap closing near 86 K (T/Tc ≈ 1.3); a different doping and sample type, so this is a tension, not a contradiction.

**Alternatives.** SF contribute, unresolved, in the WAL window.

**Strongest reading.** Above a sample-dependent temperature (80 K for B08D, 100 K for B18) the SF formula used by the authors stops describing the MC.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; Fig. S2b–e; SI p. 12; C-006
- **Would settle it:** an SF-free probe such as diamagnetism or Nernst signal, or the SF contribution estimated from R(T) with uncertainties at 82–90 K.
- **Summary:** absence of SF is inferred from a fit failing, differs between B08D and B18 and is in tension with an opened source.

### D-09: 2D theories "are appropriate"

**Claim (verbatim).** "Therefore, two-dimensional theories of SF and WAL are appropriate for describing the present MC data." (p. 4)

**Internal evidence.** The argument is ℓφ(68 K) ≈ 277 nm ≫ t = 35 nm, with BKT behaviour. That value belongs to the SF regime and is itself in doubt (C-04: ≤ 200 nm under the stated bounds; still ≫ 35 nm). In the regime where WAL/HLN is used (80–90 K) the paper's own ℓφ are 21.9, 27.5 and 34.8 nm (Fig. 2e–g) against t = 35 nm (B08D, Fig. S1a): ℓφ/t = 0.63–1.0, so the 2D criterion ℓφ > t is not met there. The BKT argument is circular with G-01.

**Strongest reading.** 2D SF formulae are used where ℓφ ≫ t (near Tc, if ℓφ ≈ 200 nm); 2D HLN is used where ℓφ ≈ t. The authors could add that BSCCO is a stack of weakly coupled bilayers, so 2D forms may hold whatever the film thickness; the paper does not make that argument (its stated grounds are ℓφ ≫ t and BKT behaviour, p. 4), and it describes its TEM as showing "polycrystalline ordering" with lattices "predominantly oriented along the (119)" axis (p. 2) and its XRD has (119) and (319) reflections (Fig. 1b), so an anisotropy-based justification would itself need a measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e–g; Fig. S1a
- **Would settle it:** thickness dependence of the MC, or an in-plane-field measurement.
- **Summary:** ℓφ ≈ t in the HLN window, so the 2D justification given does not cover it.

### D-10: spin–orbit origin of WAL

**Check.** "May be attributed to spin orbit coupling arising from heavy Bi atoms and the broken inversion symmetry at the film surface and the film/SrTiO3 interface" is a hedged conjecture with no measurement of spin–orbit scattering (no separate HLN spin–orbit length, no gate or tilt-field data). In HLN with only a "WAL-like" total, the spin–orbit field B_so is not fitted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the full HLN form with B_so, or a gate-dependence study.
- **Summary:** untested conjecture, hedged by "may".

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (E-03, F-04, G-04), D-08 (E-03, G-04)
- Registry changes made in this phase: none
