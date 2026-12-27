# Group B: Resistive transition, fluctuation fit and BKT analysis (Fig. 1)

### B-01: fitted Tc, τ and τφ of sample B18

**Claim (verbatim).** "The combined SF fit yields Tc = 76.19 K, with extracted scattering time τ = 2.83 × 10−15 s and phase-coherence time τφ = 2.06 × 10−9 s." (p. 3)

**Internal evidence.** Fig. 1d shows the red SF curve over the data between about 78 and 100 K; the text says the fit window is 78–88 K, so Tc lies 1.8 K below the lowest fitted point. Eqs. 3–6 contain six free quantities (A_AL, A_MT, A_DOS, Tc, τ, τφ). In Eq. 4 τφ appears only as ln(k_B T τφ/ħ) multiplied by the free amplitude A_MT, and in Eq. 5 τ appears only as ln|ln(k_B Tc τ/ħ)| in the denominator of a logarithm multiplied by the free amplitude A_DOS. Over 78–88 K, ln T changes by 0.12 against a logarithm of about 10, so τφ and τ shift essentially an additive constant that A_MT and A_DOS can absorb. They are therefore not determined by an R(T) fit. The paper says both were "constrained to physically reasonable ranges" and quotes τφ ~ 10⁻¹¹ to 10⁻⁹ s; the result τφ = 2.06 × 10⁻⁹ s is 2.1 times above that upper bound. No uncertainties or amplitudes are given.

**Literature.** The ranges cited ([34], [4], [35], [36]) were not opened; unverified.

**Alternatives.** The "Tc" is the temperature where the model resistance goes to zero, extrapolated from outside the window; it is not a measured Tc (R(76 K) is a sizeable fraction of R_N in Fig. 1d).

**Standard practice.** Fit uncertainties and parameter correlations (P-3, P-21); reporting the amplitudes (P-2).

**Strongest reading.** A phenomenological six-parameter form fitted to 78–88 K of B18 gives a Tc parameter near 76 K; τ and τφ are not constrained by the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 4–5, p. 3; Fig. 1d
- **Would settle it:** fit uncertainties and the parameter covariance, or a fit with τ and τφ fixed from independent data.
- **Summary:** Tc parameter plausible; τ and τφ enter only as constants times free amplitudes, and τφ exceeds its own bound.

### B-02: amplitudes consistent with earlier work

**Claim (verbatim).** "The extracted amplitudes AAL , AMT , and ADOS are consistent with previously reported analyses of SF conductivity in disordered superconductors, where the AL, MT, and DOS contributions are found to be of comparable magnitude [37, 27, 38]." (p. 3)

**Internal evidence.** No amplitude value appears in the text, in the figure legends read, or in the supplementary text. The comparison cannot be made from what was supplied. Eqs. 3–5 do not have the theoretical forms (Eq. 4 has no dependence on ε), so amplitudes "absorbing the theoretical prefactors" cannot be compared with the theoretical prefactors in any case.

**Literature.** The cited works are a monograph [37], the original AL paper [27] and [38]; none was opened, and none is needed to see that the claim is untestable here.

**Alternatives.** Not applicable.

**Standard practice.** Report fitted parameters with uncertainties (P-3, P-10).

**Strongest reading.** None; the values are not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no amplitude printed
- **Would settle it:** a table of A_AL, A_MT, A_DOS with uncertainties and the corresponding theoretical prefactors.
- **Summary:** the amplitudes are never printed, so the stated agreement cannot be checked.

### B-03: "transport in the range 78–100 K is governed primarily by SF"

**Claim (verbatim).** "The good agreement between experiment and the SF fit indicates that transport in the range 78–100 K is governed primarily by SF." (p. 3)

**Internal evidence.** The fit window is 78–88 K; the red curve is drawn to 100 K (Fig. 1d), and the SI says B18 is SF-dominated to 100 K. In 78–88 K the model reduces to G_N + A_AL/ε + A_DOS ln ε plus a constant (B-01), a form with about four independent shape parameters fitted to about eleven points of a smooth, monotonic curve. R(T) falls from 222 ± 3 Ω at 100 K to about zero near 64 K in Fig. 1d, a transition roughly 35 K wide on a Tc of 76 K. The reference "normal state" is a straight line fitted far above (A-05), so any curvature of the normal state (a pseudogap, for example) would be read as an excess conductance.

**Literature.** Fluctuation conductivity analyses of this type need a narrow, homogeneous transition. In the opened benchmark [C-003] a smoothly broadened transition and a smoothly rising α(T) were reproduced by an inhomogeneous distribution of local Tc without any fluctuation formula; the paper does not test that.

