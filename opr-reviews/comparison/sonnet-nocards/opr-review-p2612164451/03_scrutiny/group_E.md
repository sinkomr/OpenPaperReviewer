# Phase 3: Group E: Hall effect and the three-carrier analysis

### E-01: Linear Hall at high T shows a single species

**Claim (verbatim).** "At these high temperatures, the Hall resistance displays a perfectly linear dependence on the magnetic field with a negative slope. This confirms that transport is predominantly governed by electron-type charge carriers, characteristic of a conventional metal with a single carrier species." (Sec. III.B, p. 8; Fig. 6b, S9a)

**Internal evidence.** The Hall curves at 100-300 K are linear with negative slope (Fig. 6b, S9a). At room temperature mu B is about 0.03 for mu = 30 cm2/Vs and B = 9 T, so any set of channels gives a linear Hall signal. Linearity then tells only that the weighted sign is electron-like.

**Literature.** None needed.

**Alternatives.** Several channels with weak mobility contrast.

**Standard practice.** Say "effective single carrier".

**Strongest reading.** Electron-type carriers dominate the Hall response at 100-300 K; a single carrier species is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b; paper: Fig. S9a
- **Would settle it:** None needed beyond rewording.

### E-02: n of 2e21 cm-3 in agreement with the 5d1 limit

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3" (Sec. III.B, p. 8; Fig. S9c)

**Internal evidence.** 1/(4.007 A)^3 = 1.55e22 cm-3 as stated. Fig. S9c gives 2.0-2.4e21 cm-3 for the 11.4 nm film (the quoted "2e21") and 0.7-0.8e21 for the 32.5 nm film, which the text does not mention. The measured densities are 6-20 times below the limit, not in "reasonable agreement". They are close to 10.7% Ta4+ x 1.55e22 = 1.7e21 (A-04).

**Literature.** C-001 describes the SrTaO3 carrier density as of order 1e22 cm-3.

**Alternatives.** Hall density here is of the whole stack, converted with the film thickness.

**Standard practice.** Report n for each film and discuss the difference.

**Strongest reading.** n is 0.7-2.4e21 cm-3, a factor 6-20 below one electron per cell, consistent with the Ta4+ fraction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9c; paper: Fig. 2c
- **Would settle it:** Quote both films' densities and drop "reasonable agreement".

### E-03: High-temperature conduction is bulk STA

**Claim (verbatim).** "we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime." (Sec. III.B, p. 8-9; Fig. S9)

**Internal evidence.** At 300 K the sample's rho of about 1e-4 ohm cm and mu of 30 cm2/Vs correspond to a film-like conductor. By 100 K Fig. S9b gives mu of 730 cm2/Vs and rho (Fig. 3c) has fallen by a factor of about 25, so it is not shown where the substrate begins to matter.

**Literature.** C-001: STA on GdScO3 has rho of about 1e-4 ohm cm independent of temperature, so at 300 K the film dominates.

**Alternatives.** Substrate contribution beginning below 200 K.

**Standard practice.** Control on a non-STO insulator (P-29).

**Strongest reading.** Film conduction dominates at 300 K; the range 100-200 K is not shown to be film dominated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9b; C-001
- **Would settle it:** Hall and rho(T) of STA on GdScO3 or LSAT.

### E-04: Non-linear Hall shows holes and electrons coexisting

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Abstract (multi-channel sentence); Sec. III.B, p. 9; Fig. 6a)

