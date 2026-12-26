# Group D

### D-01: LS plateau

**Check.** Three points between sigma_xx = 331 and 350 S/cm (Fig. 2d): sigma_xy = 3.09, 3.02, 2.99 S/cm. They are nearly constant, but over a 5.7% span.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** A wider sigma_xx range from samples of varying disorder.
- **Summary:** Near-constancy holds only over a 6% range of conductivity.

### D-02: Intrinsic origin

**Claim (verbatim).** "This behavior strongly suggests an intrinsic origin of the AHE in LS" (Sec. 2, p.7)

**Internal evidence.** The plateau is three points over 5.7% in sigma_xx. Fitted exponent ln(2.99/3.09)/ln(350/331) = -0.6. With an assumed 5% error on rho_AHE the exponent uncertainty is about sqrt(2) x 0.05/0.056 = ±1.3, so exponents 0 and 1 are not separated. Temperature is the tuning variable, so the magnetisation also changes. Above 20 K sigma_xy collapses with M.

**Literature.** C-001 places the scattering-independent plateau at sigma_xx about 1e4 to 1e6 S/cm; below 1e4 it describes sigma_xy proportional to sigma_xx^1.6-1.8. These films are at 330 to 830 S/cm. C-002 argues intrinsic for a similar film with the same kind of temperature scaling, so the mechanism is plausible, as do calculations (C-004), which are not at measured fillings. The paper's hedge ("strongly suggests") does not carry to the abstract's "establish".

**Alternatives.** Hopping or incoherent transport scaling, skew scattering, or M(T) effects are not excluded (rho_xx rises on cooling in all films).

**Standard practice.** Vary disorder at fixed low temperature over a decade in sigma_xx, or compare with a calculated Berry-curvature value at the measured doping (P-16).

**Strongest reading.** The low-temperature data do not rule out an intrinsic contribution.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** sigma_xy versus sigma_xx at fixed low temperature over a wide disorder range.
- **Summary:** Three points over 6% of conductivity cannot identify the mechanism.

### D-03: R-SL replicates LS

**Claim (verbatim).** "the σxyAHE versus σxx plot for R-SL exhibits a clear plateau in the low-temperature regime, perfectly replicating the intrinsic scaling behavior observed in the LS heterostructure" (Sec. 2, p.9)

**Internal evidence.** Shaded points of Fig. 4g go from (563, 0.540) to (586, 0.490): sigma_xy falls 9% while sigma_xx rises 4%, a local exponent of about -2.4, against -0.6 for LS. With 5% errors on rho_AHE the R-SL exponent is uncertain by about ±1.8, so the points neither establish nor exclude a plateau. The R-SL value is also about six times smaller (0.54 versus 3.0 S/cm).

**Literature.** Same regime argument as D-02 (C-001).

**Alternatives.** The drop may be M(T) with no plateau at all.

**Standard practice.** As D-02.

**Strongest reading.** R-SL sigma_xy levels off qualitatively at the lowest temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, Fig. 2d
- **Would settle it:** Errors on the points and a scaling over a wider range.
- **Summary:** Points over a 4% range cannot show that R-SL replicates the LS scaling.

### D-04: Conductivity inputs

**Claim (verbatim).** "The conductivities used in the scaling analysis were calculated as σxyAHE = ρxyAHE/[(ρxyAHE)2+ (ρxx0)2] and σxx= ρxx0/[(ρxyAHE)2+ (ρxx0)2], where ρxx0 is the longitudinal resistivity at zero magnetic field." (Methods, p.13)

**Internal evidence.** The formulas are standard. Applying them to Fig. 4i does not reproduce the plotted abscissae for two films. LS: 4i spans 3.09 to 1.95 mOhm cm, i.e. sigma_xx = 324 to 513 S/cm, but Fig. 2d LS points reach 573 (rho 1.75). R-LS: 4i gives 404 to 826 S/cm, but Fig. 4g R-LS points span about 360 to 745. SL and R-SL agree within reading error (about 2%). The mismatch is clearest away from the low-temperature LS plateau (Sec. 2, p.7), and the on/off pattern (Figs. 2a-c, 4c,f,h) does not use it, so a corrected figure would leave the conclusions as they are.

**Literature.** None needed.

**Alternatives.** Separate cooldowns or devices could differ; none is mentioned. Which figure is wrong cannot be told.

**Standard practice.** One rho_xx(T) data set behind all panels (P-12).

**Strongest reading.** The SL and R-SL panels are mutually consistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 4g, Fig. 4i
- **Would settle it:** Tabulated rho_xx(T) used for Figs. 2d and 4g, with device identities.
- **Summary:** Fig. 4i does not give the sigma_xx plotted for LS and R-LS.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
