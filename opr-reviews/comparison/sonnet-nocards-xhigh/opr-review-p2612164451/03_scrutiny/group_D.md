# Phase 3: Scrutiny, group D: Hall effect and the interfacial 2DEG

Re-read for this group: Sec. III.B (pp. 8-10), Fig. 6, Fig. S9, Eqs. 3-4. The sum rule, Hall-angle and sheet-density arguments rest on numbers read from Figs. 3(c), 4(a), 6(a), S9 and are recomputed in 07_verification.md.

### D-01: STA on STO generates a high-mobility 2DEG by interfacial charge transfer [28]

**Claim (verbatim).** "Remarkably, depositing STA on STO generates a high-mobility two-dimensional electron gas (2DEG) at the STA/STO interface via interfacial charge transfer [28]." (Introduction, p. 2)

**Internal evidence.** Asserted as established in the Introduction; the paper's own Hall analysis (Fig. 6) is later offered as the evidence for the same 2DEG.

**Literature.** [28] argues from band alignment (the 'oxygen continuum boundary condition') that an ohmic SrTaO3/SrTiO3 interface forms and that 'in the case of SrTaO3 a 2DEG should form, which will conduct in parallel with the SrTaO3'; its own three-channel fit assigns a 2DEG with n about 1.5e13 cm-2 and mobility about 3700 cm2/Vs, but states the analysis is 'semi-qualitative', the 'estimated error ... is likely large', and 'the single-slab-interpretation is not valid' [C-001]. The cited work supports an interfacial channel as a model, not as a demonstrated, high-mobility 2DEG.

**Alternatives.** Conduction by oxygen-deficient STO produced by the growth, with no distinct 2DEG (D-08).

**Standard practice.** Demonstration of a 2DEG normally uses a confinement test (angle dependence, quantum oscillations, gating) rather than a decomposition of a Hall curve (P-12).

**Strongest reading.** [28] proposes and semi-quantitatively fits an interfacial 2DEG at STA/STO; it is not an independent demonstration.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** An independent measurement of the interface channel (gating, angle-dependent MR or Shubnikov-de Haas).

### D-02: Linear Hall at high T shows electron-type, single-species transport

**Check.** Fig. 6(b) and Fig. S9(a) show linear Rxy with a negative slope; electron-like dominance is established. A linear Hall response does not prove 'a single carrier species': carriers of the same sign with different mobilities, or a weak second channel, also give an almost linear Rxy; the claim goes beyond what the slope shows.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### D-03: n about 2e21 cm-3 'consistent' with earlier values and with the 5d1 limit

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3 , which is expected for the 5d1 electronic configuration (one free electron per unit cell) of bulk STA [28, 29]." (Sec. III.B, p. 8; Fig. S9(c))

**Internal evidence.** n_theory = 1/a^3 with a = 4.007 A gives 1.554e22 cm-3 (recomputed), so 2.0-2.4e21 is 13-15 % of it for the 11.4 nm film and 0.7e21 (4.5 %) for the 32.5 nm film: a factor of 7 to 22 below the limit, not 'reasonable agreement'. The two films differ by a factor of three in n, although grown alike, and n times thickness is 2.3-2.7e15 cm-2 for both, i.e. independent of thickness (a bulk conductor would give the same n). The 10.7 % Ta4+ content from XPS (A-09) would give 1.7e21 cm-3, close to the measured n, so the film is not a 5d1 metal with one electron per cell.

**Literature.** [28] fixes n_STA at 1.7e22 cm-3 in its fit and gives a 2DEG of n about 1.5e13 cm-2 [C-001], which is not the same as 2e21 cm-3; [29] studies STA on KTO [C-011] and carries no value that matches STA on STO. Neither supports 'consistent' without qualification.

**Alternatives.** A partially oxidized film (about 10 % Ta4+) with a lower electron count; a thickness-independent sheet channel (substrate or interface).

**Standard practice.** A Hall density is compared with the counting limit and with the Ta4+ content from XPS (P-16).

