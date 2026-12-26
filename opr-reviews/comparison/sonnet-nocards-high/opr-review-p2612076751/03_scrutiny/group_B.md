# Group B: Electrical transport

### B-01: rho(T) maximum near 30 K

**Check.** Fig. 2(a): rho at 0 T rises from about 4.5 mOhm cm at 300 K to a maximum of about 8.4 mOhm cm at roughly 35-40 K and drops to about 4.2 mOhm cm at 2 K. The maximum is stated as 'around 30 K' and elsewhere (sigma_dc minimum) as 35 K; the figure agrees with 35 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Semiconductor-like resistivity

**Check.** Resistivity increases on cooling only between 300 K and about 35 K, by a factor of about 1.9; below 35 K it decreases by a factor of about 2, a metallic-like trend (also Fig. 5a, sigma_dc up below 35 K). No activation fit is given. The statement holds for the high-temperature regime only; 'semiconductor-like' without the qualifier overstates.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** An Arrhenius or variable-range fit over a stated range.

### B-03: Crossover between thermal activation and small Fermi pockets

**Claim (verbatim).** "Such behavior is commonly observed in low-carrier HH compounds and reflects a crossover between thermally activated carriers at high temperatures and metallic transport associated with small Fermi pockets at low temperatures." (Sec. III.B, p. 4)

**Internal evidence.** No fit of rho(T) or Hall n(T) is shown. Two numbers in the paper itself point the other way. Fig. 5(b): the Drude plasma frequency, which scales as sqrt(n/m*), rises on cooling from about 150 meV at 295 K to 180 meV at 5 K (omega_p^2 up by 44%), whereas thermal activation would make the carrier weight fall on cooling. Fig. S3(f): the fitted hole density is 1.2e18 cm^-3 at 4 K, 8e18 at 30 K and 4e18 at 50 K, not monotonic. The authors also note that CEF scattering may contribute (Sec. III.B).

**Literature.** The cited precedent for this reading is not given in this sentence.

**Alternatives.** Temperature-dependent scattering (spin-disorder and CEF scattering, which the paper mentions), a mobility change, or an effective-mass change could produce the same rho(T) without thermal activation.

**Standard practice.** A gap or activation energy extracted over a stated temperature range, compared with Hall density, would normally back this reading.

**Strongest reading.** rho(T) has a maximum near 35 K; the paper does not show that thermal activation of carriers causes it, and its own optical weight trend runs against it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); Fig. S3(f)
- **Would settle it:** Hall n(T) from 4 to 300 K with an activation fit, compared with the optical Drude weight.

### B-04: MR rises to about 1 T, falls, then turns up above about 4 T

**Check.** Fig. 2(b), 2 K: TMR peaks at about +14% near 0.8 T, falls to about -10% near 4 T and rises to about -2% at 9 T. Fig. 2(c), 2 K: LMR peaks near +9%, has its minimum near 3 T and rises to about +27% at 9 T; 2.5 K shows a smaller upturn. The upturn is not present in TMR at 4 K and above (monotonic to -27%), so it is confined to 2-2.5 K, at or just below TN. The statement 'near the ordering temperature' fits.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: TMR negative and LMR positive to 9 T at 2 K

**Check.** At 2 K the TMR curve ends near -2% at 9 T (Fig. 2b) and the LMR curve ends near +27% (Fig. 2c), positive from its minimum of about +1.5% at 3 T. 'Nearly 30%' is a little generous (about 27%).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: MR above TN, and orbital MR at room temperature

**Check.** Above TN both TMR and LMR show a low-field rise then negative MR (TMR about -25% at 4-20 K, -14% at 50 K; LMR about -16% at 4 K, -11% at 15 K, -5% at 50 K). At 300 K the TMR is positive and rising with field (about +10% at 9 T), at 100 K about +2%. The text says the negative MR 'nearly vanishes' at 300 K, and the plot shows positive MR instead, as the sentence then says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Low-field cusp attributed to weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; Fig. S2, Eq. S1)

**Internal evidence.** Fig. S2 fits delta sigma_xx at 2, 4, 8 and 15 K using four field points each (0.1-0.4 T) and two free parameters per curve (prefactor alpha and phase-coherence length), so four points per curve cannot test the form. The fitted alpha is about 1e6, not a count of conducting channels in any plausible sample; the paper says only that large values 'have been attributed to bulk conduction channels'. The fit window (below 0.5 T) lies where the MR is rising to its maximum at about 0.8-1 T, the same field as the metamagnetic anomaly (A-06). The reported Lphi falls from about 100 nm to 47 nm between 2 and 15 K (four points).

**Literature.** Refs. [6] and [29] are cited as precedent. The HoPdBi paper [C-005] reports WAL in weak fields for its crystals, so the precedent exists; it does not show that the DyPtSb cusp is WAL.

**Alternatives.** A positive-MR cusp at low field in a magnetically ordered system also arises from field suppression of spin fluctuations or from antiferromagnetic domain and spin-flop effects at about 1 T. HLN is a two-dimensional formula applied here with a bulk prefactor.

