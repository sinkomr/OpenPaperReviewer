# Phase 3: Group C, magnetoresistance and Hall

### C-01: Large MR 'of the film'

**Claim (verbatim).** "The film exhibits a large non-saturating quasi-quadratic magnetoresistance (MR)" (Abstract)

**Internal evidence.** Fig. 3(a): MR 1.87e3% at 2 K, 7 T, with exponent 1.48-1.75 and no saturation up to 7 T. That is well shown for the sample.

**Literature.** Films of this phase on insulating LSAT show about 1% MR at 7 T [C-002]. Ref. [57] finds MR of order 10^4 % at 9 T for SrTaO3 on SrTiO3, 0.1% for SrVO3 on SrTiO3 (no charge transfer), and attributes the former to combined film, interface and substrate conduction [C-001]. A later preprint on SrTaO3/SrTiO3 needs an interface gas and the oxygen-deficient substrate to describe its data [C-009].

**Alternatives.** Reduced SrTiO3 has mobility of order 10^4 cm2/Vs and large MR [C-003]. The paper reports no bare-substrate, insulating-substrate or thickness control.

**Standard practice.** P-22 controls are required here, because the growth conditions (1e-7 mbar, 620 C) are reducing for SrTiO3.

**Strongest reading.** The SrTaO3/SrTiO3 sample shows large, non-saturating MR with exponent between 1.5 and 1.75.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Sec. II.1; C-001; C-002; C-003
- **Would settle it:** MR of the film on an insulating substrate and of a bare substrate processed identically.
- **Summary:** MR is real for the sample; assignment to the SrTaO3 film is not shown and other work argues against it.

### C-02: MR values

**Check.** 2170/1870 = 1.160, and Fig. 3(a) shows these values. Fig. 2(b) gives MR(7 T) of about 20-23 (2000-2300%) with zero-field values of about 0.2 uOhm cm, consistent within reading error. No repeat cooldowns or uncertainty are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values and ratio agree with the figures.

### C-03: Nonlinear Hall as two-band

**Claim (verbatim).** "a nonlinear Hall effect characteristic of two-band transport" (Abstract; Sec. III.3)

**Internal evidence.** Fig. 4(a) shows rho_yx that is odd in field and weakly nonlinear, reaching about 0.8 nOhm m at 7 T. Curvature shows more than one conduction channel, not that the channels are an electron and a hole band of the film. The apparent single-carrier density is B/(e rho_yx) = 7/(1.6e-19 x 0.8e-9) = 5.5e28 m^-3 = 5.5e22 cm^-3 if the current is assigned to 19 nm, 3.4 times one electron per Ta (1.6e22 cm^-3) (calculation; compensation can raise this figure, so it is not by itself a contradiction).

**Literature.** Ref. [57] fits SrTaO3/SrTiO3 Hall data with three parallel carriers: film, interfacial gas and SrTiO3 [C-001]; Arafath et al. likewise [C-009]. Films on LSAT show linear, single-electron Hall response [C-002].

**Alternatives.** Parallel channels in film, interface and substrate produce the same curvature. The Hall angle is small (rho_yx/rho_xx = 0.8/41.8 = 0.019 at 2 K, 7 T), so one electron channel in reduced SrTiO3 could not by itself give these data; a compensating channel, such as the hole-like interface gas of [57] and [C-009], would be needed.

**Standard practice.** Thickness-resolved or insulating-substrate Hall data.

**Strongest reading.** The sample's Hall response is nonlinear and needs more than one carrier channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-001; C-002
- **Would settle it:** Hall measurements on an insulating substrate, and a thickness series.
- **Summary:** Curvature shows multiple channels, not two bands of the film.

### C-04: Kohler violation

**Check.** In Fig. 3(c) the curves overlap at low x and separate by about 20% near x = 3e9 T/(Ohm m) (2 K against 8 K). The x axis is labelled mu0H/rho0(T*) with T* undefined, but its range matches 7 T / rho0(T). The violation is visible; it holds for the sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves separate by about 20% at high field.

### C-05: Meaning of the violation