**Strongest reading.** The measured Hall density is 2e21 cm-3 (11.4 nm) and 0.7e21 cm-3 (32.5 nm), about one eighth and one twentieth of the 5d1 limit, and close to the Ta4+ content from XPS.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c), Fig. 2(d); C-001
- **Would settle it:** Report n for every film and compare with Ta4+ from XPS; explain the thickness independence of n t.

### D-04: High-temperature conduction is overwhelmingly through bulk STA

**Claim (verbatim).** "we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction … channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime." (Sec. III.B, pp. 8-9)

**Internal evidence.** At 300 K the film's sheet conductance is about 1.1e-2 S (11.4 nm at 1.05e-4 ohm cm), and a 2DEG of about 1e14 cm-2 with a few tens of cm2/Vs at 300 K would carry under ten percent (about 5e-4 S), so a film-dominated conductance at 300 K is plausible. The paper's own Fig. S9(c) weakens it for 100-200 K: the sheet density n t is 2.3-2.7e15 cm-2 for both the 11.4 and the 32.5 nm film at all temperatures from 100 to 300 K, i.e. independent of thickness, whereas a bulk conductor of fixed volume density would give a sheet density proportional to thickness. The fixed-parameter fit then uses these room-temperature values at 2-20 K (D-07).

**Literature.** [28] reports a nonlinear Hall effect at low temperature and concludes that 'the entire interfacial' SrTaO3/SrTiO3 system, not a single slab, must be considered [C-001].

**Alternatives.** A thickness-independent electron source near the interface (oxygen vacancies in the film's first layers or the substrate); a film whose Ta4+ content differs from film to film.

**Standard practice.** Bulk-film conduction is normally checked by showing that n scales with a fixed volume density and sheet resistance scales with 1/thickness (P-19).

**Strongest reading.** At 300 K the film carries most of the current; the identification of this channel as bulk STA of fixed density is not shown, because n t does not scale with thickness.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c) (n t constant); paper: Fig. 3(d)
- **Would settle it:** Hall data for the whole thickness series at 300 K, plotted as sheet density against thickness.

### D-05: Rxy(B) is nonlinear at low temperature

**Check.** Fig. 6(a) shows Rxy(B) at 2-20 K that is clearly nonlinear: the slope is smaller near zero field (about 0.4 ohm/T at 2 K) and larger at high field (about 0.8 ohm/T), and the curves become close to linear above about 6 T. Only the 11.4 nm film is shown at low temperature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Nonlinear Hall is 'clear evidence' for coexisting holes and electrons

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Sec. III.B, p. 9; Fig. 6(a))

**Internal evidence.** For classical parallel conduction by carriers of the same sign the magnitude of the Hall slope falls as the field rises (a consequence of the Cauchy-Schwarz inequality), so a Hall curve whose slope grows with field, as in Fig. 6(a), requires carriers of both signs in that picture; the paper's observation is then consistent with a hole-like contribution, as [14] also describes concave Hall curves for electron-plus-hole conduction [C-012]. The inference is not unique, and it is a weak one: the number of polynomial features (a single concave curve) cannot determine four or more parameters [C-004]. The size, sign and mobility of the hole-like channel are set by the assumption s = +1 for one channel and not by the data.

**Literature.** [61] states that with unknown densities and mobilities 'four free fitting parameters are required, and Rxx(B) and Rxy(B) must collectively exhibit four or more polynomial features' to constrain them [C-004]. [28] makes the same assignment and calls it semi-qualitative [C-001]. Reduced STO, a known electron conductor, gives electron-only nonlinearity of the opposite curvature.

**Alternatives.** Magnetic-field dependence of mobility or density in one band; current redistribution across a film and a high-mobility substrate channel at a large Hall angle (about 20 at 9 T here); inhomogeneity or contact geometry in a sample with a MR of 1200 %; a Dirac-like band as in [14]. The paper tests none of these.

**Standard practice.** Identifying a hole-like channel normally uses a fit to Rxx and Rxy together, a bound on parameters, and a second probe (P-12, P-26).

