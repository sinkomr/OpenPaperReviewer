# Group B: dc transport and Hall analysis

Values read from Figs. 2 and S3 at 300-400 dpi carry the reading uncertainty stated. Recomputations are written out with units.

### B-01: "semiconductor-like" resistivity

**Claim (verbatim).** "The electrical resistivity exhibits semiconductor-like behavior" (Abstract; Fig. 2(a))

**Internal evidence.** In zero field rho rises on cooling from 4.55 mOhm cm (300 K) to a maximum of 8.4 mOhm cm near 35 K (+-0.1 mOhm cm), a factor 1.85, and then falls to about 4.3 mOhm cm at 2 K (Fig. 2(a)). The text states this (p. 3-4: "decreases at lower temperatures") and reads it as a crossover from thermally activated to metallic transport. No activation analysis (ln rho against 1/T) and no gap value is given. A Drude term with a scattering rate of 260 cm^-1 and carriers of order 10^18-10^19 cm^-3 is present at 5 K (Fig. 5).

**Literature.** none needed.

**Alternatives.** A negative d rho/dT above 35 K is also what a semimetal with strongly temperature-dependent carrier density or a magnetic-scattering contribution gives; none of these is the narrow-gap semiconductor that "semiconductor-like" suggests to a reader.

**Standard practice.** Report both regimes, as the text does; the abstract states only one.

**Strongest reading.** Resistivity increases on cooling from 300 K to about 35 K (semiconductor-like) and decreases on further cooling (metallic-like), with no activated regime analysed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** ln rho against 1/T over 100-300 K and the low-temperature residual-resistivity analysis.
- **Summary:** True above about 35 K; below it the resistivity is metallic-like, as the text itself says.

### B-02: low-field MR maximum then decrease