**Internal evidence.** Fig. 6a shows Rxy bending away from linearity below 20 K, steeper near zero field. That shows more than one channel (at this sample's mobility the Hall angle is of order 10 at 9 T, where the shape of Rxy is sensitive to compensation). The model sets s_2DEG = +1; the data are not shown to require it, and no fit with all-electron channels is compared.

**Literature.** C-001 states that its hole-like channel "is chosen to be the 2DEG" because bulk STO shows electron-like slopes, and notes that high-mobility STO 2DEGs commonly show both signs; the same assumption is carried over here.

**Alternatives.** Two or more electron channels with different mobilities (STA and reduced STO); a hole-like effective response from Fermi-surface curvature, which C-001 also mentions.

**Standard practice.** Show an alternative fit with s = -1 for all channels and compare (P-31).

**Strongest reading.** More than one conduction channel is present at low temperature. Whether one is hole-like is an assumption of the fit.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; paper: Sec. III.B p. 10 (s_2DEG = +1 set by hand); C-001
- **Would settle it:** Fits with all-electron channels, constrained by sigma_xx and MR as well, and Rxy at several temperatures.

### E-05: Fixing n_STA and mu_STA at room-temperature values

**Claim (verbatim).** "nSTA and µSTA were fixed to the values extracted from our room-temperature Hall measurements (see Supplementary Material Section S7), where conduction occurs predominantly through the bulk STA layer." (Sec. III.B, p. 10; Eq. 4; Fig. S9)

**Internal evidence.** The room-temperature mobility used is about 25-30 cm2/Vs (Fig. S9b), but the same figure shows mu rising to 730 cm2/Vs by 100 K, and Fig. 3a gives RRR = 3897, so the film mobility at 2-20 K cannot be 25. Sheet-conductance check for the 11.4 nm film: the model channels give 9.2e-3 S (STA: 2.3e15 cm-2 x 25), 1.4e-2 S (2DEG: 3e13 cm-2, 3000) and for STO about 0.08 S (n = 1e16 cm-3 over an assumed 0.5 mm substrate, mu = 1000), total of order 0.1 S. The measured sheet conductance at 2 K is t/rho = 11.4e-7 cm / 3e-8 ohm cm = 38 S (Fig. 3c). The model is about 400 times too low; the 2DEG with the quoted n and mu carries about 4e-4 of the measured conductance. The fit to Rxy alone does not see this because sigma_xx(0) and the MR are not fitted. n_STO is given per volume and n_2DEG per area, and no layer thickness is stated.

**Literature.** C-001 describes the same type of three-channel fit and notes that the 2 K nominal resistivity needs high-mobility substrate carriers; mu_STO here is fixed at about 1000 cm2/Vs.

**Alternatives.** The conducting 2 K channel has mobility 1e4-1e5 cm2/Vs, far from every fixed value.

**Standard practice.** Fit Rxx(B) and Rxy(B) together with free mu_STA(T) (P-30).

**Strongest reading.** The three-carrier model with the stated fixed parameters reproduces the shape of Rxy at 2-20 K; it cannot reproduce the measured resistance or MR, so the fitted 2DEG parameters are not determined by the data.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. S9b; paper: Fig. 3a; paper: Fig. 3c; paper: Sec. III.B p. 10 (fixed parameters)
- **Would settle it:** Joint fit of Rxx(B), Rxy(B) and sigma_xx(0) with mu_STA(T) free and an explicit STO layer thickness.

### E-06: High-mobility hole-like interfacial 2DEG at 3000 cm2/Vs

**Claim (verbatim).** "Non-linear Hall effect measurements at low temperatures reveal multi-channel conduction, uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1" (Abstract; Sec. III.B, p. 10; Fig. 6c, 6d)

**Internal evidence.** mu_2DEG is 3000 cm2/Vs at 2 K for the 11.4 and 32.5 nm films (Fig. 6c); n_2DEG is 0.2-1.1e14 cm-2 (Fig. 6d). Only two films are fitted, with no parameter uncertainty. Three of six parameters are fixed (E-05), the sign is imposed (E-04), and the 2DEG is not shown to be two-dimensional (no angular dependence, no thickness series). Its fitted n varies by 3-5 times with temperature (E-08). With n = 3e13 cm-2 and 3000 cm2/Vs the channel carries about 4e-4 of the measured conductance (E-05), so the high-mobility transport and the 1200% MR must come from a channel the model does not contain. Mobility 3000 is not exceptional for STO-based gases (E-09).

**Literature.** C-001 (the source of the model) obtained mobilities "of several thousand" and n_2DEG of order 1e13 cm-2 with the same assignment; C-004 reports more than 1e4 cm2/Vs for LAO/STO. The present values add no independent confirmation of C-001.

**Alternatives.** An electron-only multichannel Hall response; a high-mobility reduced-STO channel; fit-parameter degeneracy.

**Standard practice.** Fit with all channels free where the data allow, give uncertainties, test carrier sign and dimension (P-31, P-32, P-3).

**Strongest reading.** The low-temperature Hall effect requires more than one channel. A fit with a hole-like 2DEG of about 3000 cm2/Vs describes Rxy only under constraints that contradict the paper's other data; the 2DEG itself is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 6c, 6d; paper: Sec. III.B p. 10; C-001; C-004
- **Would settle it:** Joint fit of Rxx, Rxy and MR with free mu_STA(T), all-electron alternative, and the same measurement on STA/non-STO insulator and bare reduced STO.

### E-07: n_STO of 1e16 cm-3 matches the literature

**Claim (verbatim).** "The fitting yields an estimated substrate carrier concentration of nSTO ≈ 1016 cm−3 , which matches with values reported for oxygen-deficient STO in prior literature (1016 − 1020 cm−3 ) [28, 63, 64]." (Sec. III.B, p. 10)

**Internal evidence.** The quoted literature range spans four orders of magnitude, so a match is not discriminating. n_STO is given per volume in a sheet-conductance model without a layer thickness. The value of 1e16 cm-3 is the value C-001 also found.

**Literature.** C-001 reports n_STO of order 1e16 cm-3 from its fit.

**Alternatives.** None needed.

**Standard practice.** Quote a thickness and sheet density.

**Strongest reading.** The fitted n_STO lies inside a wide literature range.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 10; C-001
- **Would settle it:** State the STO layer thickness used.

### E-08: n_2DEG nearly temperature independent

**Claim (verbatim).** "In the 2–20 K range, n2DEG remains nearly temperature-independent, showing only a slight decrease with cooling as expected for a metallic channel." (Sec. III.B, p. 10; Fig. 6d)

**Internal evidence.** Fig. 6d: for 11.4 nm n_2DEG is 0.3e14 at 2 K, 1.0e14 at 12 K, 0.58e14 at 15 K and 0.96e14 cm-2 at 20 K; for 32.5 nm it is 0.22e14 at 7 K and 1.14e14 at 20 K. That is a factor 3-5 over 2-20 K, with a jump at 12-15 K. This is neither "nearly temperature-independent" nor a slight decrease.

**Literature.** None needed.

**Alternatives.** Parameter trade-off between channels in the fit.

**Standard practice.** Report fit uncertainties (P-3, P-23).

**Strongest reading.** n_2DEG changes by a factor 3-5 between 2 and 20 K, non-monotonically for the 11.4 nm film.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d
- **Would settle it:** Uncertainties on the fitted n_2DEG(T) and a fit with n_2DEG tied to a single value.

### E-09: Mobility an order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]" (Sec. III.B, p. 10; Sec. IV)

**Internal evidence.** 3000 cm2/Vs is the paper's own value; the comparison depends on the LAO/STO value taken.

**Literature.** C-004 (abstract of [31]) reports for LAO/STO "extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1", higher than 3000. [14] is a SrNbO3 paper and C-002 (STA on LSAT) does not concern LAO/STO. C-001 reports mobilities "of several thousand" for STA/STO already.

**Alternatives.** Sample dependence: many LAO/STO samples have about 1e3 cm2/Vs at 2 K.

**Standard practice.** Compare with a stated LAO/STO sample class, with references.

**Strongest reading.** 3000 cm2/Vs is of the same order as common LAO/STO values and below the best-sample value of the cited source.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Quote the LAO/STO sample class and its mobility.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
