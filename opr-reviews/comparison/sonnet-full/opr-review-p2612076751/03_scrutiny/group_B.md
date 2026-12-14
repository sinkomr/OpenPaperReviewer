# Phase 3: Group B, Electrical transport and Hall effect

### B-01: rho(T) shape

**Check.** Fig. 2(a) shows rho rising from about 4.5 mOhm cm at 300 K to a maximum of about 8.4 mOhm cm near 35 K, then dropping to about 4.3 mOhm cm at 2 K. Sample dimensions and contact layout are not given, so the absolute scale rests on unstated geometry.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Semiconductor-like resistivity

**Claim (verbatim).** "The electrical resistivity exhibits semiconductor-like behavior" (Abstract; Sec. III.B, Fig. 2(a))

**Internal evidence.** rho increases on cooling only by a factor of about 1.9 between 300 and 35 K (4.5 to 8.4 mOhm cm) and then falls by the same factor below 30 K, ending at the room-temperature value (Fig. 2a). That is neither an activated nor a semiconducting profile over the whole range, and the 2-30 K behaviour is metallic-like. The DFT gap (27 meV, Sec. IV) and the Hall densities of 1e18 cm^-3 also describe a doped semimetal rather than an intrinsic semiconductor.

**Literature.** None needed.

**Alternatives.** Semimetal with temperature-dependent scattering or Kondo-like scattering from Dy moments gives the same ρ(T) shape; a doped narrow-gap semiconductor too.

**Standard practice.** Semiconducting behaviour is normally supported by an activation fit of ln rho vs 1/T with a gap; none is shown.

**Strongest reading.** rho(T) rises on cooling between 300 and 35 K, by less than a factor of two, and drops below 35 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** An activation-energy analysis of rho(T) over a stated range, compared with the DFT and optical gaps.

### B-03: Activated-to-metallic crossover

**Claim (verbatim).** "reflects a crossover between thermally activated carriers at high temperatures and metallic transport associated with small Fermi pockets at low temperatures." (Sec. III.B, p. 4)

**Internal evidence.** No activation fit, carrier-density analysis versus T or gap is shown for this statement. The paper's own optical Drude parameters (Fig. 5b) point the other way: the unscreened plasma frequency, proportional to the square root of n/m*, is larger at low T (180 meV at 5 K, 150 meV at 295 K), so the carrier weight does not increase on warming. Eq. (3) analysis in Sec. III.D instead attributes the rise of rho on cooling to the scattering rate gamma, which grows from about 150 to 265 cm^-1 on cooling (Fig. 5b inset). Hall n_h vs T (Fig. S3f) is non-monotonic over 4-50 K.

**Literature.** None cited. The paper says the behaviour is 'commonly observed in low-carrier HH compounds' without a reference.

**Alternatives.** Temperature-dependent scattering (spin-disorder, CEF, Kondo-like), as the paper itself notes with the Schottky anomaly; temperature-dependent mass or chemical potential.

**Standard practice.** A crossover between activated and metallic transport is normally shown by ln rho vs 1/T and n(T) from Hall data over the high-T range; the Hall data above 120 K are nearly linear and give n of order 1e18 cm^-3 but no activation analysis.

**Strongest reading.** rho(T) has a maximum at about 35 K; its origin is not established, and the paper's optical data attribute the rise on cooling to scattering rate.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b) and inset; Sec. III.D, Eq. 3 discussion
- **Would settle it:** Hall density versus temperature from 20 to 300 K fitted for activation, together with the optical n/m* versus T.

### B-04: Low-field MR maximum