**Alternatives.** (1) Normal-state curvature in the background. (2) A distribution of Tc in a polycrystalline sputtered film (the paper says its TEM shows polycrystalline ordering). (3) Granular percolation. Nothing in the paper rules these out.

**Standard practice.** An SF analysis shows the excess conductance as a function of ε with the fit residuals and tests the sensitivity to the background (P-8, P-11, P-27, P-28).

**Strongest reading.** In 78–88 K the resistance of B18 can be described by a parametrised normal-plus-excess form; the excess is consistent with a fluctuation contribution but is not shown to be one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Eqs. 3–6, p. 3; Fig. S3a; C-003
- **Would settle it:** the excess conductance against ε on log axes with a fit that fixes τ and τφ independently, plus a background-sensitivity test.
- **Summary:** a flexible fit over 78–88 K does not show that SF govern 78–100 K; background and inhomogeneity are untested.

### B-04: "an excellent fit implies vortex–antivortex pairing and unbinding"

**Claim (verbatim).** "An excellent fit to the model implies that the transition is because of vortex-antivortex pairing and unbinding [40]" (p. 4)

**Internal evidence.** Eq. 7 has three free parameters (A, b, T_BKT). For B18 the window is about 68–78 K, which extends above the fitted Tc = 76.19 K; the HN form is a critical-regime expression for T just above T_BKT and below the mean-field Tc. For B08D (Fig. S3c) the window is 55–65 K with fitted T_BKT = 39.9 K, so T/T_BKT − 1 = 0.38–0.63, and the window lies below the fitted Tc (66.5 K). No fit residual or uncertainty is shown. The fitted curve in Fig. 1d (black) is close to the data over a range where R spans about three orders of magnitude.

**Literature.** [C-003] shows an α(T) smeared across the universal value and a resistive transition broadened by inhomogeneity, and that BKT must be distinguished from inhomogeneity; [C-002] shows that a clean BKT test uses several probes on one device.

**Alternatives.** Thermally activated flux flow, percolation in an inhomogeneous film, and critical fluctuation behaviour all give a rapidly falling R(T) near the foot of the transition and a good fit to a three-parameter exponential.

**Standard practice.** Test HN against at least one alternative form, over a window close to T_BKT, with uncertainties (P-8, P-11, P-28).

**Strongest reading.** An HN form describes the foot of the transition in B18 (window 68–78 K) with T_BKT ≈ 66.9 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 7, p. 3; Fig. S3c; C-003
- **Would settle it:** the HN fit against a TAFF or percolation form over a window near T_BKT with residuals.
- **Summary:** the HN fit works as a description; the quality of a three-parameter fit does not identify the mechanism.

### B-05: power-law I–V curves

**Claim (verbatim).** "The transport measurements performed on the BSCCO thin films exhibit this characteristic power-law scaling in the I–V curves, consistent with the theoretical predictions of the BKT transition [Fig. 1(e)]." (pp. 3–4)

**Internal evidence.** Fig. 1e shows V–I on log–log axes for B18 only. The black fit lines on the 65–68.5 K panel cover the top end of the current range (about 1–2.3 mA, V up to 0.1 V); at lower current the curves flatten away from them. At 71–79 K the data are close to straight lines over roughly a decade. α(T) in Fig. 1f rises smoothly from 1.02 ± 0.03 at 80 K to 3.3 at 64.5 K, crossing 3 at 66.0 ± 0.3 K. Power dissipation at the top end (about 0.1 V × 2.3 mA ≈ 0.2 mW in a 35–40 nm film on SrTiO3) is not discussed, nor is any current-ramp-rate check. No I–V data are shown for B08D or B06C.

**Literature.** [C-002] says that heating can mimic a power law and that the exponent should be taken at low current; [C-003] shows that a smooth non-linear V(I) arises in inhomogeneous films without BKT.

**Alternatives.** Joule heating, flux flow, inhomogeneity.

**Standard practice.** V(I) at low current, a check against current-sweep rate, and the exponent against the universal jump (P-11, P-28, P-29).

**Strongest reading.** B18 shows V ∝ I^α with α between 1 and 3.3 over the current range plotted; whether the exponent is intrinsic is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, f; C-002; C-003
- **Would settle it:** low-current V(I) with a heating check at the same temperatures, and the same data for a second sample.
- **Summary:** a power law exists over the plotted range; fit window sits at high current and heating is not excluded.

### B-06: two T_BKT values "confirm" a BKT transition

