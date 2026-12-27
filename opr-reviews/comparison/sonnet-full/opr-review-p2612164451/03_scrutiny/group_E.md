# Group E: Hall effect and the interfacial two-dimensional gas

### E-01: High-temperature single-band Hall

**Claim (verbatim).** "For the 11-nm film, the room-temperature mobility is approximately µ ≈ 25 cm2 V−1 s−1 and increases monotonically upon cooling [Fig. S9(b)]" (Sec. III.B, p. 8; Fig. 6b, S9)

**Internal evidence.** Fig. 6b shows linear Rxy with negative slope at 100-300 K for the 11.4 nm film: Rxy = 2.5 Ohm at 9 T, which equals B/(n t e) for n = 2e21 cm^-3 and t = 11.4 nm (2.5 Ohm), as recomputed. Mobility: 1/(e n rho) with rho(300 K) = 1.0e-4 Ohm cm is 31 cm^2/Vs, versus 25 stated. Fig. S9 gives n and mu from 100 to 300 K. The raw transverse voltage and offsets are not shown (P-26).

**Literature.** [28]/[37] (C-001) give about 1 cm^2/Vs for STA at about 1e22 cm^-3 assumed; the present value is 25.

**Alternatives.** Not applicable.

**Standard practice.** Raw transverse signal (P-26).

**Strongest reading.** The 100-300 K Hall data for the thin film give a single electron-like band of density about 2e21 cm^-3 and mobility about 25-30 cm^2/Vs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Hall density against one electron per cell

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3 , which is expected for the 5d1 electronic configuration (one free electron per unit cell) of bulk STA [28, 29]." (Sec. III.B, p. 8)

**Internal evidence.** n = 2e21 cm^-3 against 1.55e22 cm^-3 (recomputed: 1/(4.007 A)^3 = 1.55e22) is 13%, a factor of 8 lower, hardly 'reasonable agreement'. The ratio 13% matches the XPS Ta4+ fraction 10.7% (A-03): 0.107 x 1.55e22 = 1.7e21. The paper does not make this link, which would be the proper comparison: the Hall density follows the doping by Ta4+, not one electron per unit cell.

**Literature.** [28]/[37] (C-001) use 1.7e22 cm^-3 (one electron per cell) for the STA channel in their own fit; [29] (C-006) reports STA/KTO carrier concentration depending on thickness (abstract).

**Alternatives.** Not applicable.

**Standard practice.** P-21.

**Strongest reading.** The Hall density is about one eighth of one electron per cell, in line with the XPS Ta4+ fraction; it is not close to the theoretical limit.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9c, Fig. 2c; C-001

### E-03: Bulk STA dominates at high T

**Claim (verbatim).** "we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime" (Sec. III.B, pp. 8-9; Fig. 6b, S9)

**Internal evidence.** Linear Hall at 100-300 K and a single-band mobility are consistent with a dominant channel, but linearity alone does not exclude parallel channels of similar sign and no test (e.g. field-dependent MR at those temperatures) is shown. The same section claims (B-05) that parallel channels explain the thickness dependence of rho(300 K) and that RRR 'anomaly'.

**Literature.** [28]/[37] (C-001) fit room-temperature data with substrate conduction scaled down by a factor of 7 in mobility; they also treat STA as the main channel at 300 K.

**Alternatives.** Parallel channels with the same sign add to a linear Hall signal.

**Standard practice.** P-27.

**Strongest reading.** At 100-300 K the STA film dominates the Hall signal; negligible parallel conduction is assumed, and conflicts with the reading of the 300 K resistivity trend in B-05.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 6b, Fig. 3d, Sec. III.B

### E-04: Nonlinear Hall shows hole- and electron-like channels

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Sec. III.B, p. 9; Fig. 6a)

**Internal evidence.** Fig. 6a shows Rxy bending away from linear at 2-20 K (low-field slope smaller than high-field slope, steepening with field). A nonlinear Hall signal means at least two carriers of different mobility (or a field-dependent scattering). The sign of the second carrier is not determined by the data: the authors choose it ('we set s_2DEG = +1').

**Literature.** [28]/[37] (C-001, full text) fit the same nonlinearity and say the hole-like band is 'chosen to be the 2DEG' because STO bulk gives electron-like Hall, 'despite no physical hole-like pockets', attributed to Fermi-surface regions of negative curvature.

**Alternatives.** Two electron-like bands of different mobility (STA film and reduced STO) give a nonlinear Rxy of the same shape in some parameter ranges; a multiband Fermi surface of STA itself (negative curvature) could give hole-like response.

**Standard practice.** Transport card items 4 (P-27): analysis using both rho_xx and rho_xy, parameters free or fixed, uncertainties.

**Strongest reading.** Several carrier channels with different mobilities coexist at low T. Whether one of them is hole-like is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Sec. III.B; C-001
- **Would settle it:** Fit rho_xx and rho_xy simultaneously and test an all-electron model.

### E-05: Three-carrier fit with fixed parameters

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence" (Sec. III.B, p. 10; Eq. 3-4)