**Standard practice.** WAL claims are tested with the magnetic-field-angle dependence of the cusp (only the perpendicular component matters for 2D), with the fit over a window that does not include the magnetic scale, and with several samples.

**Strongest reading.** A cusp-like low-field MR exists; its assignment to WAL rests on four-point fits and is not distinguished from magnetic origins.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; Sec. S2; C-005
- **Would settle it:** Angle dependence of the cusp and a fit including the magnetization-related term, over a window below the metamagnetic field.

### B-08: Chiral anomaly unlikely to cause negative MR

**Claim (verbatim).** "In DyPtSb, negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin." (Sec. III.B, p. 4-5; Figs. 2(b), 2(c))

**Internal evidence.** Reading Figs. 2(b,c): at 4 K TMR is about -27% and LMR about -16%; at 8 K about -26% and -14%; at 30 K about -28% and -11%. A chiral-anomaly contribution is expected to appear for B parallel to I and not for B perpendicular to I, so a negative TMR as large as or larger than the LMR argues against a chiral-anomaly origin of most of the negative MR. 'Comparable' holds within a factor of two. At 2 K the two differ strongly at high field (TMR about -2%, LMR about +27% at 9 T), so the comparison holds at 4 K and above.

**Literature.** Refs. [3, 19, 20] concern chiral-anomaly MR in RPtBi; not needed for this argument.

**Alternatives.** Current jetting or contact misalignment can make a transverse measurement pick up a longitudinal contribution; for a magnetically ordered conductor, suppression of spin-disorder scattering gives negative MR in all geometries, which fits what is seen.

**Standard practice.** A chiral anomaly claim is normally tested with the angle dependence between B and I and with sample geometry controls; here the claim is only that it is unlikely, which the geometry comparison supports.

**Strongest reading.** The negative MR is not specific to B parallel to I, so a dominant chiral-anomaly origin is unlikely.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 2(c)

### B-09: MR upturn taken to indicate Fermi-surface modification

**Claim (verbatim).** "This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field, as previously discussed for other rare-earth-based intermetallics [43, 44]." (Sec. III.B, p. 5)

**Internal evidence.** The only evidence is the MR upturn above about 4 T at 2-2.5 K. The sentence before it says the upturn is unexpected because spin-disorder scattering 'should be substantially reduced once the moments become polarized'; but M at 7 T is about 5.7 muB and still rising (A-05), so polarization is not established, and the sample at 2 K may already be out of the AFM state at fields of 1-3 T (A-09). No Fermi-surface quantity (quantum oscillations, Hall at fixed field, ARPES, calculated Fermi surface) is shown; the paper says the Fermi-surface evolution is 'beyond the scope of the present work'.

**Literature.** Refs. [43] and [44] are cited as precedent; I could not obtain their full text, so what they show for their own materials is not checked here.

**Alternatives.** (a) Classical orbital MR: with the authors' own Hall mobilities up to 4571 cm^2 V^-1 s^-1 (S3), mu B reaches about 4 at 9 T, so a positive orbital term must grow once the negative spin-scattering term saturates, which gives an upturn without any change of the Fermi surface. (b) Magnetization-direction or CEF-driven changes of the scattering. (c) A change of magnetic state across 3-4 T. The paper does not separate these.

**Standard practice.** A claim of field-induced Fermi-surface change normally rests on a direct probe or on a quantitative decomposition of MR into magnetization-related and orbital parts.

**Strongest reading.** The MR has a minimum near 3-4 T at 2-2.5 K; the data do not distinguish a Fermi-surface change from the return of orbital MR.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b,c); Sec. III.B; Fig. 1(c)
- **Would settle it:** Quantum-oscillation or high-field Hall data across 4 T, or a joint fit of MR with a magnetization-driven negative term plus a multiband orbital term.

### B-10: Hall resistivity nonlinear, sign change at low field

**Check.** Fig. 2(d) and its inset: rho_xy dips to about -0.4 mOhm cm near 0.5-0.8 T and then rises with positive slope to about +4.2 mOhm cm at 9 T at 2-8 K; the dip is also seen at 30 K, and the curves become nearly linear at 70-120 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-11: Hall nonlinearity indicates multiple carrier types

**Claim (verbatim).** "The pronounced nonlinearity of ρxy(B) at low temperatures points to the presence of multiple carrier types with different mobilities." (Abstract; Secs. III.B, V; Fig. 2(d))

**Internal evidence.** The nonlinearity and its sign change are real (B-10) and are a standard signature of electron and hole conduction. But the Hall dip is at 0.5-0.8 T, the same field as the 0.8 T metamagnetic anomaly (A-06), where M(B) changes fastest, and it is about as deep at 30 K (Fig. 2d, about -0.5 mOhm cm) as at 2 K (about -0.4), above TN, where a magnetization-driven Hall term would still be present. The introduction cites half-Heusler antiferromagnets with large anomalous Hall effects ([21], [23], [25]), and no anomalous Hall term is included in any fit. Sec. V says the nonlinear Hall response 'clearly shows that both electron- and hole-like carriers participate'; that is stronger than the data support.

