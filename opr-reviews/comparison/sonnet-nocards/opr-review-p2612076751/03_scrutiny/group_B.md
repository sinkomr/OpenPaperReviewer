# Group B: Resistivity, magnetoresistance and Hall effect

### B-01: Semiconductor-like resistivity

**Check.** In Fig. 2(a) rho rises on cooling only from 4.5-4.9 mOhm cm at 300 K to about 8.4 mOhm cm at 30 K (a factor of 1.8 at zero field), then falls steeply to about 4.3 mOhm cm at 2 K, below its room-temperature value. The text itself describes a 'crossover' to 'metallic transport' below 30 K. 'Semiconductor-like' therefore holds only between about 30 K and 300 K, and the weak rise is more like a low-carrier semimetal than an activated semiconductor; no activation gap is fitted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)

### B-02: Origin of the resistivity maximum

**Claim (verbatim).** "Such behavior is commonly observed in low-carrier HH compounds and reflects a crossover between thermally activated carriers at high temperatures and metallic transport associated with small Fermi pockets at low temperatures." (Sec. III.B, p. 3)

**Internal evidence.** No activation-energy fit, no carrier-density versus temperature curve over the range of the maximum (the Hall fits in Fig. S3(f) cover 4-50 K only) and no reference are given. The next sentence of the paper concedes that crystal-field-split Dy levels 'may also contribute'.

**Literature.** No reference is cited for 'commonly observed'.

**Alternatives.** Loss of spin-disorder scattering below the CEF energy scale (the Schottky hump is at 8 K, the resistivity maximum at 30 K), thermally driven change of the chemical potential in a compensated semimetal, and the carrier freeze-out picture the authors give. The data do not discriminate between them.

**Standard practice.** A crossover claim is normally tested by comparing the resistivity maximum with the Hall carrier density versus temperature and with a nonmagnetic analogue (such as the Lu compound) to remove the 4f scattering (P-7).

**Strongest reading.** The resistivity shows a maximum near 30 K that shifts up in field; the paper's explanation is one of several that fit.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; no analysis shown
- **Would settle it:** Hall density and mobility over 2-300 K and resistivity of a nonmagnetic isostructural reference.

### B-03: Field dependence of TMR and LMR at 2 K

**Check.** In the enlarged render of Fig. 2, the 2 K TMR rises to about +14 % near 1 T, falls to about -10 % near 4 T and rises again to about -2.5 % at 9 T (still negative), and the 2 K LMR has a maximum of about +9 % near 0.8 T, a minimum of about +1.5 % near 3 T and then rises to about +27 % at 9 T (positive throughout). Both curves turn upward above about 3-4 T. The description matches the figure; it is one crystal, one run per configuration.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), 2(c)

### B-04: Chiral anomaly unlikely as the origin of negative MR

**Claim (verbatim).** "negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin." (Sec. III.B, p. 4-5; Fig. 2(b), (c))

**Internal evidence.** In Fig. 2 the negative TMR (down to about -28 % at 4-30 K) is larger than the negative LMR (down to about -17 %), so 'comparable' is loose, but the sign of the difference is the opposite of what a chiral anomaly (stronger negative LMR) would give. Current jetting and field misalignment are not discussed, but they would tend to produce negative LMR, not a larger negative TMR.

**Literature.** No reference for the chiral-anomaly criterion; the criterion is the standard one.

**Alternatives.** Suppression of spin-disorder scattering by the field in a large-moment paramagnet is the ordinary explanation for negative MR of this size in both geometries; it is not tested but is compatible.

**Standard practice.** Chiral-anomaly assignments normally require B-parallel-I specific negative MR with angular dependence; its absence is a valid argument against (P-7).

**Strongest reading.** The negative MR is not specific to B parallel I, which argues against a chiral anomaly origin; the magnitudes are not strictly comparable (TMR is the larger).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), 2(c)

