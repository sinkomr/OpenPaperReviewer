# Group B: Electrical transport

### B-01: Semiconductor-like resistivity

**Internal evidence.** Fig. 2(a): at 0 T, rho rises from about 4.5 mOhm cm at 300 K to a maximum of about 8.4 mOhm cm near 35 K (a factor of 1.9), then falls to about 4.3 mOhm cm at 2 K. The sign of drho/dT is negative over 300-35 K, which is what "semiconductor-like" describes, but below 35 K the behaviour is metallic-like, and the optical data show a Drude response with finite weight at 5 K (Fig. 5). A GdPtBi crystal [C-001] shows the same kind of rise on cooling and is also called semiconducting there.

**Alternatives.** A negative drho/dT can also come from increasing scattering on cooling (the optical scattering rate rises on cooling, Fig. 5b inset) or from Kondo-like or crystal-field scattering, not only from carrier freeze-out (see B-02).

**Standard practice.** An activation analysis, or a statement of a gap, normally accompanies "semiconductor-like"; none is given (P-7).

**Strongest reading.** The resistivity increases on cooling from 300 K to about 35 K and decreases below; the transport is not semiconducting in the sense of vanishing carrier density at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); paper: Fig. 5(a), (b)
- **Would settle it:** drop the label or add "above 35 K" and show the activation or scattering analysis.
- **Summary:** rho(T) rises on cooling only between 300 K and about 35 K; the low-temperature state is metal-like.

### B-02: Thermally activated to metallic crossover

**Internal evidence.** Only the shape of rho(T) is shown. Two parts of the paper's own data pull in different directions: the Hall n_h from the two-band fits rises from 1.1 x 10^18 cm^-3 at 4 K to 8 x 10^18 cm^-3 at 30 K (Fig. S3f), as thermal activation would give, whereas the Drude weight from optics falls on warming, omega_p^2 dropping by about 30 % from 5 K to 295 K (Fig. 5b), the opposite of adding activated carriers. In the optical fit the resistivity rise on cooling comes from gamma (up 70 % on cooling) and not from fewer carriers (omega_p^2 up 44 %).

**Alternatives.** Scattering from CEF-split levels, which the paper itself raises, or spin-disorder scattering freezing out below about 30 K, explain a maximum in rho near the Schottky hump without any carrier activation.

**Standard practice.** A crossover from activated to metallic transport is normally shown by an activation fit and n(T) over the full range; Hall n(T) is shown only to 50 K (P-7).

**Strongest reading.** A resistivity maximum near 35 K; its microscopic origin is not established and the paper's optical data do not show activated carriers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: Fig. 5(b); paper: Fig. S3(f)
- **Would settle it:** Hall n(T) from 2 to 300 K together with an Arrhenius analysis of the high-temperature resistivity.
- **Summary:** asserted from the rho(T) shape; Hall and optical data disagree about whether carrier number rises on warming.

### B-03: Initial rise to about 1 T, then decrease

- **Check.** Figs. 2(b), 2(c): at 2-4 K both TMR and LMR rise to a maximum near 1 T (about +14 % TMR, +9 % LMR) and then fall.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** both TMR and LMR peak near 1 T at the lowest temperatures and then decrease.

### B-04: Upturn above about 4 T