**Internal evidence.** Fixed: n_STA and mu_STA at their 300 K values (n 2e21, mu about 25 cm^2/Vs), mu_STO = 1000 cm^2/Vs; free: n_2DEG, mu_2DEG, n_STO. The sign of the interfacial channel is set by hand. Only Rxy is fitted (Eq. 3), not rho_xx. No uncertainty or parameter correlations are given. Consistency checks: (a) mu_STA fixed at 25 cm^2/Vs at 2 K, but the same film has RRR about 2.9e3: constant n and the film's own rho(2 K) would give 1/(e n rho0) = 1/(1.6e-19 x 2e21 x 3.5e-8) = 9e4 cm^2/Vs, if the film carried the current; (b) the fitted channels' total sheet conductance: STA 9e-3 S + 2DEG 1.6e-2 S + STO (1e16 cm^-3, 1000 cm^2/Vs, if the whole 0.5 mm substrate conducted) 8e-2 S gives about 0.1 S against a measured sheet conductance of 32 S (rho0 = 3.5e-8 Ohm cm, t = 11.4 nm): the fitted parameter set cannot reproduce the longitudinal resistance by a factor of about 300.

**Literature.** The model and its three-parameter reduction are taken from [28]/[37] (C-001, SI), whose authors write 'the multicarrier analysis only gives a semi-qualitative understanding ... the estimated error in the stated numbers is likely large' and who fitted one film at 2 K. The present paper omits that caveat.

**Alternatives.** A different parameter set or a two-electron-band model could fit Rxy equally.

**Standard practice.** Hall card item 4 and model-fitting items 2, 6, 7 (P-27, P-48, P-52, P-53): longitudinal and Hall data together; free/constrained parameters; uncertainties; sensitivity to fixed values.

**Strongest reading.** The three-carrier model reproduces Rxy shape. Uniqueness and physical meaning of the parameters are not shown, and the parameter set does not reproduce the measured conductance.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B (fixed parameters), Table S1, Fig. 3c; C-001
- **Would settle it:** Joint fit of rho_xx and rho_xy with free mu_STA and uncertainties; sensitivity to the fixed values.

### E-06: Interfacial mobility of about 3000 cm2/Vs

**Claim (verbatim).** "reaching a maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film" (Sec. III.B, p. 10; Fig. 6c)

**Internal evidence.** The value is a fit output (Fig. 6c) for 11.4 and 32.5 nm, equal to 3050 and 2900 cm^2/Vs at 2 K. It depends on E-05's fixed values. Independent estimate from the paper's own measurements for the 11.4 nm film at 2 K: R_xy(9 T) about 7.5 Ohm (Fig. 6a); R_xx(0) = rho0/t = 3.5e-8/1.14e-6 = 0.031 Ohm; MR 1200% gives R_xx(9 T) = 0.40 Ohm; R_xy/R_xx = 18, so an effective Hall mobility of 18/9 T = 2e4 cm^2/Vs. The fitted 2DEG mobility is a factor of 7 below that, and the film-plus-substrate system as a whole is of higher mobility than 3000. Prior art: [28]/[37] (C-001) already fitted mu_2DEG about 3700 cm^2/Vs with the same model and assumptions in an STA/STO film; [29] (C-006) reports 430 cm^2/Vs maximum in STA/KTO.

**Literature.** C-001: 3700 cm^2/Vs, one film, 'semi-qualitative'. C-006: 430 cm^2/Vs for STA/KTO (abstract). The value is thus not independently new; it is the model's output given its constraints.

**Alternatives.** The mobility value is determined by the fixed inputs (E-05); high-mobility carriers may reside in the substrate or the film; the 'interfacial' label is a model assumption (E-07).

**Standard practice.** Tier 3: an ultra-high interface mobility needs the channel separated, e.g. by gating, by a bare-substrate control or by a mobility spectrum, with uncertainties (P-16, P-27, P-52).

**Strongest reading.** The 2 K data indicate that some carriers are of mobility about 1e4 cm^2/Vs or higher (Hall angle 18 at 9 T); 3000 cm^2/Vs for an interfacial hole-like channel is an output of one constrained model.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-05, E-07
- **Basis:** paper: Fig. 6a, 6c, Fig. 3, Table S1; C-001; C-006
- **Would settle it:** Joint rho_xx and rho_xy fit, bare-substrate control, gated mobility.

### E-07: A hole-like interfacial 2DEG

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG)" (Abstract; Sec. III.B)

**Internal evidence.** Existence of a distinct channel: a nonlinear Rxy (E-04). Its being hole-like: assumed (sign factor +1 chosen). Its being interfacial and two-dimensional: assumed. No gate dependence, no thickness-independent sheet density (n_2DEG is 0.3e14 at 2 K for both 11.4 and 32.5 nm in Fig. 6d but varies by a factor 3-4 with T), no in-plane versus perpendicular field test, no quantum oscillations. No bare-substrate control separates it from the oxygen-reduced STO (reduced at 750 C in 3e-5 torr).

