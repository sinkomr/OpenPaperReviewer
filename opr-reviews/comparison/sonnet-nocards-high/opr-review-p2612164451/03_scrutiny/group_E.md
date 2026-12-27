# Group E: Hall effect and the interfacial 2DEG

Claims E-01 to E-12. Verbatim texts are in `02_claims_registry.md`.

### E-01: Single-band electron transport at 100 to 300 K

**Check.** Fig. 6(b) and S9(a) show linear Rxy of negative slope at 100, 200, 300 K. 'Perfectly linear' and 'single carrier species' are stronger than the data (a low-mobility multi-band metal also gives a linear Hall signal), but the conclusion that electrons dominate at these temperatures follows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); Fig. S9(a)

### E-02: Carrier density 2e21 cm^-3, temperature independent

**Check.** Fig. S9(c): 11.4 nm film n is about 2.0e21 cm^-3 at 100 to 200 K and 2.4e21 at 250 to 300 K; the 32.5 nm film is about 0.7e21 cm^-3. So the temperature-independence holds, but only the 11.4 nm film has 2e21, and the two films differ by a factor of about 3. Multiplied by the thickness both give about 2.3e15 cm^-2 (see E-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c)

### E-03: Bulk STA dominates conduction at high temperature

**Claim (verbatim).** "Based on these high-temperature transport characteristics, we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction … channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime." (Sec. III.B, pp.8-9)

**Internal evidence.** The linear Hall signal and the T-independent n are consistent with a film that dominates at 300 K (its sheet conductance t/rho is about 1e-2 S, far above any 2DEG at those temperatures). But the carrier density is not a bulk-like volume density: n times thickness is 2.3e15 cm^-2 for both the 11.4 nm (2.0e21 cm^-3) and the 32.5 nm (0.7e21 cm^-3) film (Fig. S9c; read from the plot, two films). A bulk-doped layer should give a thickness-independent n in cm^-3. The paper then uses the 11.4 nm 2e21 cm^-3 as the STA carrier density at low temperature in the fit (E-07).

**Literature.** None cited and none needed.

**Alternatives.** Thickness-dependent oxygen content or a fixed sheet of carriers.

**Standard practice.** Hall density for all six films. (checklist: P-6, P-8, P-17)

**Strongest reading.** At 100 to 300 K the Hall response is that of one electron-like channel, with sheet density about 2.3e15 cm^-2 at both thicknesses shown; whether this is a bulk-film density is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** E-01, E-02
- **Basis:** paper: Fig. S9(c); Fig. S9(b)
- **Would settle it:** Hall density versus thickness for all films.

### E-04: Density consistent with literature and with 1.55e22

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3" (Sec. III.B, p.8)

**Internal evidence.** 2e21 cm^-3 is 13 percent of 1.55e22 cm^-3 (one electron per Ta), a factor of 7.7 below it, and 0.7e21 is a factor 22 below. 'Reasonable agreement' is not what these numbers give. The XPS Ta4+ fraction of 10.7 percent (A-10) times 1.55e22 gives 1.7e21 cm^-3, so the low density can be understood as 11 percent doping; the paper does not make that point, and it implies the film is mostly Ta5+ at the probed depth, not the SrTaO3 (Ta4+) that the comparison assumes.

**Literature.** [28] (C-002) says the density in SrTaO3 is 'of order 10^22 cm^-3'; [29] (C-006) studies STA/KTaO3 and its abstract does not give a density.

**Alternatives.** None beyond those given in the other fields.

**Standard practice.** Not specific to this claim beyond the checklist items listed in the registry. (checklist: P-15, P-17)

**Strongest reading.** The Hall density is about one eighth of the one-electron-per-formula-unit value.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. III.B (2e21 against 1.55e22); C-002
- **Would settle it:** State that the density is 13 percent of the theoretical value and reconcile with the XPS fraction.

### E-05: Nonlinear Hall effect at low temperature

**Check.** Fig. 6(a) shows Rxy(B) of the 11.4 nm film at 2 to 20 K with a visible departure from a straight line (at 2 K the slope appears to steepen with field). Only this one film is shown. The crossover to linear at high field is not clearly reached at 9 T. Raw (non-antisymmetrised) data are not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)

### E-06: Nonlinear Hall means hole and electron channels

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Sec. III.B, p.9; Fig. 6(a))

**Internal evidence.** A nonlinear Hall curve requires more than one channel (or an inhomogeneous or non-parabolic system); it does not by itself fix their signs. In a classical electron-only model |Rxy| is sublinear (low-field slope not smaller than high-field slope). At 2 K the 11.4 nm curve appears to steepen with field (visual reading), which is the sign that an opposite-sign contribution is present in a classical multi-band description. The paper imposes s_2DEG = +1 in the fit rather than testing it against an all-electron fit, and gives no comparison of fit quality.