### B-05: Weak antilocalization from HLN fits

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; Sec. S2; Fig. S2)

**Internal evidence.** Fig. S2 shows Delta sigma_xx at only four fields (0.1-0.4 T) per temperature, fitted with two parameters. The prefactor is reported as 'of the order of 10^6' with no unit. With alpha as a pure number, alpha e^2/(2 pi^2 hbar) x bracket gives 17 S for L_phi = 100 nm at 0.4 T (e^2/(2 pi^2 hbar) = 1.23e-5 S; bracket = 1.42, my calculation), whereas Fig. S2 shows -600 S/m, so alpha must be about 3.4e7 per metre, a 3D conductivity prefactor; the quoted '10^6' has no stated unit and the sign convention is not given. The same field range contains the metamagnetic anomaly (0.8 T) and the low-field MR maximum near 1 T (Fig. 2b, c), where the magnetic state changes. The 'cusp' itself is not displayed in the main text.

**Literature.** [6] and [29] are cited for HLN fits in other rare-earth half-Heuslers; not opened (they are background for the practice, not for this system).

**Alternatives.** Field-induced change of spin-disorder scattering and the metamagnetic crossover at 0.8 T give a low-field magnetoconductivity cusp in any antiferromagnet; HLN theory assumes no magnetic scattering, and strong 4f spin-disorder scattering suppresses WAL. A 3D bulk crystal does not have a natural 2D channel count.

**Standard practice.** WAL claims are normally backed by fits over a wider field range with physical parameters (alpha near -1/2 per channel and a thickness-normalized form), temperature and angle dependence, and exclusion of magnetic scattering (P-3, P-10).

**Strongest reading.** A negative low-field magnetoconductivity of 2-3 % at 0.4 T is fitted by the HLN form with L_phi decreasing from about 100 to 55 nm; this is a fit, not evidence for WAL.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; Sec. S2
- **Would settle it:** HLN fits over an extended field range with unit-bearing parameters, and angle dependence of the cusp with B parallel and perpendicular to I.

### B-06: High-field MR upturn is unexpected and signals Fermi-surface change

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized. This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field" (Sec. III.B, p. 5)

**Internal evidence.** The premise is that the moments are polarized at 4 T. Fig. 1(c) shows M(4 T, 2 K) of about 4.8 muB and still rising toward 5.7 muB at 7 T, so the moments are not polarized at 4 T by the paper's own measurement (and the paper itself calls the magnetization unsaturated). The authors' own three-band parameters at 2 K include mobilities of 3873 and 4571 cm2/Vs (SI S3), for which mu B = 1 at about 2.2-2.6 T; orbital MR from such carriers is positive and grows as B^2, and the paper explains the high-temperature positive MR this way (B-11). A saturating negative spin-disorder contribution plus a growing positive orbital term naturally gives a minimum at a few tesla. The paper does not subtract or model either term.

**Literature.** [43] (NdAlGe, a magnetic Weyl semimetal) and [44] (EuAg4Sb2) are cited for 'Fermi surface modification in AFM state under field' in other materials; the DOIs exist and the records match (Phase 1); not opened, so what they show is not checked here.

**Alternatives.** (1) Competition of negative spin-disorder MR (saturating) and positive orbital MR (growing); (2) metamagnetic and spin-reorientation effects on scattering; (3) field-induced Fermi-surface change. Only (3) is argued, and none is tested by a measurement, such as quantum oscillations, a Fermi-surface calculation in field, or a fit separating orbital and magnetic terms.

**Standard practice.** Fermi-surface reconstruction is normally supported by quantum oscillations, a Hall-coefficient change at the same field, or ARPES/neutron evidence of a magnetic-structure change; none is shown (P-7, P-12).

**Strongest reading.** A positive MR component sets in above 3-4 T; Fermi-surface modification is one possible cause, not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) and Fig. 2; SI Sec. S3 mobilities
- **Would settle it:** Fit the MR above 3 T with an orbital multiband term plus a magnetization-dependent spin-disorder term, using M(B) from Fig. 1(c); or measure quantum oscillations across 4 T.