**Literature.** [28]/[37] (C-001) used the same assignment with the justification that bulk STO gives electron-like Hall, 'despite no physical hole-like pockets'. The paper cites [28] for formation of a 2DEG by charge transfer into STO, which in [28] consists of electrons accumulated in STO; a hole-like interfacial channel is not what that source predicts.

**Alternatives.** (i) Two electron channels (STO substrate and STA) of differing mobility; (ii) multiband STA; (iii) STO conduction layer of several nm (C-001 assumes 5 nm) rather than a 2D gas.

**Standard practice.** Tier 3: a new interfacial carrier type needs more than a fit assumption (P-6, P-17, P-35, P-36).

**Strongest reading.** The data need more than one channel; they do not show that one is a hole-like, interfacial, two-dimensional gas.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04, E-05
- **Basis:** paper: Fig. 6, Sec. III.B (sign chosen); C-001
- **Would settle it:** Gate-tuned Hall, bare-substrate control, in-plane versus perpendicular field.

### E-08: STO substrate carrier density 1e16

**Claim (verbatim).** "The fitting yields an estimated substrate carrier concentration of nSTO ≈ 1016 cm−3 , which matches with values reported for oxygen-deficient STO in prior literature (1016 − 1020 cm−3 ) [28, 63, 64]." (Sec. III.B, p. 10)

**Internal evidence.** n_STO is given as a text value only, 1e16 cm^-3, with mu_STO fixed at 1000 cm^2/Vs. The literature range quoted (1e16-1e20 cm^-3) spans four decades, so agreement is weak evidence. [28]/[37] fitted the same 1e16 cm^-3. No bare STO sample taken through the same cycle is shown. A conducting substrate is plausible (STO reduces at 750 C in 3e-5 torr) but its density is not measured.

**Literature.** C-001 reports about 1e16 cm^-3 also, a value set by the same fit with the same fixed mobility.

**Alternatives.** Not applicable.

**Standard practice.** P-36: bare substrate through the same heating.

**Strongest reading.** A fit output of 1e16 cm^-3 is within a very wide literature range; nothing independent fixes it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. III.B; C-001
- **Would settle it:** Bare STO substrate through the growth cycle.

### E-09: n_2DEG nearly temperature independent

**Claim (verbatim).** "In the 2–20 K range, n2DEG remains nearly temperature-independent, showing only a slight decrease with cooling as expected for a metallic channel." (Sec. III.B, p. 10; Fig. 6d)

**Internal evidence.** Fig. 6d: for the 11.4 nm film n_2DEG is 0.32e14 at 2 K, 0.42e14 at 5 K, 0.52e14 at 7 K, 0.78e14 at 10 K, 1.02e14 at 12 K, 0.58e14 at 15 K and 0.96e14 cm^-2 at 20 K; for 32.5 nm it goes from 0.25e14 (2 K) to 1.14e14 (20 K). This is a factor of 3-4, not 'nearly temperature-independent', and for 11.4 nm it is non-monotonic. The text and caption ('exhibiting characteristic metallic behavior') do not match the figure.

**Literature.** None used.

**Alternatives.** Not applicable.

**Standard practice.** P-22.

**Strongest reading.** n_2DEG rises by a factor 3-4 between 2 and 20 K in the fits shown.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: Fig. 6d

### E-10: Mobility consistent with earlier STA reports

**Claim (verbatim).** "This high mobility is consistent with previous reports on epitaxial STA thin films and is comparable to values observed in other 5d TMOs [29, 65]." (Sec. III.B, p. 10)

**Internal evidence.** Comparisons are with [29] and [65]. [29] (C-006, abstract) reports a highest mobility of 430 cm^2/Vs for STA/KTO heterostructures, seven times below 3000. [28] (C-001), not cited here, reports 3700. [65] (Fujioka) was not opened.

**Literature.** C-006, C-001.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Consistent with [28]; seven times higher than the STA/KTO value in [29].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** C-006; C-001

### E-11: Mobility an order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]" (Sec. III.B, p. 10; Sec. IV)

**Internal evidence.** The paper compares mu_2DEG = 3000 cm^2/Vs with LAO/STO mobility, citing [14, 30, 31]. The abstract of [31] (Ohtomo and Hwang, C-004, opened at nature.com) says the electron-doped interface is conducting with 'extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1'. The cited source thus reports a mobility higher, not ten times lower. (A later correction (2006) exists for [31]; its content was not read.)

**Literature.** C-004: mobility exceeding 10,000 cm^2/Vs for the electron-doped LAO/STO interface (abstract).

**Alternatives.** Typical LAO/STO mobility in later work is lower than the 10,000 of [31], which was linked to oxygen vacancies; this is recollection and not used.

**Standard practice.** A comparison needs same-temperature, same-definition values for LAO/STO from the cited source (P-19).

**Strongest reading.** The cited source does not support 'an order of magnitude higher'; it reports a larger value than 3000.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** C-004
- **Would settle it:** Same-condition LAO/STO benchmark from the literature.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-05, E-06, E-07
- Registry changes made in this phase: none
