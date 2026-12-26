# Phase 3: Scrutiny, Group B: Electrical transport and Hall analysis

### B-01: Shape of rho(T)

**Check.** Fig. 2(a) shows rho rising on cooling from 300 K, a broad maximum near 30 K and a decrease below, in 0, 3 and 8 T; the text describes it correctly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: "Semiconductor-like" resistivity

**Check.** Only the range from 300 K to about 30 K is semiconductor-like (resistivity rising on cooling); below 30 K the resistivity decreases down to 2 K, which the paper itself calls metallic transport. No activation energy is extracted, and the rise on cooling is modest. The abstract omits the low-temperature behaviour. The narrower statement that holds: semiconductor-like above about 30 K, metallic-like below.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Activation or two-channel fit of rho(T) with uncertainties.

### B-03: Crossover explanation of rho(T)

**Check.** The activated-plus-metallic picture is conventional for low-carrier half-Heuslers but not tested here: no two-channel fit and no independent n(T) comparison. The paper itself adds CEF scattering as a contributor, and the maximum at 30 K lies between T_N and the Schottky hump (8 K); magnetic scattering is an equally ordinary cause. The Hall fits give hole density of order 1e18 cm^-3 from 4 to 50 K (Fig. S3(f)), which does not show activation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Fit of rho(T) with an activated plus metallic channel plus a magnetic term, using Hall densities.

### B-04: MR upturn above about 4 T

**Check.** Fig. 2(b) shows the 2 K TMR at about -10% near 4 T rising to about -3% at 9 T, and Fig. 2(c) the 2 K LMR rising above 3.5 T to +27% at 9 T. The 4 K TMR (about -28%) has no upturn. The statement refers to the lowest temperature, as the text says ("near the antiferromagnetic ordering temperature").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Chiral anomaly unlikely

**Claim (verbatim).** "In DyPtSb, negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin." (Sec. III.B, p. 4-5; Fig. 2(b), 2(c))

**Internal evidence.** At 2 K the TMR stays negative to 9 T (about -3%) while the LMR is positive and reaches +27% at 9 T (Fig. 2(b),(c)), so "comparable magnitude" does not hold at the lowest temperature. Above T_N the paper states and the curves show similar TMR and LMR. The reasoning (negative MR present for B perpendicular to I) is the usual argument against a chiral-anomaly origin.

**Literature.** No source is cited for the argument. The standard criterion (chiral-anomaly MR is negative only for B parallel E and disappears for B perpendicular) is textbook-level; recalled, not opened here.

**Alternatives.** Spin-disorder scattering suppressed by field and a trivial band structure (the paper's own MBJGGA result, E-02) both explain isotropic negative MR without a chiral anomaly.

**Standard practice.** Standard practice is a full angular scan between B parallel and perpendicular to I, with a narrow-angle peak; the AMR data of Sec. III.C are not used for this.

**Strongest reading.** Above T_N the negative MR is similar for TMR and LMR, which argues against a chiral-anomaly origin there; at 2 K it is not comparable.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c); paper: Sec. III.B, p. 4-5
- **Would settle it:** Angular scan from B parallel to B perpendicular to I at fixed field at 4 K.

### B-06: The high-field upturn is "unexpected"

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized." (Sec. III.B, p. 5; Fig. 2(b))

**Internal evidence.** The paper's own mobilities in SM S3 (7e2 to 4.6e3 cm^2/Vs) give mu*B from about 0.6 to 4 at 9 T, so classical orbital magnetoresistance is expected to grow substantially at high field. With the 2 K three-band parameters the model predicts about +520% at 9 T (07_verification, calculation 2); with the 4 K two-band values (read from Fig. S3(f)) about +44%. Measured: -3% and -27%. An upturn from orbital MR once the negative spin-disorder term saturates is therefore expected, not unexpected.

**Literature.** No source is cited for the premise.

**Alternatives.** Orbital MR on top of a saturating negative spin-disorder term (Fig. 2(b), 4 K plateau at -28%) gives an upturn without any change of the Fermi surface; the paper does not exclude it.

**Standard practice.** A careful test would fit sigma_xx(B) and sigma_xy(B) with one parameter set plus a magnetic term (P-23, P-26). Not done.

