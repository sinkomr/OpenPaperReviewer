# Group F: Hall effect and the interfacial 2DEG

The Hall analysis, the three-carrier fit and the interfacial 2DEG. Conductances: G = e n mu per square.

### F-01: Linear negative Hall slope at 100-300 K: electron-like single channel

**Check.** Fig. 6b shows straight lines with negative slope, Rxy of about 2.5 Ohm at 9 T for 100-200 K and about 2.0 Ohm at 300 K. Antisymmetrized as stated. The single-carrier reading assumes one band; linearity at high T is expected for a low-mobility metal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b, S9a

### F-02: n about 2e21 cm^-3 in reasonable agreement with n_theory 1.55e22

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3" (Sec. III.B, p. 8; Fig. S9c)

**Internal evidence.** 1/a^3 with a = 4.007 A is 1.55e22 cm^-3, which agrees with the quoted n_theory. The measured n of 2e21 cm^-3 is 13% of that, a factor of about 8 below the limit, not "reasonable agreement". The 13% is close to the XPS Ta4+ fraction (10.7% x 1.55e22 = 1.7e21), which the paper does not note. That reading implies that most Ta is 5+ and few carriers per unit cell, not a metal with one free electron per cell (see A-07).

**Literature.** In [28] the STA film carrier density is taken as about 1.7e22 cm^-3 [C-002]; the lower value here is not discussed.

**Alternatives.** None beyond those noted under internal evidence.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-17, P-16).

**Strongest reading.** n is about 2e21 cm^-3 under a single-band reading, about 13% of the one-electron-per-cell count, consistent with a low Ta4+ fraction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9c, Fig. 2d

### F-03: Nonlinear Hall effect shows multi-channel conduction with holes and electrons

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Abstract; Sec. III.B, p. 9; Fig. 6a)

**Internal evidence.** Fig. 6a shows a nonlinear Rxy at 2-20 K, with a lower low-field slope than high-field slope (about 0.6 and about 1.1 Ohm/T at 2 K), the shape a minority hole-like channel of high mobility produces in a model with fixed carrier signs. The hole sign is an input (s_2DEG = +1 is "set"), not an output.

**Literature.** Ref. [28] fits the same shape and says that the hole-like band "despite no physical hole-like pockets, can be attributed to portions of the Fermi surface with negative curvature", and that the multicarrier fit is "semi-qualitative" with large errors [C-002].

**Alternatives.** Multi-band electrons with Fermi-surface curvature; inhomogeneous current distribution between film and STO; a field-dependent carrier density.

**Standard practice.** Fit rho_xx(B) and rho_xy(B) together, give uncertainties, and show that the hole assignment is robust.

**Strongest reading.** Nonlinear Rxy shows more than one conduction channel or band of different mobility at low T. Hole-like carriers are an assumption of the model.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Sec. III.B p. 10; C-002
- **Would settle it:** Joint fit of rho_xx(B) and rho_xy(B) with uncertainties and a test of sign-free alternatives.

### F-04: Interfacial 2DEG mobility of about 3000 cm2/Vs at 2 K

**Claim (verbatim).** "reaching a maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film." (Abstract; Sec. III.B, p. 10; Fig. 6c)

**Internal evidence.** The value comes from fitting Rxy only, with three of six parameters fixed (n_STA, mu_STA from 300 K; mu_STO = 1000). No uncertainty, fit-quality measure or uniqueness test is given. See F-06 for the conflict with the 2 K resistivity. Fig. 6c shows 11.4 nm (3050) and 32.5 nm (2900); the text names only the 32.5 nm film; Fig. 6a shows the fit for the 11.4 nm film. The Hall magnitude and the 2 K sheet resistance of the 11.4 nm film (R_sq 0.031 Ohm, Table S1) imply an effective Hall mobility of about 3e5 cm2/Vs, not 3e3.

**Literature.** The model and nearly the same parameters come from [28]: n_2DEG 1.5e13 cm^-2, mu 3700, mu_STO 1000, n_STO about 8e15, with the statement that "the multicarrier analysis only gives a semi-qualitative understanding ... the estimated error in the stated numbers is likely large" [C-002]. The present fit therefore repeats, rather than independently confirms, that result. Mobility is also well below those of STO-based 2DEGs: [28] cites "in excess of 100,000 cm2V-1s-1" [C-002].

**Alternatives.** A different parameter set (for example higher mu_STA) fitting equally well; other carriers; contributions from the film at 2 K (mu_STA at 2 K is not 25 cm2/Vs given the RRR).

**Standard practice.** Fit to rho_xx(B), rho_xy(B) and the zero-field sheet conductance at once; mobility spectrum analysis [60]; give confidence intervals.

**Strongest reading.** A model in which a fitted component has mobility of order 3e3 cm2/Vs and sheet density of order 1e13-1e14 cm^-2 reproduces Rxy(B). Its uniqueness and physical identity as an interface 2DEG are not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6c, Table S1, Sec. III.B p. 10; C-002
- **Would settle it:** Mobility-spectrum or joint rho_xx/rho_xy fits with uncertainties, ideally on STA grown on an insulating substrate and on a STO control with no film.

### F-05: A high-mobility hole-like interfacial 2DEG is present

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG)" (Abstract; Sec. III.B; Conclusions)