### B-07: Nonlinear Hall resistivity with sign change

**Check.** Fig. 2(d) shows rho_xy at 2-8 K negative to about 1 T (minimum about -0.4 mOhm cm near 0.6 T) and positive-sloped above, reaching about +4.2 mOhm cm at 9 T. Only the positive-field half (0-9 T) is plotted although the text says -9 to 9 T were measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)

### B-08: Nonlinear Hall effect indicates hole and electron pockets

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets." (Abstract; Sec. III.B, p. 5; Sec. V, p. 10)

**Internal evidence.** The sign change of rho_xy at 0.4-1 T occurs at the same field as the metamagnetic maximum of dM/dB (0.8 T, Fig. 1c) and of the MR (about 1 T, Fig. 2b, c). A magnetization-dependent anomalous Hall contribution, common in rare-earth half-Heuslers (the Introduction itself cites large anomalous Hall effects in GdPtBi, TbPtBi, HoPtBi, ErPtBi and DyPtBi), produces exactly such a low-field, sign-changing, temperature-dependent nonlinearity. The paper does not mention an anomalous or topological Hall contribution for DyPtSb and does not subtract one. The multiband reading is not unreasonable: two carrier types with different mobilities give a sign change with nearly linear high-field slope, and the high-field slope gives n of about 1.3-1.5 x 10^18 cm^-3 (my check: 4.2 mOhm cm/9 T gives 1.34 x 10^18 cm^-3), consistent with the 'low carrier' description.

**Literature.** [17], [19], [30] are cited in Sec. V as precedent for multiband transport in related compounds; records exist, not opened here. Note that the Introduction cites the same family for anomalous Hall effects [3, 19, 20, 22-24].

**Alternatives.** (1) Anomalous Hall effect proportional to M(B) in the metamagnetic antiferromagnet; (2) topological Hall effect from the field-induced spin texture; (3) two-carrier ordinary Hall effect. The paper tests only (3).

**Standard practice.** Multiband Hall analysis is normally done with the AHE component examined (ρxy scaled against M(B) and ρxx), and constrained by fitting ρxx(B) and ρxy(B) simultaneously (P-7, P-12).

**Strongest reading.** The Hall data are nonlinear below about 100 K and are compatible with two or more carrier types with unequal mobilities; the contribution of magnetization-driven Hall terms is not excluded, so 'hole and electron type pockets' is not shown independently.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), Fig. 2(d); Intro cites AHE in this family [19, 20]
- **Would settle it:** Compare rho_xy with M(B) above and below T_N; fit rho_xx(B) and rho_xy(B) jointly; Hall data at 9 T to higher temperatures to separate ordinary from anomalous terms.

### B-09: Three-band fit of the 2 K Hall conductivity

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket." (Sec. III.B, p. 5; Sec. S3; Fig. S3)

**Internal evidence.** The fit curve in Fig. S3(a) follows the sigma_xy data closely: six free parameters against one smooth curve, with no uncertainties and no test of uniqueness. The parameters are checked against the paper's other data. (i) Zero-field conductivity: sigma_xx(0) = e Sum n_i mu_i = 1.602e-19 x (1.3e24 x 0.0691 + 1.16e24 x 0.3873 + 9.18e23 x 0.4571) = 1.54e5 S/m, i.e. rho(0) = 0.65 mOhm cm, whereas Fig. 2(a) gives about 4.3 mOhm cm at 2 K, a factor of about 6.6. (ii) The same parameters in a classical three-band model predict rho_xx(9 T) = 4.0 mOhm cm, a magnetoresistance of +520 % at 9 T, whereas the measured TMR at 2 K is about -2.5 % (Fig. 2b). (iii) The fit uses rho_xy and sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2) with measured rho_xx(B), so the large field dependence of rho_xx (changing sign of MR) is carried into the carrier parameters. (iv) The 2 K electron density (9.2e17) is about 15 times the 4 K value in Fig. S3(f) (about 6e16), and 4 K is above T_N = 2.2 K, so the 2 K to 4 K change is a change of magnetic state as well as of temperature; the 3-band versus 2-band choice is made by goodness of fit only. The semiclassical model assumes field-independent n and mu, which is not true across a metamagnetic and AFM-suppression field range.