**Strongest reading.** The upturn is observed; calling it unexpected for spin-disorder reasons alone ignores orbital MR, which the paper's own mobilities make large.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S3, SM p. 4 (mobilities); paper: Fig. 2(b)
- **Would settle it:** Joint fit of sigma_xx(B) and sigma_xy(B) at 2 and 4 K including a negative magnetic-scattering term.

### B-07: Weak antilocalization from the low-field cusp

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; Sec. S2, Fig. S2)

**Internal evidence.** Fig. S2 fits Delta sigma_xx up to 0.4 T at 2, 4, 8 and 15 K with four points per temperature; the HLN prefactor is "of the order of 10^6" with no units and is read as a number of channels (SM p. 3). The fit range approaches the metamagnetic field of 0.8 T and the MR maximum near 1 T, and the low-field maximum persists in the TMR up to about 30 K (Fig. 2(b)), where a quantum-interference origin is less likely.

**Literature.** Ref. [6] (HoPdBi) uses the same HLN fit to sheet conductivity and finds alpha of order 1e4, which it also attributes to bulk contributions [C-011]. A source on HLN in thin films notes that bulk-band contributions make the WAL origin ambiguous [C-027] (abstract only).

**Alternatives.** Low-field magnetic scattering (paramagnetic Dy moments and the 0.8 T metamagnetic step) and classical orbital MR give a similar cusp. The paper does not exclude these (P-40).

**Standard practice.** The HLN form is two-dimensional with alpha of order one half per channel (P-39). A bulk crystal needs a stated thickness normalisation, a 3D treatment, and the angle dependence of the cusp. None is given.

**Strongest reading.** A low-field MR cusp exists; a weak-antilocalization origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S2, SM p. 3; paper: Fig. S2; C-011; C-027
- **Would settle it:** Angle-dependent low-field MR and a fit with stated units, thickness normalisation and a magnetic-scattering term.

### B-08: Nonlinear Hall curves

**Check.** Fig. 2(d) shows rho_xy negative below about 0.7 T at 2 to 8 K with a positive slope at high field, as described; the inset shows the low-field region.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: Nonlinear Hall effect as multiband transport

**Claim (verbatim).** "Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets." (Abstract; Sec. III.B, p. 5; Fig. 2(d), Fig. S3)

**Internal evidence.** Fig. 2(d) shows the sign change of rho_xy at 2 to 8 K and a roughly linear curve above 50 to 70 K. A sign change implies hole and electron contributions only in a purely ordinary multiband picture. The paper does not consider an anomalous Hall term, although the compound has large Dy moments, a metamagnetic step at 0.8 T and the sister compounds show a large anomalous Hall effect [C-014], [C-018]; the nonlinear part also weakens as temperature rises, as a magnetisation-driven term would. Fits use sigma_xy only (B-10, B-11).

**Literature.** Ref. [25] (DyPtBi) reports field-induced magnetic transitions at 1.4 T and 3.7 T and a giant anomalous Hall effect in the antiferromagnetic phase [C-014]; a general review of the anomalous Hall effect describes intrinsic and extrinsic contributions in magnetic metals [C-026].

**Alternatives.** Anomalous Hall contribution from magnetisation (Brillouin-like temperature dependence), magnetic-field-induced changes of scattering, or classical two-band behaviour. The data do not discriminate.

**Standard practice.** Separating an anomalous term needs M(B) at the same temperatures and a fit of rho_xy = R0*B + Rs*M (P-24). Not done.

**Strongest reading.** The nonlinear Hall curve is consistent with more than one carrier type; the identification of separate hole and electron pockets with these densities is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-014; C-026; paper: Sec. S3
- **Would settle it:** Hall data with M(B) at the same temperatures to separate an anomalous term, with a joint sigma_xx and sigma_xy fit.

### B-10: Three-band fit at 2 K, two-band fit at 4-50 K

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket. In contrast, for temperatures ranging from 450 K, σxy can be adequately fitted using a two-band model comprising one hole-type and one electron-type pocket." (Sec. III.B, p. 5; Sec. S3, Fig. S3(a)-(e))