**Claim (verbatim).** "indicating the presence of multiple scattering times originating from the multiple FSs [70], which leads to large non-saturating MR." (Sec. III.2, p. 5; Abstract)

**Internal evidence.** The paper's own Fig. 4(d) has the carrier density changing from 1.5e21 to 1.8e21 cm^-3 between 2 and 6 K, which alone breaks conventional Kohler scaling.

**Literature.** Xu et al. report Kohler violation from thermally induced change of carrier density and restore scaling with an extended rule [C-007].

**Alternatives.** Temperature-dependent carrier density; parallel conduction through layers with different temperature dependence.

**Standard practice.** Test the extended Kohler rule with n(T) (P-24).

**Strongest reading.** The sample is not described by one temperature-independent carrier population with a single scattering time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); C-007
- **Would settle it:** Apply the extended Kohler rule; identify the conducting layers.
- **Summary:** Violation has other causes, including the paper's own n(T); it does not identify multiple Fermi surfaces as the cause.

### C-06: Two-band densities and mobilities

**Claim (verbatim).** "Semiclassical two-band analysis yields carrier densities and mobilities of the order ∼ 1021 cm−3 and ∼ 104 cm2 V−1 s−1 , respectively." (Abstract; Sec. III.3; Conclusion)

**Internal evidence.** The fit parameters do not reproduce the measured rho_xx (see C-07). A mobility of order 10^4 cm2/Vs is supported by the width of sigma_xx(B) (half maximum near 1 T). The densities are per film volume, so they assume all current is in the 19 nm film.

**Literature.** If SrTiO3 conducts, the densities have no meaning: Ref. [57] finds substrate carriers near 1e16 cm^-3 and an interfacial sheet near 1e13 cm^-2 [C-001]. Films on insulating LSAT have mobility below 1 cm2/Vs [C-002].

**Alternatives.** A high-mobility channel in SrTiO3 or at the interface [C-003].

**Standard practice.** Uncertainties, fit covariance, and a model of all channels.

**Strongest reading.** The sample contains carriers with mobility of order 10^4 cm2/Vs; their density and location are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b-e), Fig. 2(b); C-001; C-002
- **Would settle it:** A multichannel fit of rho_xx and rho_yx that reproduces both, on data where the conducting layer is known.
- **Summary:** High mobility is indicated; the densities and their assignment to film bands are not.

### C-07: Fit quality

**Claim (verbatim).** "The fits show good agreement with the experimental data, as illustrated in Figs. 4(b) and 4(c)" (Sec. III.3, p. 5)

**Internal evidence.** Calculation with Eqs. (5), (6) and the values read from Fig. 4(d, e). 2 K: n_e, n_h = 1.496, 1.473e21 cm^-3; mu_e, mu_h = 0.99, 0.96 m2/Vs. Zero field: sigma = e(n_e mu_e + n_h mu_h) = 4.6e8 S/m, rho = 0.22 uOhm cm (matches). At 7 T: sigma_xx = e[n_h mu_h/(1+(mu_h B)^2) + n_e mu_e/(1+(mu_e B)^2)] = 9.8e6 S/m and sigma_xy = -5.7e5 S/m, so rho_xx = sigma_xx/(sigma_xx^2+sigma_xy^2) = 10.2 uOhm cm and MR = 4600%; measured: 4.18 uOhm cm, 1870%. rho_yx = 5.9 nOhm m; measured about 0.8. Nearly compensated carriers of equal mobility give MR close to mu^2 B^2 = 46, independent of n, so matching 18.7 needs mu near 0.62 m2/Vs. 4 K, 6 K, 10 K give 4300, 3200, 2300% against measured about 2060, 2170, 1700%. The drawn fit in Fig. 4(b) itself lies at about 1.65e7 S/m at 7 T, roughly 35% below the data (about 2.5e7), and above the 1.0e7 that the plotted parameters give. sigma_xy near its peak agrees. rho_yx is about sigma_xy/sigma_xx^2, so its mismatch follows mostly from sigma_xx; it is large only at 2 and 4 K (predicted 5.9 and 4.0 against about 0.8) and within about 30% from 6 K up. The MR mismatch is 2.5, 2.1, 1.5 and 1.35 times at 2, 4, 6 and 10 K and does not depend on small differences between the two channels.