**Strongest reading.** Rxy(B) is superlinear, which in a classical parallel-conduction picture implies a carrier of opposite sign; a hole-like channel is a plausible reading, not clear evidence.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-004; C-012
- **Would settle it:** A joint fit of Rxx(B) and Rxy(B) with parameter uncertainties, and an independent probe such as gating or a second film on an insulating substrate.

### D-07: Fixing n_STA, mu_STA and mu_STO gives a 'unique and physically meaningful' fit

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence. Specifically, nSTA and µSTA were fixed to the values extracted from our room-temperature Hall measurements" (Sec. III.B, p. 10; Eqs. 3-4; Fig. 6(a))

**Internal evidence.** (1) The paper's own Fig. S9(b) shows the mobility of the same film rising from about 25 cm2/Vs at 300 K to about 740 cm2/Vs at 100 K, and in Fig. 3(c) the resistivity falls a further factor of about 10 below 100 K, so the mobility of the STA channel at 2-20 K is not its room-temperature value. (2) Sum rule: with n_STA = 2e21 cm-3, mu_STA = 25 and t = 11.4 nm, the STA channel carries 9e-3 S; the fitted 2DEG (n about 0.3-1.0e14 cm-2, mu 1000-3000) carries 1.6e-2 to 3.0e-2 S, and the STO channel (1e16 cm-3, 1000 cm2/Vs) a negligible amount. The model's total, 0.025-0.04 S, is 900-1400 times smaller than the 35.6 S implied by rho(2 K) = 3.2e-8 ohm cm for the same film, so the model does not represent the sample's conductance. (3) Hall angle: Rxy(9 T, 2 K) = 7.5 ohm (Fig. 6a) against Rxx(9 T) = 0.0281 ohm x 13.3 = 0.37 ohm (Figs. 3c, 4a) gives rho_xy/rho_xx = 20; because rho_xy/rho_xx = sigma_xy/sigma_xx is a conductance-weighted mean of mu_i B, a channel with mu of at least 2e4 cm2/Vs must exist, seven times above the largest mobility in the fit (3000). (4) Only Rxy is fitted, with three free parameters (n_2DEG, mu_2DEG, n_STO) on a single curve, and no parameter uncertainty, residual or alternative fit is reported.

**Literature.** [61] fits Rxx(B) and Rxy(B) together and gives uncertainties, and warns that parameters are unique only with four or more features [C-004]. [28], from which this fit is taken, uses the same three-channel scheme but calls its numbers 'semi-qualitative', 'order-of-magnitude' with a likely large error, and fits only below 30 K [C-001]. Reduced STO, the substrate channel, has mobility up to 22 000 cm2/Vs and n of 1e15-1e20 cm-3 [C-009], so mu_STO = 1000 cm2/Vs is not 'established'.

**Alternatives.** An STO or interface channel with mobility above 2e4 cm2/Vs and carrying most of the current (the Hall angle and the sum rule both require one); a different channel count; the sign assignment s = +1 for the 2DEG is imposed.

**Standard practice.** A constrained multi-carrier fit must be checked against the same sample's zero-field conductance and MR (P-27) and be accompanied by uncertainties (P-26); the paper does neither.

**Strongest reading.** A three-channel curve with three parameters fixed from room temperature can be drawn through one Rxy(B) trace; it is neither unique nor consistent with the measured conductance or Hall angle of the same film.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S9(b); Fig. 3(c); Fig. 4(a); Fig. 6(a); C-004; C-001; C-009
- **Would settle it:** Fit Rxx(B) and Rxy(B) simultaneously with free parameters and report uncertainties and the conductance sum rule.

### D-08: Hole-like interfacial 2DEG with mobility about 3000 cm2/Vs in parallel with STA and STO

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1 , conducting in parallel with the electron-like STA bulk and oxygen-deficient STO substrate." (Abstract; Sec. III.B, p. 9-10; Conclusions; Fig. 6)

