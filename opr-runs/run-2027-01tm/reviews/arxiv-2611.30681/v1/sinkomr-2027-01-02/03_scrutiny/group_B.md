# Phase 3: Group B, resistivity

### B-01: Metallic R(T) of the sample

**Check.** Fig. 2(a) shows rho falling monotonically from about 331 to 0.2 uOhm cm (RRR 1614 as printed; 331/0.2 = 1655, consistent within the rounding of 0.2). This is a statement about the measured sample; where the current flows is judged in E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The measured sample is metallic from 300 K to 2 K.

### B-02: RRR as a film-quality measure

**Claim (verbatim).** "The observed high RRR indicates the excellent metallicity and high crystallinity of the film." (Sec. III.2, p. 3)

**Internal evidence.** rho(2 K) = 0.2 uOhm cm, RRR about 1600, film 19 nm. Sheet resistance at 2 K: 0.2e-8 Ohm m / 19e-9 m = 0.105 Ohm per square (calculation). A 2 K resistivity this low is below that of copper at room temperature by a factor of about 8.

**Literature.** Ref. [57], which the paper cites only for c, found RRR near 10,000 for SrTaO3 on SrTiO3 but a nearly temperature-independent resistivity near 1e-4 Ohm cm for identical films on insulating GdScO3, and concluded that the SrTiO3 side conducts in parallel [C-001]. SrTaO3 on insulating LSAT, grown in vacuum near 1e-7 Torr, has resistivity of order 1e-3 Ohm cm and mobility below 1 cm2/Vs [C-002].

**Alternatives.** Conduction through SrTiO3 reduced during growth at 1e-7 mbar and 620 C [C-003], or through an interfacial electron gas [C-001, C-009]. Nothing in the paper excludes either.

**Standard practice.** A bare substrate given the same heat treatment, a film on an insulating substrate, or a thickness series (P-22). None is reported.

**Strongest reading.** The film-plus-substrate sample has a large RRR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.1, Fig. 2(a); C-001; C-002; C-003
- **Would settle it:** R(T) of the same film on LSAT or GdScO3, and of a bare SrTiO3 substrate after the same growth sequence.
- **Summary:** High RRR is expected from the SrTiO3 side and does not measure film crystallinity.

### B-03: Power-law fit

**Claim (verbatim).** "The fitting yields A = 1.25 × 10−5 µΩ · cm · K−3 and an exponent n ∼ 3" (Sec. III.2, p. 3)

**Internal evidence.** With rho0 = 0.2 uOhm cm and the quoted A with n = 3: 50 K gives 0.2 + 1.25e-5 x 50^3 = 1.76 uOhm cm, against 2.8 read from Fig. 2(b); 20 K gives 0.30 against about 0.52. At 245 K it gives 184 uOhm cm. No uncertainty or fit range below 245 K beyond 'T < 245 K' is given. A fit over 2-245 K on a linear scale is dominated by the high-temperature points, as the red curve in Fig. 2(a) cannot show the low-temperature misfit.

**Literature.** Not needed.

**Alternatives.** A combination of T^2 and higher powers, or a T-dependent exponent, fits such data differently; Arafath et al. fit SrTaO3/SrTiO3 with T^2 plus T^3 terms [C-009].

**Standard practice.** Residuals or a log-log plot of rho - rho0.

**Strongest reading.** An approximately cubic law describes the curve at intermediate temperatures; it does not describe it at 20-50 K with these parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a, b)
- **Would settle it:** A log-log plot of rho - rho0 against T with the fitted curve.
- **Summary:** Quoted parameters underestimate the measured resistivity at 20-50 K by about 40%.

### B-04: Scattering mechanism

**Claim (verbatim).** "suggesting that the ρxx (T, 0) is governed by interband electron–phonon scattering in this temperature regime." (Sec. III.2, p. 3)

**Internal evidence.** Only the exponent is offered. Linear behaviour above 245 K is judged from a 55 K window.

**Literature.** The comparison materials are not checked here.

**Alternatives.** If current flows in SrTiO3, whose mobility has a strong power-law temperature dependence, the exponent reflects SrTiO3 [C-003 compares such R(T) curves with doped SrTiO3].