**Literature.** [28] (C-002, full text) reports the same low-field-slope-smaller-than-high-field pattern, writes that the hole-like band 'is chosen to be the 2DEG, because bulk SrTiO3 ... is only known to exhibit electron-like Hall slopes', and adds that this 'despite no physical hole-like pockets, can be attributed to portions of the Fermi surface with negative curvature'. So the 'hole-like' label is a modelling choice with a different physical reading.

**Alternatives.** Negative-curvature Fermi-surface regions; two electron channels with sample inhomogeneity; field-dependent scattering.

**Standard practice.** Fit the sign structure as a test and report both fits; check against the magnetoresistance of the same sample. (checklist: P-8, P-28)

**Strongest reading.** The Hall curve shows more than one conduction channel; an effective hole-like contribution is a reasonable model reading, not a demonstration of hole carriers.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. III.B (s_2DEG = +1 set by hand); Fig. 6(a); C-002
- **Would settle it:** An all-electron versus electron-hole fit comparison and a combined fit with rho_xx(B).

### E-07: Constraints make the three-carrier fit unique and physical

**Claim (verbatim).** "Because this three-carrier formulation (Eq. 4) contains six independent fitting parameters, we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence." (Sec. III.B, p.10; Eq. (3), (4); Fig. 6; Fig. S9)

**Internal evidence.** The paper fixes mu_STA at its room-temperature Hall value (about 25 cm2/Vs for the 11.4 nm film) for fits at 2 to 20 K. Fig. S9(b) shows the STA film's own Hall mobility already about 740 cm2/Vs at 100 K for the 11.4 nm film, rising on cooling. The 2 K resistivity (Table S1 rho0 = 3.5e-8 ohm cm) with n = 2e21 cm^-3 implies about 9e4 cm2/Vs. So the fixed value is two to four orders of magnitude below the paper's own low-temperature STA mobility. The consequence is visible in conductance. The three-channel model has STA sheet conductance e n t mu = 9e-3 S (n = 2e21 cm^-3, t = 11.4 nm, mu = 25), the interfacial channel 0.014 to 0.05 S (Fig. 6c,d), and an STO channel e n mu d that stays below 0.02 S for any substrate thickness d up to 100 um (n = 1e16 cm^-3, mu = 1000). A numerical evaluation of Eq. (3,4) with these inputs gives sigma_xx(0) = 0.01 to 0.02 S. The measured zero-field sheet conductance at 2 K is t/rho0 = 32 S. The model is about 1600 to 3000 times too resistive, so it cannot be a description of the sample. The paper does not state d, so the n_STO sheet term is undetermined; Rxy was fitted alone, so nothing in the fit enforces the conductance sum.

**Literature.** [28] (C-002, full text) itself writes the conductance as G_total = G_STO + G_2DEG + G_STA and checks it against rho; the present analysis does not.

**Alternatives.** If mu_STA were taken near 1e5 cm2/Vs the STA channel would dominate the Hall response and the 2DEG parameters would change completely.

**Standard practice.** Fit sigma_xx(B) and sigma_xy(B) simultaneously, with uncertainties, and check the conductance sum (P-28). (checklist: P-2, P-4, P-11, P-22, P-28)

**Strongest reading.** A three-carrier fit to Rxy(B) alone with three parameters fixed to inconsistent values gives parameters that are not unique or physical.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Sec. III.B (mu_STA fixed at room-temperature value); Fig. S9(b); Table S1; Fig. 6(c,d)
- **Would settle it:** A simultaneous fit of Rxy(B) and rho_xx(B), with the STA mobility free, uncertainties, and the conductance sum shown.

### E-08: Interfacial mobility of about 3000 cm2/Vs

**Claim (verbatim).** "an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1 … reaching a maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film" (Abstract; Sec. III.B, p.10; Fig. 6(c))

**Internal evidence.** The value is the output of a fit to Rxy(B) alone with three free parameters (n_2DEG, mu_2DEG, n_STO) and three fixed ones that conflict with the paper's own data (E-07), with a hand-set hole sign (E-06), and no uncertainty. The interface channel carries 0.04 to 0.15 percent of the film's sheet conductance (D-11), so the Hall response is dominated by whatever other channels carry the current. The temperature range is 2 to 20 K; the n_2DEG curve in Fig. 6(d) is non-monotonic for the 11.4 nm film (1.0e14 at 12 K, 0.6e14 at 15 K, 1.0e14 at 20 K), a sign of an ill-conditioned fit. There is no measurement that would independently constrain a 3000 cm2/Vs channel (Shubnikov-de Haas, a mobility spectrum, or the MR of the same sample against mu).

**Literature.** [28] (C-002) reported 'mobilities ... of the range of several thousand' for the same system from the same model class; the present number reproduces that, but a second fit of the same kind is not an independent confirmation. [29] (C-006) reports a highest mobility of 430 cm2/Vs for STA/KTaO3.