**Internal evidence.** The 2DEG is not observed but inferred from a three-channel fit whose constraint is invalid (D-07). Its two-dimensional nature is not tested (no angle dependence, no confinement test); the Hall data give n t thickness-independent at 100-300 K and a sheet density of 1e14 cm-2 at 2-20 K, which is about 0.15 electrons per unit-cell area (a2 = 1.5e-15 cm2), the same order as the 0.35 electrons per a2 (about 2e14 cm-2) that ARPES finds for the 2DEG at the bare STO surface [C-013], so the same channel could be reduced STO. n_2DEG varies by a factor of three to four in 2-20 K (D-10) and its holes have no independent check. The hole sign is an input (s = +1), not an output.

**Literature.** [28] reports the same decomposition and cautions that it is semi-qualitative [C-001]. [64] reports a 2DEG at the bare STO surface of about 0.35 electrons per a2 (about 2e14 cm-2) from ARPES, a sheet density independent of bulk doping [C-013]: a channel of this density on reduced STO would need no STA interface at all.

**Alternatives.** Oxygen-deficient STO (surface 2DEG or doped layer) as the only high-mobility channel (the Hall angle requires mobility above 2e4 cm2/Vs, in the range of reduced STO [C-009]); superlinear Hall from MR-induced current redistribution; a bare annealed STO control is not shown.

**Standard practice.** A claimed 2DEG normally has angle or thickness dependence of the channel, gating or a quantum oscillation, plus a control sample (P-6, P-12).

**Strongest reading.** The data show a nonlinear Hall response of the film-plus-substrate system that fits a three-channel model; a hole-like interfacial 2DEG with mobility about 3000 cm2/Vs is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Fig. 6, Fig. S9(c), Fig. 3(c), Fig. 4(a); C-001; C-004; C-009; C-013
- **Would settle it:** A joint Rxx-Rxy fit with parameter bounds, a bare STO control treated like the films, and a second film on an insulating substrate; gated or angle-dependent transport on the STA/STO sample.

### D-09: Fit reproduces Hall data with high accuracy; n_STO about 1e16 matches literature

**Claim (verbatim).** "As shown in Fig. 6(a), Eq. 3 reproduces the experimental Hall data with high accuracy. The fitting yields an estimated substrate carrier concentration of nSTO ≈ 1016 cm−3 , which matches with values reported for oxygen-deficient STO in prior literature (1016 − 1020 cm−3 ) [28, 63, 64]." (Sec. III.B, p. 10; Fig. 6(a))

**Internal evidence.** The red fit curves lie on the data in Fig. 6(a), so the visual agreement is shown; with three free parameters on a smooth curve a close fit is expected and not diagnostic. No residuals or uncertainties are given. n_STO is not independent: it depends on the imposed mu_STO of 1000 cm2/Vs and on the other fixed values (D-07), and the volume density needs a substrate thickness that the paper does not state (the conversion from sheet to volume density is unspecified).

**Literature.** [63] covers 1e15 to mid-1e20 cm-3 for reduced and Nb-doped STO [C-009]. [64] reports a surface 2DEG sheet density of about 2e14 cm-2 and not a bulk density [C-013], so it does not support a volume-density range. [28] used the same order (1e16 cm-3).

**Alternatives.** The parameter is set by the assumption on mu_STO; with mu_STO = 20 000 cm2/Vs the same data would require a smaller n_STO.

**Standard practice.** A fitted density that is quoted as a result needs an uncertainty and a sensitivity to the fixed parameters (P-3, P-4).

**Strongest reading.** The fit curves follow the data; n_STO of about 1e16 cm-3 is inside the range of reduced STO but is conditioned on the fixed parameters.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-009; C-013
- **Would settle it:** Report parameter uncertainties and refit with mu_STO free.

### D-10: n_2DEG nearly temperature-independent in 2-20 K

**Check.** Fig. 6(d): for 11.4 nm n_2DEG is 0.32, 0.43, 0.53, 0.78, 1.02, 0.58 and 0.96 (x 1e14 cm-2) at 2, 5, 7, 10, 12, 15 and 20 K, a threefold change with a non-monotonic step between 12 and 15 K; for 32.5 nm it is 0.26 at 2 K and 1.14 at 20 K, a factor of 4.4. This is not 'nearly temperature-independent', and a density that grows with temperature is unusual for a degenerate channel; it indicates correlation between the fitted parameters.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High