**Check.** Fig. 2(b),(c): at 2 and 4 K TMR peaks at about +14 % near 0.7 T and LMR at about +9 to +10 % near 0.8 T, then both decrease. Matches the text. The peak lies at the metamagnetic field (A-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: MR upturn above 4 T

**Check.** At 2 K the TMR minimum (about -10 %) is at about 4 T and the LMR minimum (about +1.5 %) at about 3.3 T, followed by an upturn to -2 % and +27 % at 9 T. At 3 K and above the TMR shows no upturn (flat or still falling), so the feature is specific to 2 K (and weakly 2.5-3 K in LMR). Scale and statement hold.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: TMR negative, LMR positive

**Check.** At 2 K the LMR reaches about +27 % at 9 T and stays above zero; the TMR is about -2 % at 9 T (barely below zero). Statements match the figure, with the note that the 2 K TMR at 9 T is close to zero.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Chiral anomaly unlikely

**Claim (verbatim).** "negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin." (Sec. III.B, p. 4-5)

**Internal evidence.** At 4 K the TMR minimum is about -27 % and the LMR minimum about -17 % (Fig. 2b,c): same sign, same order. At 2 K the LMR is positive (+27 % at 9 T) while the TMR is negative, so 'comparable' applies at 3-30 K, not at 2 K. A chiral-anomaly contribution is expected to be strongly angle dependent, much larger for B parallel to I than for B perpendicular to I.

**Literature.** Ong and Liang discuss current jetting as the main artefact in LMR and that GdPtBi (mobility 1000-2600 cm2/Vs) shows jetting still observable [C-015]. The paper's own three-band mobilities of 700-4600 cm2/Vs fall in that range, so jetting cannot be dismissed, but jetting would also be expected to give positive LMR enhancements, not equal TMR and LMR.

**Alternatives.** Field suppression of spin-disorder scattering in a paramagnet (isotropic) explains equal TMR and LMR without any anomaly; the paper itself lists it.

**Standard practice.** Card CL-TOPOLOGICAL-SEMIMETALS item 3 asks for exclusion of jetting and the field-angle dependence; neither is done, but the argument here is a negative one (anomaly unlikely), which needs less.

**Strongest reading.** Comparable negative TMR and LMR between 3 and 30 K make a dominant chiral-anomaly origin unlikely; the 2 K behaviour is different.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c); C-015

### B-08: Weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; SM Sec. S2, Fig. S2)

**Internal evidence.** SM Fig. S2 fits Delta sigma_xx (about -600 S/m at 0.4 T and 2 K) with two free parameters (alpha, L_phi) to four field points per temperature. alpha comes out of order 1e6, which the SM reads as 'number of active conduction channels'. For a bulk crystal the 2D HLN form with a channel count of 1e6 has no independent physical meaning, and four points cannot discriminate WAL from other low-field forms. The fitted window (0-0.5 T) ends just below the metamagnetic field (0.8 T) and the MR maximum (1 T, A-09, B-04), where AFM and spin-reorientation effects change the conductivity.

**Literature.** Cited for the usage in [6] and [29] (not opened). The card item (P-62) asks for the regime of the HLN formula to be shown to apply; that was not done.

**Alternatives.** Field-induced change of spin-disorder scattering near the metamagnetic crossover; classical orbital MR of a multiband system (positive MR at low field); suppression of magnetic scattering. Each gives a cusp-like positive MR at low field.

**Standard practice.** A WAL claim normally needs the full low-field curve, a regime check, field-angle dependence (perpendicular and parallel field) and a temperature dependence of L_phi consistent with dephasing models.

**Strongest reading.** A cusp in the low-field MR at 2-15 K is fitted by the HLN form; it is not shown to be WAL.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S2 and Sec. S2 (four points per curve, alpha of order 1e6)
- **Would settle it:** The HLN fit repeated on a finer field grid in tilted fields (angle dependence of the cusp), together with a justification for applying a 2D formula to this bulk crystal.

### B-09: MR upturn and Fermi-surface change

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized. This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field" (Sec. III.B, p. 5)

**Internal evidence.** The upturn at about 4 T is shown only at 2 K (B-05). The paper's own 2 K three-band parameters (mobilities 690, 3870, 4570 cm2/Vs) give mu*B of 1.5 to 4 at 4 to 9 T, i.e. above the field at which classical orbital MR sets in; evaluating its own fitted model gives a classical MR of +125 % at 3 T and +520 % at 9 T. A positive orbital MR growing with field, competing with a negative spin-disorder term that saturates once moments are polarized (A-11: about 3 T), gives a minimum and an upturn near 3-4 T without any change of the Fermi surface. The text uses this very argument for the high-temperature positive MR ('semiclassical multiband transport').

**Literature.** [43] (NdAlGe) reports a large positive MR above its metamagnetic field and says it 'implies the possibility of Fermi surface reconstruction' and that quantum oscillations to test it were not observed [C-007]; [44] (EuAg4Sb2) says an additional resistivity contribution 'is likely to come from the rearrangement of the Fermi surface' [C-008]. Both are suggestions, not demonstrations, in different materials.