**Check.** At 2-8 K both TMR and LMR rise to a maximum of about +9 to +14% near 1 T (+-0.3 T) and then decrease (Figs. 2(b), 2(c)). The field of the maximum matches the 0.8 T metamagnetic anomaly (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both curves rise to a maximum near 1 T and then fall.

### B-03: MR turns up above about 4 T

**Check.** At 2 K the TMR passes through a minimum of about -10% near 4 T (+-0.5 T) and rises to about -3% at 9 T; the 2 K LMR has its minimum of about +1.5% near 3 T (+-0.5 T) and rises to about +27% at 9 T (Fig. 2(b), 2(c)). The 2.5 K LMR passes a minimum of about -16% near 3 T and recovers to about -7% at 9 T; 3 K and 4 K LMR show only a weak rise (about 1-2 points) and the 4 K TMR plateau near -27% is flat above 3 T. The upturn is therefore a low-temperature feature (2 to about 3 K, close to T_N = 2.2 K), with the minimum at 3 to 4 T depending on the configuration; the paper's "approximately 4 T" is a round value. The 2 K and 2.5 K LMR curves differ by about 34 points at 9 T, with no intermediate temperature measured (Q-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Upturn seen at 2 K (and weaker at 2.5-3 K); minimum at 3-4 T.

### B-04: WAL attribution of the low-field cusp

**Claim (verbatim).** "The low-ﬁeld magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization eﬀect (WAL)." (p. 4; Fig. S2)

**Internal evidence.** Fig. S2 shows the HLN fit of Delta sigma_xx(B) at 2, 4, 8 and 15 K with four field points each (0.1, 0.2, 0.3, 0.4 T, plus the origin), two free parameters per curve (alpha and L_phi). A two-parameter fit to four smooth, monotonic points is almost always achievable and does not discriminate mechanisms. The values: Delta sigma(0.4 T, 2 K) about -600 S/m (+-30), L_phi about 100 nm (2 K) falling to about 47 nm (15 K) (inset, +-5 nm). The formula as printed (Eq. S1) gives a positive Delta sigma for positive alpha; to reproduce the plotted -600 S/m at 0.4 T with L_phi = 100 nm I compute alpha = -3.4 x 10^7 m^-1 (2 K) and -1.1 x 10^7 m^-1 (15 K, L_phi = 47 nm), from e^2/(2 pi^2 hbar) = 1.23 x 10^-5 S and the bracket 1.42 (2 K) or 0.42 (15 K). The text gives "order of 10^6", with no unit and positive sign. For WAL in the HLN scheme the prefactor is negative (about -1/2 per channel in two dimensions), and here it varies by a factor of three between 2 and 15 K. The fitted region contains the field scale of the metamagnetic anomaly (0.8 T) and the low-field MR peak (about 1 T), and the sample is magnetically ordered at 2 K.

**Literature.** HLN is a two-dimensional weak-localization theory [C-009, record only]; applying it to a bulk crystal needs a justification that is not given. The sentence "similar to that reported in several rare-earth HHs" has no reference; refs [6, 29] appear only in the SI.

**Alternatives.** Field-dependent magnetic scattering near the metamagnetic transition (the MR peak sits at the same field); classical orbital MR of mobile carriers; the changing magnetic state of the AFM below 3 T. None is excluded.

**Standard practice.** A WAL assignment normally needs fits over a field range beyond the cusp with parameter uncertainties, temperature and angle dependence, and a check that the cusp is absent when a magnetic origin is excluded (P-27).

**Strongest reading.** The low-field magnetoconductivity can be fitted with an HLN expression; that a weak-antilocalization effect causes it is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, Eq. S1, p. 13; Fig. 1(c) inset, Fig. 2(b)
- **Would settle it:** HLN fits over a wider field window with parameter errors, and the angular and temperature dependence of the cusp, or comparison with a non-magnetic analogue crystal.
- **Summary:** Two-parameter fit to four points; coincides with the metamagnetic field; alpha's sign, size and unit are inconsistent with the printed formula.

### B-05: chiral anomaly unlikely

**Check.** Chiral-anomaly negative MR is specific to B parallel to I and is expected to be weaker or absent for B perpendicular to I. Here the 4-30 K TMR reaches -25 to -28% at 9 T and the LMR only -11 to -15% (Fig. 2(b), 2(c), +-2%), so negative MR is present, and larger, for B perpendicular to I. "Comparable magnitude" is loose (a factor of about 2), but the argument against a chiral-anomaly origin follows from the sign and size in the perpendicular geometry. No angular dependence between B and I is shown for the LMR geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Negative MR for B perpendicular to I argues against a chiral-anomaly origin; the wording "comparable" is loose.

### B-06: the upturn above 4 T is "somewhat unexpected"

**Claim (verbatim).** "the high-ﬁeld upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized." (p. 5)

**Internal evidence.** The statement is asserted, not tested. Once spin-disorder scattering saturates in the polarized state, only the orbital magnetoresistance of the multiband carriers remains, and that is positive and grows as (mu B)^2. The paper's own fitted mobilities (Fig. S3; the faster pockets are 3.9-4.6 x 10^3 cm^2 V^-1 s^-1, about 0.4 m^2 V^-1 s^-1) give mu B = 1.6 at 4 T and 3.6 at 9 T, so the carriers are well into the high-field regime where a two-carrier system has a sizeable, field-increasing, positive orbital MR. How large it is depends on how closely electrons and holes are compensated, which the paper does not state; a single carrier type would give none. The size cannot be taken from the Sec. S3 parameters either, because they fail the zero-field conductivity check (B-09: they would give +520% at 9 T, which cannot be cancelled by a negative spin part, since MR cannot go below -100%). What can be said is that a positive orbital term that keeps growing in the polarized state, added to a negative spin-disorder term that saturates there, produces an upturn without any change of the Fermi surface, and the paper does not estimate or exclude that term.

**Literature.** none needed.

**Alternatives.** Orbital MR emerging as spin scattering saturates (above; its size is not known); field-induced magnetic transitions; changes in the Fermi surface (the paper's reading). Only the last is pursued.

**Standard practice.** A positive high-field MR in a field-polarized magnet is normally first checked against Kohler scaling or the multiband orbital term (P-7).

**Strongest reading.** The negative spin-disorder part saturates in the polarized state, any positive orbital part keeps growing, and the paper does not estimate whether that alone produces the upturn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), 2(c); Fig. S3, p. 14
- **Would settle it:** MR at 2 K to higher fields with a Kohler-type decomposition into a spin part (from M(B)) and an orbital part, or a Fermi-surface probe (quantum oscillations).
- **Summary:** The premise about spin scattering is right; a growing orbital positive MR is an ordinary explanation of the upturn that the paper neither estimates nor excludes.

### B-07: low-temperature nonlinear Hall signal

**Check.** Fig. 2(d) and its inset show rho_xy negative below about 1 T with a minimum of about -0.4 mOhm cm near 0.5 T at 2-8 K, crossing zero near 1.3 T and then rising with positive slope to 4.2 mOhm cm at 9 T; the nonlinearity fades by 70-120 K. The text describes this accurately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The observed Hall curve matches the description.

### B-08: nonlinear Hall signal indicates multiband transport

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets." (Abstract; p. 5)

**Internal evidence.** A Hall slope that changes sign with field (negative below 1 T, positive above) in a low-carrier semimetal is the standard signature of electron and hole carriers with different mobilities; the fits in Fig. S3 reproduce the curves with two bands at 4-50 K, and the high-field slope gives a net hole density (nh - ne) of about 1.3-1.5 x 10^18 cm^-3 (rho_xy(9 T) = 4.2 mOhm cm gives n = B/(e rho_xy) = 1.3 x 10^18 cm^-3). The two-band parameters have no stated uncertainties (B-10), and their sum fails to reproduce sigma_xx (B-09), so the conclusion rests on the shape of the Hall curve, not on the parameter values.

**Literature.** Multiband Hall analysis is standard practice; the benchmark in the checklist (C-008, Beck and Anderson) introduces the mobility spectrum as a way of reading field-dependent Hall data without assuming the number of carrier species (abstract level only; the full text was not read). That multicarrier fits to a Hall curve alone are not unique is this reviewer's judgement from the field, not a statement taken from C-008.

**Alternatives.** An anomalous Hall contribution from the Dy moments. The Introduction itself notes large anomalous Hall effects in DyPtBi and other REPtBi members (p. 1, refs [21, 25]). The negative minimum at about 0.5 T sits at the metamagnetic field scale (0.8 T, Fig. 1(c)), and a negative term growing with M(B) plus a positive ordinary term would also produce a dip and a sign change. The paper does not separate the two (for example by fitting rho_xy = R0 B + Rs M(B) to the measured M(B)). The persistence of the S-shaped Hall conductivity to 50 K (Fig. S3(d), (e)), where M(B) is smooth, favours a carrier origin, but the paper does not make that argument.

**Standard practice.** In a magnet with a metamagnetic transition at the same field, the anomalous term is considered before a multiband reading (P-7).

**Strongest reading.** The nonlinear Hall curve is consistent with, and most simply explained by, electrons and holes of different mobility; an anomalous contribution is not excluded by a measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. S3; Fig. 1(c); p. 1
- **Summary:** The sign-changing Hall slope shows two carrier types as the simplest reading; the anomalous Hall alternative is not tested.

### B-09: three-band description at 2 K

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket." (p. 5; Sec. S3)

**Internal evidence.** The three bands (n_h1 = 1.3 x 10^18, n_h2 = 1.16 x 10^18, n_e = 9.18 x 10^17 cm^-3; mu = 691, 3873, 4571 cm^2 V^-1 s^-1, Sec. S3) imply a zero-field conductivity sigma(0) = e sum n_i mu_i = 1.602 x 10^-19 C x (1.3e18 x 691 + 1.16e18 x 3873 + 9.18e17 x 4571) cm^-3 cm^2 V^-1 s^-1 = 1.54 x 10^3 S cm^-1, i.e. rho(0) = 0.65 mOhm cm. The measured 2 K resistivity is 4.3-4.5 mOhm cm (Fig. 2(a)) and rho(2 K, 2 T) = 4.5-4.7 mOhm cm (Fig. S4(a)), so sigma = 2.2-2.3 x 10^2 S cm^-1: the fitted parameters overpredict the conductivity by a factor of about 6.6. The same parameters give rho_xx(9 T) = 4.0 mOhm cm (measured 4.3 +- 0.3), hence a model MR of +520% against the measured -3%. The two-band sets read from Fig. S3(f) overpredict sigma(0) by a factor of 1.6 to 2.5 at 4 to 50 K (for example 297 S cm^-1 predicted at 4 K against about 180 measured, +-30). The same parameters do reproduce the high-field state: they give sigma_xy(9 T) of about 98 S/cm (plotted: 103) and rho_xx(9 T) of 4.1 mOhm cm (measured about 4.2-4.3), so the failure is at low field, where the 2 K state is still antiferromagnetic or only partly polarized (A-09). That narrows what the check shows: the parameters describe the field-polarized state, not the zero-field state, and a fixed-parameter semiclassical model need not hold across the antiferromagnetic crossover; but it also means they cannot be read as the Fermi surface of the AFM state, which is how B-11 uses them. The fits were made to sigma_xy alone, one curve with six free parameters, with no uncertainties and no comparison of models with equal numbers of parameters. The sentence in Sec. S3 that two bands fail at 2 K "because TMR at this temperature shows anomalous behavior" is circular: the same anomaly is then used as evidence of reconstruction (B-11).

**Literature.** That a field-dependent Hall curve alone leaves multicarrier parameters non-unique unless sigma_xx(B) is fitted too is standard practice as this reviewer understands it (an unverified judgement: C-008 was read at abstract level only and does not state it there).

**Alternatives.** The 2 K Hall curve is distorted by an anomalous Hall term or the AFM-to-paramagnetic crossover (T_N = 2.2 K, 2 K is just below), so no clean semiclassical multiband model applies.

**Standard practice.** Report parameter uncertainties and show that the parameters reproduce sigma_xx(0) and rho_xx(B) (P-23, P-24).

**Strongest reading.** A three-term expression can be fitted to sigma_xy(B) at 2 K; the resulting carrier numbers are not consistent with the measured conductivity and are not shown to be unique.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S3, p. 14; Fig. S3(a); Fig. 2(a); Fig. S4(a)
- **Would settle it:** a simultaneous fit of sigma_xx(B) and sigma_xy(B) with parameter uncertainties, and a two-band against three-band comparison at 2 and 4 K.
- **Summary:** The 2 K parameters give 1.5 x 10^3 S/cm at zero field against 2.2 x 10^2 measured, and a +520% MR against -3% measured.

### B-10: carrier densities and mobilities of order 10^18 cm^-3 and 10^3 cm^2/Vs

**Check.** From Fig. S3(f) (+-10%): n_h = 1.2 x 10^18 (4 K), 1.3 x 10^18 (8 K), 8 x 10^18 (30 K), 4 x 10^18 (50 K); n_e = 0.75 x 10^17 to 2 x 10^17 (4-50 K) and 9.2 x 10^17 at 2 K; mu_h = 150-1200 and mu_e = 2100-5500 cm^2 V^-1 s^-1. The order-of-magnitude statement holds for holes, and for electron mobility; the hole density varies sevenfold between 4 and 30 K, non-monotonically, which signals poorly constrained fits (B-09). The values carry a factor of 1.6 to 6.6 uncertainty by the conductivity check in B-09. As a loose order-of-magnitude statement, it stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hall-derived densities and mobilities lie near 10^18 cm^-3 and 10^3 cm^2/Vs, with large unquantified uncertainty.

### B-11: Hall fits corroborate Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (p. 5; Sec. S3: "further validate the hypothesis of Fermi surface reconstruction in the AFM state")

**Internal evidence.** The evidence is that sigma_xy needs three bands at 2 K and two at 4-50 K. The change in the number of fitted bands is a choice of model, not a measurement; a three-band fit always fits at least as well as a two-band one. At 4 K the fit gives n_e = 0.75 x 10^17 cm^-3 and at 2 K n_e = 9.2 x 10^17 cm^-3, a factor of about 12 across a 2 K step, while rho(T) and the Hall curves change little (Fig. 2(a), 2(d)); that is more naturally a symptom of an unconstrained fit (B-09) than of a sudden pocket change. A Fermi-surface change at T_N would need parameters with uncertainties and the same model at both temperatures.

**Literature.** C-006 and C-007 (refs [43, 44]) raise Fermi-surface rearrangement as a possibility (C-006) or a hedged likelihood (C-007), for other compounds and not from Hall fits, so they do not support a Hall-based validation.

**Alternatives.** Different model complexity; AFM-ordering-induced scattering changes; an anomalous Hall contribution.

**Standard practice.** An electronic-structure change is claimed from quantum oscillations, ARPES or at least consistent multi-property fits (P-11, P-23).

**Strongest reading.** The Hall curve at 2 K is described by a more complex fit than at 4 K; that this reflects a change in the Fermi surface is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Sec. S3, p. 14; Fig. S3
- **Would settle it:** the same model fitted to sigma_xx and sigma_xy at 1.8, 2, 2.5 and 4 K, or Shubnikov-de Haas oscillations across the AFM boundary.
- **Summary:** A model-complexity change between 2 and 4 K, built on parameters that fail the conductivity check, does not show a Fermi-surface change.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-06, F-01), B-08 (F-03, D-08), B-09 and B-11 (F-02)
- Registry changes made in this phase: none