**Check.** In Fig. 2(c) the 2 K LMR has its minimum (+1.5 %) near 3 T and rises to +27 % at 9 T; at 2.5 K the minimum is about -16 % near 3 T, at 3 K about -17 % near 4 T. For TMR in Fig. 2(b), the 2 K/4 K curves show a rise after a minimum near 4-5 T, but the rise is small for one curve (about 1 point over 4-9 T) and the two purple shades of 2 K and 4 K cannot be told apart in the legend. "Above approximately 4 T" is a fair summary within +/-1 T, with the minimum nearer 3 T at 2 K. The upturn is also visible at 2.5, 3 and 4 K, above T_N = 2.2 K (relevant to F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** MR passes a minimum at about 3-4 T and rises at higher fields, most strongly in 2 K LMR.

### B-05: TMR negative, LMR positive to 30 %

**Check.** At 2 K, Fig. 2(b) gives TMR of about -27 % at 9 T (plateau about -28 % from 2 to 5 T) and Fig. 2(c) gives LMR of +27 % at 9 T ("nearly 30 %"), never negative. "Remains negative" holds after the low-field positive peak. The opposite sign of TMR and LMR at 2 K is itself notable (see B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** at 2 K the high-field TMR is about -27 % and the LMR about +27 %, as stated.

### B-06: Weak antilocalization

**Internal evidence.** Fig. S2 shows Delta sigma_xx at 2, 4, 8 and 15 K with four data points per curve (0.1-0.4 T) and a dashed HLN curve, with two free parameters (alpha, L_phi) and no uncertainties. The sign is right (Delta sigma < 0, i.e. positive MR). alpha is given as "of the order of 10^6" with no unit; the HLN form is for a two-dimensional sheet conductance in units of e^2/(2 pi^2 hbar) = 1.2 x 10^-5 S [C-014, title: "...in the Two Dimensional Random System"], where alpha is about -1/2 per channel. Here Delta sigma is a 3D conductivity (about -600 Ohm^-1 m^-1 at 0.4 T and 2 K, L_phi about 100 nm); I recompute |alpha| of about 3 x 10^7 m^-1, a per-length number that is not a channel count (dividing by a 0.1-1 mm crystal thickness gives about 10^3-10^4 channels), so "consistent with the value reported for other bulk materials" does not test the 2D formula.

**Literature.** [6] and [29] are cited for prior use of HLN in rare-earth half-Heuslers; the formula is used there in the same way, so the use is conventional but equally untested.

**Alternatives.** The cusp occupies the same field window as the positive TMR/LMR peak up to 1 T and the metamagnetic anomaly at 0.8 T (A-05), where field-induced changes of magnetic scattering also produce a low-field cusp; classical orbital MR of a multiband system also gives negative magnetoconductivity. Nothing in the paper excludes these (no temperature scaling of L_phi, no angle dependence, no thickness dependence).

**Standard practice.** WAL is normally supported by a fit over a window with many points, uncertainties on the fit parameters, a physically sensible alpha and a T-dependence of L_phi consistent with dephasing (P-25, P-22).

**Strongest reading.** A low-field cusp in the magnetoconductivity exists and has the sign of WAL; its attribution is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2 and Sec. S2; C-014
- **Would settle it:** HLN fits over a wider field window with uncertainties and a 2D/3D-appropriate form, plus the angle dependence of the cusp.
- **Summary:** four points per curve, an alpha with no channel meaning, and magnetic-order alternatives; the WAL label is not tested.

### B-07: Chiral anomaly unlikely

**Internal evidence.** Comparing Figs. 2(b) and 2(c): at 8 K TMR is about -26 % and LMR about -11 % at 9 T; at 3 K LMR is about -16 % near 4 T; at 2 K TMR is negative and LMR positive (opposite signs). So the magnitudes are within a factor of about 2 above T_N, and not "comparable" at 2 K. A chiral-anomaly origin would make the LMR more negative than the TMR, with a strong angular dependence; here TMR is at least as negative as LMR above T_N, so the conclusion stands. The negative MR of both signs of geometry is also what the paper's cited alternatives (suppression of spin-disorder scattering) give. No angular scan from B parallel to I is shown for the negative MR.

**Strongest reading.** Negative MR appears in both geometries, with TMR at least as large as LMR above T_N, which disfavours a chiral-anomaly origin; "comparable magnitude" is loose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 2(c)
- **Would settle it:** MR at fixed field as a function of the angle between B and I.
- **Summary:** conclusion is reasonable, but the two geometries differ by a factor of about 2 above T_N and in sign at 2 K.

### B-08: Hall nonlinearity

- **Check.** Fig. 2(d): rho_xy at 2-8 K dips to about -0.4 mOhm cm near 0.7 T, changes sign near 1.5 T and reaches about 4.2 mOhm cm at 9 T; the curves at 30-70 K show a smaller dip; 120 K is almost linear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(d) shows a negative low-field Hall signal turning positive, strongest at low temperature.

### B-09: Multiband transport with electron and hole pockets

**Internal evidence.** The nonlinear ρ_xy with a sign change is shown (B-08). M(B) is not shown at 30 K (Fig. 1c stops at 8 K), but at 30 K, far above T_N and the exchange scale, a paramagnet is expected to be close to linear at low field, so an anomalous Hall term proportional to M would not produce the pronounced curvature seen in the 30 K curve (Fig. 2d); a two-carrier Hall response at 30-50 K is therefore reasonably supported (an inference, not a measurement). At 2-8 K the dip lies in the field range of the steep M(B) rise and the 0.8 T metamagnetic anomaly (Fig. 1c), where an anomalous Hall term, known for the DyPtBi and DyPdBi relatives the paper cites [21, 25-27] in its Introduction, is not excluded; no M(B) scaling is attempted. The assignment "hole and electron" is made through two- or three-band fits whose parameters evolve erratically with T (Fig. S3f: n_e 7.5 x 10^16, 2 x 10^17, 4 x 10^16, 1.4 x 10^17 cm^-3 at 4, 8, 30, 50 K) and, at 2 K, are inconsistent with the measured sigma_xx (B-11).

**Literature.** Multiband Hall analyses of RPtBi are standard [17, 19, 30]; they are cited as background.

**Alternatives.** An anomalous Hall contribution at T <= 8 K; two hole bands of different mobility would give nonlinearity but not a sign change, so a sign change favours an electron-like contribution, unless the anomalous term is negative.

**Standard practice.** Fitting rho_xx and rho_xy together, checking sigma_xx(0) = e sum n_i mu_i, showing the fit stability, and separating the anomalous term from M(B) (P-23, P-24, P-10).

**Strongest reading.** Carriers of at least two types with different mobilities contribute to the Hall response at 8-50 K; the carrier signs, band number and parameters at 2-4 K are model dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2(d), Figs. S3(a)-(f), Fig. 1(c); paper: SI p. 14
- **Would settle it:** a joint fit of rho_xx(B) and rho_xy(B), with M(B) subtracted as an anomalous term, at each temperature, or quantum oscillations.
- **Summary:** nonlinear Hall effect is clear at 30 K and above T_N; electron and hole pockets at 2 K rest on unconstrained fits.

### B-10: Three-band description at 2 K

**Internal evidence.** Fig. S3(a) shows an adequate fit curve through sigma_xy at 2 K with six free parameters (three n_i, three mu_i), no goodness of fit, no comparison with a two-band model beyond the statement that it "could not be fitted", and no constraint from sigma_xx. The fit is to sigma_xy only. A six-parameter model fitted to a single smooth curve with one wiggle is not expected to fail; "best described" is not tested against alternatives such as a two-band model plus an anomalous Hall term.

**Alternatives.** Two bands plus an anomalous-Hall term in the AFM state, with the TMR "anomalous behaviour in this field range" that the SI cites as the reason for failure of the two-band fit (SI p. 14), which is itself a sign that the semiclassical model is not describing the data at 2 K.

**Strongest reading.** A three-band formula can reproduce the 2 K sigma_xy; it is not shown to be the best or physically meaningful description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. S3(a); paper: SI p. 14
- **Would settle it:** the joint rho_xx/rho_xy fit with parameter uncertainties and an information criterion against the two-band-plus-AHE alternative.
- **Summary:** the six-parameter fit follows the curve but is neither constrained by sigma_xx nor compared with alternatives.

### B-11: Three-band parameters at 2 K

**Internal evidence.** In the model the paper defines (Eq. 2 of the SI), the zero-field conductivity is sigma_xx(0) = e sum n_i mu_i. With the printed values: n_h1 mu_h1 = 8.98 x 10^20, n_h2 mu_h2 = 4.49 x 10^21, n_e mu_e = 4.20 x 10^21 (cm^-1 V^-1 s^-1), sum 9.58 x 10^21, so sigma_xx(0) = 1.536 x 10^3 S/cm (0.65 mOhm cm). Fig. 2(a) gives rho(2 K, 0 T) of about 4.3 mOhm cm, i.e. 2.3 x 10^2 S/cm, a factor of 6.6 lower; even rho at 5 K (6.7 mOhm cm, from Fig. 5a) is 10 times higher. The disagreement is far outside the reading uncertainty of the plot. At 4-50 K the same check gives ratios of 1.5-2.2 (B-12). The net hole density 1.54 x 10^18 cm^-3 agrees with the 9 T Hall slope (about 1.3 x 10^18 cm^-3), so the densities are plausible and the mobilities, or one of the mobility-density pairs, are not constrained by sigma_xx.

**Alternatives.** The fit may have been made with a field-dependent or extra background, which the SI does not state; the quoted values are presented as "carrier concentration" and "mobilities" of Fermi pockets.

**Strongest reading.** The values describe sigma_xy(B) at 2 K but cannot all be the carrier densities and mobilities of the same three bands that carry sigma_xx.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: SI p. 14 (values); paper: Fig. 2(a) (rho at 2 K); paper: Fig. 5(a)
- **Would settle it:** the fit residuals for the joint sigma_xx and sigma_xy fit, or the raw rho_xx(B), rho_xy(B) data at 2 K.
- **Summary:** the printed n and mu give sigma_xx(0) of 1.5 x 10^3 S/cm against a measured 2.3 x 10^2 S/cm.

### B-12: Two-band fits at 4-50 K

**Internal evidence.** Figs. S3(b)-(e) show good fits by eye at 4, 8, 30 and 50 K (the text "450 K" is a typo for 4-50 K). Fig. S3(f) gives: n_h about 1.1, 1.3, 8.0, 4.0 x 10^18 cm^-3 and n_e about 7.5 x 10^16, 2 x 10^17, 4 x 10^16, 1.4 x 10^17 cm^-3 at 4, 8, 30, 50 K (+/- 10-15 %), mu_h about 1200, 1250, 150, 350 and mu_e about 5500, 3600, 2400, 2100 cm^2 V^-1 s^-1: n_e is non-monotonic by a factor of 5, n_h jumps by a factor of 6 between 8 and 30 K, mu_h falls by a factor of 8. The same sigma_xx(0) check gives 278, 376, 208, 271 S/cm against measured values of about 180 (4 K, from Fig. 3), 120 (30 K) and 125 (50 K) S/cm (ratio 1.5-2.2, B-11). These are not the smooth temperature evolution expected for thermally evolving pockets, and no fit uncertainties are given.

**Strongest reading.** Two-band formulas fit sigma_xy by eye at 4-50 K; the parameter values are poorly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(b)-(f)
- **Would settle it:** parameter uncertainties from a joint fit, or a mobility spectrum.
- **Summary:** fits look adequate, but the parameters jump and miss sigma_xx by a factor of 1.5-2.2.

### B-13: Hall evolution corroborates Fermi-surface reconstruction

**Internal evidence.** The "evolution" is a change of model order from three bands at 2 K to two bands at 4-50 K, and 2 K is below T_N = 2.2 K while 4 K is above. Between those two fits n_e changes from 9.2 x 10^17 to 7.5 x 10^16 cm^-3 (a factor of 12) and the number of bands changes; the 2 K fit does not meet the sigma_xx constraint (B-11). A change in the number of fitted components across T_N reflects the choice of model, which is not tested; it is not a measurement of the Fermi surface (no quantum oscillations, ARPES or other probe of pockets). The 4 T feature, to which the reconstruction is tied, also appears at 4 K above T_N (C-04).

**Literature.** The idea is borrowed from [43] and [44], which propose reconstruction as a possibility for field-polarized magnets (see F-01).

**Alternatives.** Anomalous Hall contribution in the AFM state; fit degeneracy of multiband Hall fits; change of magnetic scattering at T_N.

**Strongest reading.** The Hall data are compatible with, but do not test, a change in carrier pockets between 2 and 4 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-11
- **Basis:** paper: SI p. 14, Fig. S3(a), (f); paper: Fig. 2(a)
- **Would settle it:** Shubnikov-de Haas or ARPES / optical spectra across T_N and field; a joint fit at 2, 2.5, 3 K.
- **Summary:** a three-band versus two-band choice across T_N is not evidence for a reconstruction.

### B-14: High-temperature MR from semiclassical multiband transport

**Check.** Only 300 K (TMR about +10 % at 9 T) and, weakly, 100 K (about +2 %) show positive MR. The paper does not compute the MR from the Hall-fit parameters, which it could; and at 30-50 K, where the Hall fits are made, the measured TMR is strongly negative (-14 % at 50 K), so the semiclassical model cannot be the whole story there. A positive non-saturating MR at room temperature is standard.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 2(d)
- **Would settle it:** compute MR from the fitted n_i and mu_i at 300 K and 100 K and overlay.
- **Summary:** asserted without a calculation; plausible at 300 K only.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-09, B-13 (used in F-01 and F-03)
- Registry changes made in this phase: B-01 changed to headline: no (settled above, registry updated).