**Alternatives.** Orbital MR from high-mobility carriers; current jetting in the LMR (the 2 K LMR upturn is larger than the TMR, +27 % against -2 %, which is the signature expected of artefacts at mobilities of a few 1e3 cm2/Vs [C-015]); change of the number of carriers with field; AFM domain or spin-structure change between 3 and 4 T. The paper does not test any of these.

**Standard practice.** Fermi-surface reconstruction under field is normally shown by quantum oscillations or Hall data analysed jointly with rho_xx, and excluded against orbital and jetting artefacts by a second contact configuration and tilted fields (P-28, P-46).

**Strongest reading.** At 2 K the MR changes trend near 3.3-4 T. The paper does not distinguish a Fermi-surface change from a crossover between negative spin-disorder MR and positive orbital MR.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c); SM Sec. S3 parameters; C-007; C-008
- **Would settle it:** Magnetoresistance and Hall data at 2 K analysed together with the multiband model and measured with two voltage-contact configurations; or quantum oscillations in high field.

### B-10: Hall nonlinearity observed

**Check.** Fig. 2(d): for T up to about 50 K rho_xy goes negative below about 1.5 T (minimum about -0.4 mOhm cm near 0.5-0.7 T) and then has a positive slope; it becomes linear above about 120 K. The antisymmetrization is stated. Raw transverse voltages are not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-11: Multiband transport from Hall

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets" (Abstract; Sec. III.B, p. 5; SM Sec. S3)

**Internal evidence.** The nonlinearity is real (B-10). Alternatives within the paper: (i) the extremum of rho_xy near 0.5 T (Fig. 2d inset) lies at the metamagnetic field of 0.8 T (A-09), so an anomalous Hall term proportional to M(B) (which the paper cites as important in the related Bi compounds [19], [21], [25]) contributes at the same scale; the anomalous term is not discussed at all. (ii) At 30 and 50 K, where M(B) is nearly linear, the nonlinearity persists (Fig. S3d,e), so multiband transport above TN is credible. (iii) The 2 K parameters are inconsistent with ρxx (B-13). The two-band to three-band change and the jumps of n_e and n_h with T (Fig. S3f) show the fits are poorly constrained.

**Literature.** Eguchi and Paschen show that the standard single-curve analysis is ambiguous and a robust scheme uses rho_xx and rho_xy together [C-014]. The paper fits sigma_xy alone.

**Alternatives.** Anomalous Hall effect or Hall response of the field-induced magnetic state at T below about 10 K; compensated semimetal behaviour; inhomogeneous current flow.

**Standard practice.** T-TRANSPORT item 4 and CL-TOPOLOGICAL-SEMIMETALS item 5 ask for a joint analysis of rho_xx and rho_xy and for the anomalous term to be separated; neither is done at T below 10 K.

**Strongest reading.** Nonlinear Hall resistivity indicates more than one carrier type at 30-50 K; below about 10 K a magnetization-related Hall contribution is not excluded and the extracted carrier numbers are unreliable.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d) inset vs Fig. 1(c) inset; SM Fig. S3(f); C-014
- **Would settle it:** Joint fit of rho_xx(B) and rho_xy(B) at each temperature, with M(B) included as an anomalous Hall term.

### B-12: Three-band fit at 2 K

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket." (Sec. III.B, p. 5; SM Sec. S3, Fig. S3(a))

**Internal evidence.** Fig. S3(a) shows the three-band curve overlying the sigma_xy data at 2 K. Six free parameters fit one smooth, S-shaped curve. No uncertainties or correlations are given, and no criterion (chi-square, information criterion) is shown preferring three bands to two. The SM says the two-band model 'could not be fitted' but shows no failed fit. 'Best described' is therefore a statement that three bands fit, not that they are required.

**Literature.** Eguchi and Paschen: multiband fits of a single Hall curve leave large ambiguity [C-014].

**Alternatives.** Any smooth sigma_xy can be fit by three bands; the anomalous Hall term (B-11).

**Standard practice.** P-57 and P-60 call for parameter correlations and a model-comparison criterion.

**Strongest reading.** A three-band expression reproduces sigma_xy(B) at 2 K; its necessity is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Fig. S3(a); C-014
- **Would settle it:** Fit uncertainties and a model-comparison statistic, with the failed two-band fit displayed.

### B-13: Three-band parameters