**Standard practice.** A mechanism needs more than an exponent (phonon calculation, thickness or doping dependence).

**Strongest reading.** The sample's resistivity follows roughly a T^3 law over part of the range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.2; C-003
- **Would settle it:** Identify the conducting layer first, then compare with calculated electron-phonon scattering.
- **Summary:** An exponent near 3 does not identify interband phonon scattering in the film.

### B-05: Re-entrant metallicity

**Claim (verbatim).** "the metallic character reemerges (dρxx /dT > 0)" (Sec. III.2, p. 3; Abstract; Fig. 2(b, c))

**Internal evidence.** At 5 and 7 T, rho(T) has a maximum near 6-7 K and d rho/dT > 0 below it (Fig. 2(b, c)). At 3 T the curve only flattens, so 'above 3 T' holds. The effect is clear in the sample.

**Literature.** Ref. [57] finds large low-temperature MR for SrTaO3 on SrTiO3 and almost none for SrVO3, which does not transfer charge to the substrate [C-001].

**Alternatives.** The same behaviour would arise in high-mobility SrTiO3; the abstract attributes it to 'the film', and nothing separates film from substrate.

**Standard practice.** P-22 controls.

**Strongest reading.** The SrTaO3/SrTiO3 sample shows field-induced upturn and re-entrance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b, c); C-001
- **Would settle it:** The same R(T,B) measurement on a film on an insulating substrate.
- **Summary:** Re-entrance is measured, but its assignment to the film is not established.

### B-06: Simulation of re-entrance

**Claim (verbatim).** "The simulated curves capture the reentrant characteristics observed in the experimental data" (Sec. III.2, p. 4; Fig. 2(d))

**Internal evidence.** The simulation takes m(T) from power-law fits of the same magnetoresistance data and puts it into Eq. (2); alpha is not given. At 7 T it peaks at 8 K with about 5.1 uOhm cm and falls to about 3.3 at 20 K; the data peak near 6-7 K at about 4.9. The agreement therefore re-expresses the data. Eq. (1), introduced as 'the semiclassical two-band model', is a Kohler-type scaling form, not Eqs. (4)-(6). The text cites Figs. 2(e) and 2(f) for what are panels (d) and (e).

**Literature.** Wang et al. describe turn-on behaviour with this kind of scaling form [C-008].

**Alternatives.** Any parametrisation fed with the measured MR would reproduce the maximum.

**Standard practice.** State alpha, and test against data not used to set the parameters.

**Strongest reading.** A scaling form with temperature-dependent exponent re-creates a maximum in rho(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 2(d, e); C-008
- **Would settle it:** Give alpha and show the simulation with parameters fixed independently of the MR curves.
- **Summary:** The maximum is reproduced only by feeding in m(T) fitted to the same data.

### B-07: Fermi-surface reconstruction

**Claim (verbatim).** "the observed reentrant behavior may originate from a Fermi-surface reconstruction at low temperatures under the application of magnetic fields" (Sec. III.2, p. 4)

**Internal evidence.** The argument is that Eq. (2) with constant m gives no maximum. A changing exponent says that the field dependence changes with temperature; it does not say the Fermi surface does. The cited imbalance is n_e/n_h = 1.016 at 2 K, a difference only slightly larger than the combined error bars of Fig. 4(d) (about 0.014e21 on each density).

**Literature.** For WTe2, turn-on behaviour is explained by Kohler-type scaling without any change of electronic structure [C-008].

**Alternatives.** Temperature-dependent mobilities in several parallel channels (film, interface, substrate) change the effective exponent without any reconstruction.

**Standard practice.** Quantum oscillations or spectroscopy under the relevant conditions.

**Strongest reading.** The field exponent of the MR varies with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), Fig. 4(d, f); C-008
- **Would settle it:** Quantum-oscillation frequencies against temperature and field, or a multichannel fit with fixed carrier densities that fails to reproduce the maximum.
- **Summary:** A varying fit exponent is no evidence of Fermi-surface reconstruction.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