**Literature.** The multiband reading is consistent with the usual interpretation in half-Heusler semimetals. The same compounds the paper cites show anomalous Hall contributions; DyPtBi is the nearest relative (refs. [21], [25]).

**Alternatives.** An anomalous Hall contribution proportional to magnetization, and field-dependent scattering from the magnetic subsystem, both produce nonlinear, sign-changing Hall curves. A paramagnetic AHE can exist above TN, consistent with the dip at 30 K.

**Standard practice.** Multiband Hall analysis in a magnetic material normally includes an M-proportional term (using measured M), joint fits of rho_xx and rho_xy, and a non-magnetic analogue as control (checklist P-22, P-6). None was done.

**Strongest reading.** The Hall data are consistent with two or more carrier types; they do not require them, because an anomalous Hall term at the metamagnetic field is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Fig. 1(c); Fig. S3
- **Would settle it:** Joint fit of rho_xx(B) and rho_xy(B) with an M(B)-proportional term, and Hall data on a non-magnetic isostructural crystal (for example LuPtSb).

### B-12: Three-band fit at 2 K with quoted densities and mobilities

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket." (Sec. III.B, p. 5; Sec. S3, Fig. S3)

**Internal evidence.** Recomputing from the paper's own parameters: sigma(B=0) = e sum(n_i mu_i) = 1.5e5 S/m, i.e. rho(0) = 0.65 mOhm cm, while Fig. 2(a) gives rho(2 K, 0 T) of about 4.3 mOhm cm (sigma = 2.3e4 S/m), a factor of 6.7. The same parameters give rho_xx(9 T) of 4.0 mOhm cm, an MR of +520%, against the measured TMR of about -2% at 2 K, and rho_xy(9 T) = 2.1 mOhm cm against the measured 4.2. The fit therefore reproduces sigma_xy(B) (10.1 kS/m at 9 T, matching Fig. S3a) but not rho_xx or rho_xy. It fits sigma_xy alone with six free parameters on one curve, no parameter uncertainties or goodness-of-fit are given, and the reason for rejecting a two-band model ('TMR at this temperature shows anomalous behavior') is not a statistical test.

**Literature.** Not needed.

**Alternatives.** Field-dependent scattering (the negative MR the authors discuss) or an anomalous Hall term breaks the constant-mobility Drude form; either could let a three-band curve pass through sigma_xy without the parameters being physical.

**Standard practice.** Constant-mobility multiband parameters must reproduce zero-field conductivity and the MR; fits are made to both tensor components with uncertainties (P-22, P-23).

**Strongest reading.** A three-band curve can be drawn through sigma_xy(B) at 2 K, but the quoted densities and mobilities do not describe the measured zero-field resistivity or MR.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S3 parameters versus Fig. 2(a) and Fig. 2(b)
- **Would settle it:** A simultaneous fit of rho_xx(B) and rho_xy(B) (or sigma_xx and sigma_xy) with uncertainties, including a magnetization term.

### B-13: Hall fits corroborate Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B, p. 5; Sec. S3)

**Internal evidence.** The inference is that three bands are needed at 2 K and two at 4 K and above. No goodness-of-fit comparison is shown. The 4-50 K parameters in Fig. S3(f) change non-monotonically: n_h is about 1.2e18, 1.2e18, 8e18, 4e18 cm^-3 at 4, 8, 30, 50 K; n_e is plotted in units of 1e16 cm^-3 (about 3 to 20 times 1e16) whereas n_e at 2 K is 9.18e17, a jump of a factor 5-30; mu_h goes from about 1200 to 160 cm^2 V^-1 s^-1 and back to 330. Such behavior suggests poorly constrained fits rather than a smooth evolution of pockets. 2 K is below TN and 4 K above; a change of band count across TN is the authors' reading.

**Literature.** Not needed.

**Alternatives.** Model selection by fit quality when parameters are degenerate; an anomalous Hall term that vanishes above TN or changes with M; field-dependent scattering.

**Standard practice.** A change in carrier-pocket number should be shown by an information criterion or by independent probes (quantum oscillations).

**Strongest reading.** The 2 K Hall curve was fitted with three bands and the 4-50 K curves with two; this does not show that the Fermi surface changes.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** paper: Fig. S3(f); Sec. S3
- **Would settle it:** Parameter uncertainties and a model-comparison statistic, plus quantum-oscillation data across TN.

### B-14: Carrier densities of order 1e18 cm^-3, mobilities of order 1e3

**Check.** Independent single-band check from Fig. 2(d): rho_xy(9 T, 2 K) is about 4.2 mOhm cm, giving n = B/(e rho_xy) = 1.3e18 cm^-3, and a Hall mobility R_H/rho = 1100 cm^2 V^-1 s^-1 (rho of about 4.3 mOhm cm). The S3 fit values are of the same order (but see B-12 for their reliability), and the Drude weight (180 meV) with n of about 3e18 cm^-3 gives m* of about 0.1 m_e, plausible. The order of magnitude of n (a semimetal) therefore stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-11, B-12 (used by D-11, F-01); B-04 (C-07, C-08)
- Registry changes made in this phase: none