**Alternatives.** A high-mobility electron channel in oxygen-deficient STO with n of order 1e16 cm^-3 (known to give very high mobility at low T) in place of an interface channel; model-dependent fit result.

**Standard practice.** Mobility spectrum analysis or simultaneous Hall and MR fits with uncertainties (P-28, P-3). (checklist: P-3, P-4, P-11, P-12, P-13, P-28)

**Strongest reading.** A Hall curve fit with a hand-set channel gives a mobility of order 3000 cm2/Vs for an effective 'hole-like' channel; the value is model dependent and not established as a property of an interface.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-07, E-06
- **Basis:** paper: Sec. III.B (three parameters fixed); Fig. 6(c,d); Fig. S9(b); C-002
- **Would settle it:** A simultaneous Hall and MR fit with free STA mobility, uncertainties, and an independent check such as quantum oscillations.

### E-09: A hole-like interfacial two-dimensional gas

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG)" (Abstract; Sec. III.B, pp.9-10; Fig. 6)

**Internal evidence.** Three things in the claim are not shown: that a distinct channel exists at the interface rather than in the reduced substrate; that its carriers are holes (sign imposed, E-06); and that it is two-dimensional (no angle-dependent, gate-dependent, or thickness-dependent test, and no channel thickness). A fitted n_2DEG of 0.25 to 1e14 cm^-2 has no independent check. No STA/insulator control and no treated-substrate control are given (B-05). The intro itself describes the 2DEG at STA/STO as formed 'via interfacial charge transfer [28]', which in [28] means electron accumulation in STO, so a 'hole-like' interfacial 2DEG is a different object from the one the introduction cites.

**Literature.** [28] (C-002): 'a large accumulation of charge occurs in SrTiO3'; the hole-like Hall component is a modelling choice in that work (E-06).

**Alternatives.** Electron channel(s) in reduced STO with nonparabolic bands; negative-curvature Fermi-surface region of the same channel; classical effects of inhomogeneity.

**Standard practice.** Evidence for a 2D channel: gating, angular dependence, or quantum oscillations; an insulating-substrate control (P-6, P-13, P-29). (checklist: P-6, P-8, P-12, P-13, P-29)

**Strongest reading.** A Hall curve at 2 to 20 K requires an extra low-density, higher-mobility channel in addition to the STA film; whether it is a 2D hole-like layer at the interface is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-06, E-07
- **Basis:** paper: Sec. III.B (sign imposed; no 2D test); C-002
- **Would settle it:** Gate-dependent or angle-dependent transport on the same sample, or quantum oscillations, plus the insulating-substrate control.

### E-10: Mobility an order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14,30,31]." (Sec. III.B, p.10; Sec. IV)

**Internal evidence.** No LAO/STO mobility value is given.

**Literature.** [31] (C-005, abstract opened) reports for LAO/STO 'extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1', above the paper's 3000. [28] (C-002, full text) writes that 2DEGs in SrTiO3 have 'extremely high mobilities, in excess of 100,000 cm2V-1s-1'. The erratum to [31] (C-010) changes only a y-axis unit label (Fig. 2a,b) and states that no result changes. [30] (C-001) is about STA on LSAT and gives no mobility comparison with LAO/STO that I found.

**Alternatives.** None beyond those given in the other fields.

**Standard practice.** Compare mobility at matched carrier density and temperature. (checklist: P-14, P-15)

**Strongest reading.** The reported mobility of 3000 cm2/Vs is lower than that of the best LAO/STO samples in the cited literature.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-08
- **Basis:** C-005; C-002
- **Would settle it:** State the LAO/STO mobility with matched conditions.

### E-11: Mobility consistent with previous STA reports and other 5d oxides

**Check.** [29] (C-006, abstract): the highest mobility in STA/KTaO3 is 430 cm2/Vs (a different substrate). [65] (C-009, abstract): above 60,000 cm2/Vs in bulk CaIrO3, a Dirac semimetal. Neither matches 3000 in the same regime. The cited-elsewhere work [28] (C-002) is the one that reports several thousand for STA/STO, and it is not cited here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-009; C-002

### E-12: n_2DEG nearly temperature independent

**Check.** Fig. 6(d): for 11.4 nm n_2DEG goes 0.3, 0.4, 0.5, 0.8, 1.0, 0.6, 1.0 (e14 cm^-2) from 2 to 20 K, a threefold drop on cooling from 12 K to 2 K and non-monotonic at 15 K; for 32.5 nm it goes 1.1e14 at 20 K to 0.25e14 at 2 K, a factor 4.5. This is not 'nearly temperature-independent' or a 'slight' decrease, and the temperature dependence of the fitted parameter is that of an unconstrained fit.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(d)

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 feeds E-07; E-06 and E-07 feed E-08 and E-09; E-08 feeds E-10, E-11, E-12 and F-01
- Registry changes made in this phase: none