**Internal evidence.** The hole-like sign is an assumption ("we set s_2DEG = +1 to represent hole-like transport at the interface"). The interface is not shown to be two-dimensional (no field-angle dependence, no quantum oscillations, no gating). Fig. 6d shows n_2DEG moving between 0.2 and 1.1e14 cm^-2 with strong non-monotonic T dependence (see F-09).

**Literature.** Ref. [28] predicts charge transfer from STA into STO, i.e. electron accumulation in STO, and its own hole-like assignment is a fitting choice, explicitly noted as having "no physical hole-like pockets" [C-002].

**Alternatives.** Multi-band or curved-Fermi-surface electron transport; electron accumulation in STO with mixed mobility; sample inhomogeneity.

**Standard practice.** Evidence from a measurement sensitive to carrier sign (Seebeck, ARPES, quantum oscillations) or a controlled substrate series.

**Strongest reading.** A hole-like component in the Hall fit is a mathematically convenient description of the nonlinear Hall curve. A hole gas at the interface is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 10 (s_2DEG set to +1); C-002
- **Would settle it:** A measurement sensitive to carrier sign or dimensionality (Seebeck, quantum oscillations, angle dependence, gating) of the interface.

### F-06: Constraining three parameters gives a unique and physically meaningful fit

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence." (Sec. III.B, p. 10; Eqs. 3-4)

**Internal evidence.** mu_STA and n_STA are taken from 300 K Hall data (n 2e21 cm^-3, mu about 25 cm2/Vs) and held at 2 K. The paper's own rho(T) falls by RRR of 1e3-4e3 at nearly constant n (Fig. S9c), so mu_STA(2 K) = 1/(e n rho) is 1.7e4 to 8.8e4 cm2/Vs for Table S1 rho0 (3.5e-8 to 1.9e-7 Ohm cm). Using mu_STA = 25 gives a STA sheet conductance of about 9e-3 S (n x t = 2.3e15 cm^-2). The fitted 2DEG gives e n mu of 0.014-0.048 S (n 3e13-1e14, mu 3000), and STO with n of 1e16 cm^-3 gives 8e-2 S at most (full 0.5 mm substrate) and much less for a thin layer. The sum is below 0.2 S, whereas the measured 2 K sheet conductance of the 11.4 nm film is about 32 S (Table S1). Such a model has a sheet resistance of order 10 Ohm, about 300 times the measured 0.031 Ohm. The paper does not say whether rho_xx(B) was fitted.

**Literature.** Ref. [28] used mu_STA about 1 cm2/Vs and describes the same constraint [C-002].

**Alternatives.** Fixed parameters are wrong at 2 K; the true STA mobility is much higher than 25 cm2/Vs.

**Standard practice.** Constrain with the measured zero-field conductance and rho_xx(B); report the uncertainty of fixed values.

**Strongest reading.** The constraints reduce the parameter count; they do not produce a unique or physically consistent solution, and they conflict with the measured 2 K conductance.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table S1 (rho0, thickness), Fig. 6a, 6c, 6d, Fig. S9, Sec. III.B p. 10; C-002
- **Would settle it:** A joint fit of rho_xx(B) and rho_xy(B) with the measured zero-field conductance as a constraint.

### F-07: Three-carrier model reproduces the Hall data

**Check.** The red lines in Fig. 6a follow the data at 2-20 K for the 11.4 nm film. Only Rxy is fitted, with three free parameters per temperature; the S-shaped curves are smooth and a three-parameter family is expected to follow them. No residuals are given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a

### F-08: mu_2DEG is an order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]." (Sec. III.B, p. 10; Conclusions)

**Internal evidence.** No LAO/STO mobility value is quoted. The conclusion repeats "an order of magnitude higher than canonical oxide interfaces such as LAO/STO".

**Literature.** The abstract of [31] reports LAO/STO electron-doped interfaces with "extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1" [C-003], more than three times 3000. Ref. [28] puts STO-based 2DEG mobilities "in excess of 100,000 cm2V-1s-1" [C-002]. Ref. [30] reports a single electron band, not a mobility benchmark for LAO/STO [C-001].

**Alternatives.** A reply is that typical LAO/STO samples have lower mobility than the best ones (mobility depends strongly on growth and density); "conventional" would then mean typical. The paper does not say so, and the cited source reports the high value.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-12, P-15).

**Strongest reading.** A mobility of about 3000 cm2/Vs is of the order of many oxide 2DEGs, below the best LAO/STO values.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-002
- **Would settle it:** A table of LAO/STO mobilities at 2-4 K with sources, against the fitted value.

### F-09: n_2DEG nearly independent of temperature, slight decrease on cooling

**Check.** Fig. 6d: for 11.4 nm n_2DEG is about 0.3, 0.42, 0.52, 0.78, 1.02, 0.58 and 0.96 (x1e14 cm^-2) at 2, 5, 7, 10, 12, 15 and 20 K, a factor of 3 range with a jump at 12-15 K. For 32.5 nm it goes from 0.25 to 1.15 (a factor of 4.5). This is not "nearly temperature-independent"; the paper does not comment on the non-monotonic jump.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6d

### F-10: STA on STO gives a high-mobility 2DEG by interfacial charge transfer [28]

**Check.** Ref. [28] (full text) predicts charge transfer from SrTaO3 into SrTiO3 by DFT and a band-alignment argument and infers a 2DEG from transport and the STA/GdScO3 control; it does not image or measure the 2DEG directly [C-002]. "Generates" is a fair reading of an inferred, supported result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04, F-05
- Registry changes made in this phase: none