**Literature.** Not applicable.

**Alternatives.** The model has enough freedom to fit any smooth sigma_xy(B); an anomalous Hall term (B-08) or field-dependent carrier parameters could be absorbed into the third band.

**Standard practice.** A multiband fit is expected to reproduce rho_xx(0) and, where possible, the MR, to report parameter uncertainties and to be repeated at neighbouring temperatures (P-3, P-4, P-22).

**Strongest reading.** A three-band Drude form fits the 2 K sigma_xy curve; the resulting parameters are inconsistent with the measured zero-field resistivity (factor about 6.6) and magnetoresistance, so they cannot be taken as the actual pocket densities and mobilities.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. S3 (parameters) against Fig. 2(a) and Fig. 2(b); own calculation
- **Would settle it:** Refit sigma_xx(B) and sigma_xy(B) jointly; report uncertainties and the zero-field resistivity implied by the parameters.

### B-10: Hall analysis corroborates Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B, p. 5; Sec. S3, p. 14)

**Internal evidence.** The change is that two bands suffice at 4-50 K and three are needed at 2 K. 2 K is the only temperature below T_N (2.2 K), and 4 K is paramagnetic, so the two data sets differ in magnetic state, but the 2 K Hall data also include a field range (above about 3 T) where the AFM state is suppressed. A change in the number of bands needed to fit a curve is not a measurement of a changed Fermi surface; the fit parameters themselves are inconsistent with the zero-field resistivity (B-09).

**Literature.** Not applicable.

**Alternatives.** An anomalous Hall contribution peaking below T_N (B-08); field-dependent scattering that makes a two-band fit fail; overfitting. The SI states that 'at T = 2 K, σxy could not be fitted using the two-band model ... because TMR at this temperature shows anomalous behavior', which presupposes the anomalous MR rather than independently corroborating it.

**Standard practice.** A reconstruction would show up as a change in the Hall coefficient or SdH frequencies across T_N and across the suspected field; the paper offers neither.

**Strongest reading.** Two bands fit 4-50 K and a third is needed at 2 K; whether this reflects a Fermi-surface reconstruction is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Sec. S3 text and Fig. S3(f)
- **Would settle it:** Hall data on a fine temperature grid across T_N (2.0-3.0 K) and Hall data above and below the 3 T suppression field, with an AHE term included.

### B-11: High-temperature positive MR from multiband transport

**Check.** No fit or calculation is shown. At 100 K the TMR in Fig. 2(b) is up to +10 % at 9 T while the Hall curve is nearly linear above 120 K, which would not by itself give a sizeable orbital MR for one dominant carrier type. The claim is asserted, not shown; a semiclassical two-band calculation with the S3(f) parameters would settle it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, no analysis

### B-12: Carrier density and mobility magnitudes

**Check.** Recomputed from the 9 T, 2 K Hall slope in Fig. 2(d): n = B/(e rho_xy) = 9/(1.602e-19 x 4.2e-5) = 1.3e24 m^-3 = 1.3e18 cm^-3, matching the SI values (1-1.5e18 cm^-3). Mobilities in SI S3 are 691-4571 cm2/Vs, of order 10^3. The order-of-magnitude statement is correct. It is called 'a consistent picture', but the same parameters fail the resistivity check (B-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. S3; own calculation

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06, B-08, B-09, B-10
- Registry changes made in this phase: none