**Internal evidence.** Fig. S3(a)-(e) show fits of sigma_xy only. The two-band model "could not be fitted" at 2 K "because TMR at this temperature shows anomalous behavior" (SM p. 4): the model is chosen by its fit to sigma_xy, with six free parameters for three bands and no fit statistic, uncertainty or comparison criterion (P-21, P-23). The text says the three-band model is "best"; no comparison with the two-band fit's residuals is shown. The jump of the electron density from about 7e16 (4 K, Fig. S3(f)) to 9.2e17 cm^-3 (2 K) is a change of model, not a measured evolution.

**Literature.** None needed.

**Alternatives.** A field-dependent magnetisation term or a field-dependent Fermi surface (which the paper itself invokes) both violate the field-independent parameters assumed by Eq. S2 (P-25).

**Standard practice.** Standard practice fits sigma_xx and sigma_xy together with one parameter set, gives uncertainties and tests whether an extra band is needed.

**Strongest reading.** A three-band expression can reproduce the 2 K sigma_xy; that it is the best description is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S3, SM p. 4; paper: Fig. S3
- **Would settle it:** Joint sigma_xx/sigma_xy fits with uncertainties and a model comparison.

### B-11: Three-band parameters at 2 K

**Claim (verbatim).** "carrier concentration nh1 = 1.3×1018 cm−3 , nh2 = 1.16×1018 cm−3 , ne = 9.18×1017 cm−3 and mobilities µh1 = 691 cm2 V−1 s−1 , µh2 = 3873 cm2 V−1 s−1 , µe = 4571 cm2 V−1 s−1 ." (Sec. S3, SM p. 4)

**Internal evidence.** With the printed parameters the semiclassical model gives zero-field conductivity e*sum(n_i*mu_i) = 1.54e3 S/cm (rho = 0.65 mOhm cm). The measured rho(2 K) is about 4.3 mOhm cm (Fig. 2(a)), i.e. about 2.3e2 S/cm: a factor of about 6.6. The same parameters give MR(9 T) of about +520% and rho_xy(9 T) = 2.1 mOhm cm; measured MR is about -3% and rho_xy about 4.2 mOhm cm (Fig. 2(b),(d)). Only sigma_xy at 9 T (101 S/cm, Fig. S3(a)) is reproduced. Eq. (3) gives 133 S/cm at 5 K (Fig. 5(a)), close to the transport value of about 150 S/cm, so a geometry-factor error of 6.6 is not plausible. For the 4 K and 8 K two-band values (read from Fig. S3(f), approximate), sigma(0) is about 295 and 376 S/cm against about 150 S/cm (rho(4 K) of about 6.7 mOhm cm, Fig. 2(a)) and about 130 S/cm (Fig. 5(a)) measured.

**Literature.** None needed; the check is arithmetic on the paper's numbers (07_verification, calculations 1 and 2).

**Alternatives.** Degenerate fit: the sigma_xy shape fixes n*mu^2 combinations, not n and mu separately; extra carriers with small mobility and the anomalous Hall term can make the quoted n and mu unphysical.

**Standard practice.** Quoted fit parameters should reproduce the zero-field resistivity (P-16, P-23).

**Strongest reading.** The printed set reproduces sigma_xy(B) but cannot be the carrier densities and mobilities of a sample with rho(2 K) of 4.3 mOhm cm.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S3, SM p. 4 (parameters); paper: Fig. 2(a); paper: Fig. 2(b); paper: Fig. 2(d)
- **Would settle it:** Report fit parameters with uncertainties from a joint fit of rho_xx(B) and rho_xy(B) at 2 K.

### B-12: High-temperature MR from multiband transport

**Check.** No fit of the magnetoresistance is shown. Two-band Hall fits exist only for 4-50 K, whereas positive TMR appears only at 100 K and above (Fig. 2(b)), where the Hall curve is nearly linear and no multiband parameters are given. At 4 and 8 K the Hall-fit parameters predict a large positive MR (about +44% and +88% at 9 T) against measured negative values.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Predict MR(B) at 100-300 K from two-band parameters fitted to Hall data at those temperatures.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-09, B-10, B-11
- Registry changes made in this phase: none