**Claim (verbatim).** "obtained independently from the resistive transition measurements, further confirming the occurrence of a BKT transition in the BSCCO thin films." (p. 4)

**Internal evidence.** The text compares T^α_BKT ≈ 66.06 K (Fig. 1f; read 66.0 ± 0.3 K) with the HN value 66.85 K, difference 0.8 K. The same sample's HN value is quoted differently elsewhere: 66.15 K in the SI (p. 12), 67 K in Table S3, and the T_BKT arrow in Fig. 1d points to 71.7 ± 0.5 K. No uncertainty is attached to any value. The comparison is for one sample (B18); B08D has no I–V data and B06C has only an HN curve.

**Literature.** [C-003]: in an inhomogeneous film the apparent T_BKT from α = 3 can differ substantially from the resistive Tc (1.1 Tc in NbN, 1.8 Tc in the oxide), so agreement within about 1 % is informative for a BKT-like transition; but [C-003] also requires the Pearl length to be checked.

**Alternatives.** The two procedures are not fully independent (same sample, same transition, the same temperature scale).

**Standard practice.** State uncertainties for each T_BKT and use a second criterion such as the universal jump (P-3, P-16, P-29).

**Strongest reading.** For B18 the α = 3 crossing (66.0 K) and the HN parameter (66.2–66.9 K) agree within about 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, f; p. 4; Table S3; SI p. 12
- **Would settle it:** uncertainties on both estimates and the same comparison on a second sample.
- **Summary:** two estimates agree within ~1 K for one sample; "confirming" overstates it and the quoted T_BKT of B18 varies between 66.15 and 71.7 K across the paper.

### B-07: cause of the 0.8 K difference

**Check.** The explanation (current ramping against thermal activation) is given without a test. The SI value of 66.15 K gives a difference of 0.1 K from 66.06 K, and no uncertainty is given for either estimate, so a 0.8 K difference cannot be called significant.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** an untested explanation of a difference whose significance is not shown.

### B-08: T_BKT ≈ 39.9 K for sample B08D

**Claim (verbatim).** "The BKT analysis of the R(T) data yields a … temperature of TBKT ≈ 39.9 K (see SI)." (p. 6)

**Internal evidence.** Fig. S3c: HN fit over 55–65 K, R between 2 and 23 ± 2 Ω; fitted T_BKT = 39.9 K lies 15–25 K below the window, which is 0.38–0.63 in T/T_BKT − 1. Table S3 gives 33 K for B08D. No uncertainty is given. A 7 K spread between two entries of the paper is 18 % of the value. No I–V data corroborate it.

**Literature.** HN is a critical-regime form [C-003 context].

**Alternatives.** A window far from T_BKT lets the fitted T_BKT trade off with b and A.

**Standard practice.** Window sensitivity test and a second criterion (P-11, P-29).

**Strongest reading.** An HN form fitted to 55–65 K gives a T_BKT parameter of 33–40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3c; Table S3, p. 19
- **Would settle it:** window-dependence of the HN fit, with an I–V check on B08D.
- **Summary:** the value depends on a window far from T_BKT and differs between the SI figure and table.

### B-09: signatures consistent with BKT correlations

**Claim (verbatim).** "we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations" (Abstract)

**Internal evidence.** Three samples (B18, B08D, B06C) give R(T) that an HN form describes (Figs. 1d, S3c, S4a). For B18 α(T) crosses 3 at a temperature within about 1 K of the HN parameter (Fig. 1f, B-06). The abstract's wording is hedged ("consistent with"), and does not claim an exclusive identification.

**Literature.** [C-003] and [C-002] show that these signatures can be mimicked (inhomogeneity, heating) and that Pearl-length screening has to be checked for large samples; [C-003] reports that a smooth α(T) alone does not identify BKT. Those caveats bear on stronger statements (B-04, B-06, G-01), not on this hedged one.

**Alternatives.** Inhomogeneity and TAFF also give signatures "consistent with" BKT; the abstract does not claim to exclude them.

**Standard practice.** Several independent probes on the same device (R, V(I), kinetic inductance or penetration depth) (P-13, P-29).

**Strongest reading.** The claim as written: the data show features that a BKT picture predicts (a foot of the transition that an HN form describes, a V ∝ I^α regime with α reaching 3 near the HN T_BKT in one sample).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d–f
- **Summary:** as a hedged statement, the R(T) and I–V features are consistent with BKT; stronger statements are judged in B-04, B-06 and G-01.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06, B-08 (G-01, G-02)
- Registry changes made in this phase: none