**Literature.** Not needed.

**Strongest reply.** The drawn curves follow the data by eye and sigma_xy agrees. The drawn sigma_xx is nevertheless a third low at 7 T, and the reported parameters give a curve well below the data from 2 T up.

**Alternatives.** A transcription error in Fig. 4(d, e), a different fitted function, or different units would each explain the mismatch; none can be told from the paper.

**Standard practice.** Overlay fits on rho_xx(B) and rho_yx(B), give residuals and uncertainties.

**Strongest reading.** The fit reproduces the zero-field conductivity and the low-field sigma_xy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b, d, e), Fig. 2(b), Fig. 3(a), Eqs. (5)-(6)
- **Would settle it:** The fitted parameter table and model curves for rho_xx and rho_yx at every temperature.
- **Summary:** Plotted parameters predict about 2.5 times the measured MR and 7 times the Hall resistivity at 2 K and 7 T.

### C-08: Compensation and the 6 K maximum

**Claim (verbatim).** "reaches nearly perfect compensation at 6 K (ne /nh ≈ 1.003), which reflects in a maximum MR" (Sec. III.3, p. 6)

**Internal evidence.** The plotted parameters give MR at 7 T of 4630, 4310, 3180 and 2270% at 2, 4, 6 and 10 K (calculation as in C-07): monotonically falling, with no 6 K maximum, because the mobility drop outweighs any change of n_e/n_h. The change of n_e/n_h from 1.016 to 1.003 compares densities whose plotted error bars are about +/-0.014e21 on 1.5e21, about 1% each.

**Literature.** Not needed.

**Alternatives.** The 6 K maximum may come from a change of the zero-field resistivity or of parallel channels.

**Standard practice.** Show that the fitted model reproduces MR(T).

**Strongest reading.** The MR is largest near 6 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d-f), Fig. 3(a), Eq. (5)
- **Would settle it:** Model MR(T) computed from the fitted parameters set against the measured one.
- **Summary:** The paper's own fit parameters give no MR maximum at 6 K.

### C-09: Exponent as compensation

**Claim (verbatim).** "This quasi-quadratic behavior points to the presence of nearly compensated electron and hole charge carriers [73]" (Sec. III.2, p. 4-5)

**Internal evidence.** m is 1.48 at 2 K. A near-quadratic law also follows from uncompensated multiband or multilayer conduction below the high-field limit. Sec. III.5 later uses the same m to argue the opposite (C-10).

**Literature.** Ref. [73] not opened.

**Alternatives.** Several parallel channels; mobility distribution.

**Standard practice.** Compensation is read from the Hall analysis, not the exponent.

**Strongest reading.** The MR exponent is between 1.5 and 1.75.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), Sec. III.5
- **Would settle it:** An independent carrier count.
- **Summary:** The exponent does not show compensation, and the paper later argues the reverse.

### C-10: Rejecting compensation

**Claim (verbatim).** "This suggests that charge carrier compensation is not the underlying mechanism responsible for the observed large, non-saturating MR." (Sec. III.5, p. 8)

**Internal evidence.** The paper's own fit has n_e/n_h within 1.6% of 1 and mu about 10^4 cm2/Vs, which is the compensated two-band case; that model gives m = 2 exactly, so the fit and the measured m = 1.5 disagree (C-07). Secs. III.2 and III.3 invoke compensation to explain the MR and its 6 K maximum.

**Literature.** Not needed.

**Alternatives.** Field-dependent parallel channels give m below 2 while compensation in one channel still contributes.

**Standard practice.** Decide with a model that reproduces rho_xx and rho_yx.

**Strongest reading.** The data are not described by an ideal compensated two-band model with constant parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. III.2, III.3, III.5; Fig. 4(d-f)
- **Would settle it:** A fit that reproduces both tensor components, then test the sensitivity of MR to n_e/n_h.
- **Summary:** Conflicts with the paper's other sections and rests on a model that does not fit.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