**Claim (verbatim).** "This procedure reveals two hole-type pockets and one electron-type pocket with carrier concentration nh1 = 1.3×1018 cm−3, nh2 = 1.16×1018 cm−3, ne = 9.18×1017 cm−3 and mobilities µh1 = 691 cm2 V−1 s−1, µh2 = 3873 cm2 V−1 s−1, µe = 4571 cm2 V−1 s−1." (SM Sec. S3, p. 4)

**Internal evidence.** In the semiclassical model of SM Eq. 2 the same parameters fix the zero-field conductivity, sigma_xx(0) = e sum n_i mu_i. With the quoted values this is 1.54e5 S/m (1540 S/cm), whereas Fig. 2(a) gives rho(2 K, 0 T) of about 4.3 mOhm cm, i.e. 233 S/cm: a factor of 6.6 smaller. The same parameters imply a classical transverse MR of +16 % at 1 T, +125 % at 3 T and +520 % at 9 T; the measured 2 K TMR is +14 %, about -5 %, and -2 %. I did reproduce the stated sigma_xy(9 T) = 10 kS/m from these parameters (matches Fig. S3a), so the fit is internally consistent for sigma_xy only. Fig. S3(f) at 4 K (two-band fit) gives n_e of order 6e16 cm^-3 and sigma(0) near 280 S/cm, within about 30 % of 1/rho(4 K): the 2 K set is the outlier, with n_e (9e17 cm^-3) about 15 times the 4 K value.

**Literature.** Eguchi and Paschen [C-014]: robust analysis uses all of rho_xx(B), rho_xy(B).

**Alternatives.** Additional (anomalous) Hall contribution making the fitted classical bands unphysical; magnetic scattering that is not in the classical model; non-uniform current. All mean the carrier numbers do not describe the sample's transport.

**Standard practice.** P-27, P-17: fitted parameters should reproduce rho_xx(0) and rho_xx(B) where the model applies.

**Strongest reading.** The quoted parameters reproduce sigma_xy(B) at 2 K; they cannot describe the zero-field conductivity or the magnetoresistance of the same crystal in the stated model.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-12
- **Basis:** paper: SM Sec. S3 values vs Fig. 2(a), 2(b); C-014
- **Would settle it:** A joint fit of sigma_xx(B) and sigma_xy(B) (or rho_xx and rho_xy) at 2 K, with parameter uncertainties.

### B-14: Fermi-surface reconstruction from Hall fits

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B, p. 5; SM Sec. S3)

**Internal evidence.** The only evidence is that three bands are used at 2 K and two at 4-50 K. Fig. S3(f) shows n_e of order 6e16 (4 K), 2e17 (8 K), 5e16 (30 K), 1e17 (50 K) and n_h of 1e18 to 8e18 with no smooth trend; compared with 9e17 at 2 K the electron density changes by an order of magnitude between 2 and 4 K. 4 K is above TN = 2.2 K, so a change at 2 -> 4 K is not obviously tied to the AFM state, and the irregular values at 4-50 K show the fit parameters vary by factors of 5-10 without physical explanation. A change in the number of bands needed in an unconstrained fit is not a measurement of Fermi surface topology (B-13).

**Literature.** None cited.

**Alternatives.** Fit non-uniqueness; anomalous Hall term at low T; temperature-dependent mobilities.

**Standard practice.** Fermi-surface reconstruction is normally shown by quantum oscillations, ARPES or thermodynamic signatures.

**Strongest reading.** The number of components needed to fit sigma_xy changes between 2 and 4 K.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-13
- **Basis:** paper: SM Fig. S3(a),(f) (non-monotonic n_e, n_h; 4 K above TN)
- **Would settle it:** Quantum oscillation or ARPES evidence of Fermi-surface change across TN and 4 T.

### B-15: Carrier density and mobility scale

**Check.** From the 120 K slope in Fig. 2(d) (rho_xy of about 3.6 mOhm cm at 9 T, rho of about 6 mOhm cm) I get p of about 1.6e18 cm^-3 and mu of about 670 cm2/Vs. Fig. S3(f) shows n_h of 1e18 to 8e18 and mobilities of order 1e2 to 5e3 cm2/Vs. The orders of magnitude hold; the 2 K electron value (9e17) rests on B-13.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-09, B-11, B-14
- Registry changes made in this phase: none