### D-11: mu_2DEG reaches about 3000 cm2/Vs at 2 K

**Claim (verbatim).** "reaching a maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film." (Sec. III.B, p. 10; Fig. 6(c))

**Internal evidence.** Fig. 6(c) shows about 2900 for the 32.5 nm film and 3050 for the 11.4 nm film at 2 K, so the figure is read correctly. The value is the output of the constrained fit (D-07) and is coupled to n_2DEG (the product n mu fixes the channel's conductance); the paper gives no uncertainty, and n_2DEG changes by a factor of three over the same temperature range (D-10), so mu_2DEG is likewise poorly determined.

**Literature.** [61] and [28] both state the parameters of such fits are poorly constrained [C-004, C-001].

**Alternatives.** The mobility of the dominant channel is above 2e4 cm2/Vs by the Hall angle (D-07); the fitted 3000 may be an average, not a channel property.

**Standard practice.** A quoted mobility needs an uncertainty and a fit that reproduces Rxx as well (P-3, P-26).

**Strongest reading.** The 3000 cm2/Vs figure is what the constrained fit returns; it is not a determined property of an interface channel.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Fig. 6(c), (d); C-004; C-001
- **Would settle it:** Parameter uncertainties from a joint Rxx-Rxy fit with free mu_STA.

### D-12: mu_2DEG an order of magnitude above LAO/STO

**Claim (verbatim).** "similar to isostructural SrNbO3 , this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]." (Sec. III.B, p. 10; Conclusions)

**Internal evidence.** No LAO/STO mobility is quoted, and the LAO/STO value depends on density and temperature. Here the 3000 cm2/Vs value is itself unsupported (D-11).

**Literature.** [14] (opened) is about strained SrNbO3 on STO, with mobility up to 1e5 cm2/Vs, and does not report LAO/STO [C-012]. [30] (opened) reports STA on LSAT with mobility 0.2-0.5 cm2/Vs [C-002]. [31] (Ohtomo and Hwang) was not opened [C-017]. [28] states that 2DEGs in SrTiO3 reach 'mobilities, in excess of 100,000 cm2V-1s-1' [C-001], thirty times the quoted value, so 'an order of magnitude higher than conventional oxide 2DEGs' cannot be taken from the cited works.

**Alternatives.** Not applicable (a comparison claim).

**Standard practice.** A comparison of mobilities gives the compared values, their densities and temperatures.

**Strongest reading.** The paper's value is not above the 2DEG mobilities that the cited works report for STO-based systems.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-012; C-002
- **Would settle it:** List the compared LAO/STO values with density and temperature.

### D-13: Mobility consistent with earlier STA reports and other 5d TMOs [29, 65]

**Claim (verbatim).** "This high mobility is consistent with previous reports on epitaxial STA thin films and is comparable to values observed in other 5d TMOs [29, 65]." (Sec. III.B, p. 10)

**Internal evidence.** No values are given. The comparison is for the 2DEG mobility of 3000 cm2/Vs from D-11.

**Literature.** [29] (abstract opened) reports a highest mobility of 430 cm2/Vs for STA/KTO and coexisting 2D and 3D transport [C-011]: seven times lower and on another substrate. [65] (abstract opened) is a bulk CaIrO3 Dirac semimetal with mobility above 60 000 cm2/Vs [C-014], twenty times higher and a different kind of system. [30] (opened) finds 0.2-0.5 cm2/Vs for STA/LSAT [C-002]. [28] derived about 3700 cm2/Vs for a STA/STO 2DEG with the same three-channel method and calls it semi-qualitative [C-001], so agreement with [28] is not independent.

**Alternatives.** Not applicable.

**Standard practice.** Cited values should be those of the same material under the same regime.

**Strongest reading.** The paper's 3000 cm2/Vs is similar to the value [28] derived with the same method; the cited [29, 65] give 430 and above 60 000 cm2/Vs.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-014; C-002; C-001

## Group D summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07 blocks D-08 and D-11; D-08 and D-11 block F-01 and F-03; D-04 and D-07 are used in F-05
- Registry changes made in this phase: none
