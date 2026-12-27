# Group C: Hall effect and carrier analysis

Re-read before this group: Sec. III.B (Hall paragraphs), Sec. III.D (carrier summary), Sec. V, Fig. 2(d) (digitized), SI S3 and Fig. S3 (rendered at 300 dpi).

Reviewer calculations used below (1 mOhm cm = 10^-5 Ohm m; e = 1.602 x 10^-19 C):

- Single-band slope estimates from Fig. 2(d): at 120 K, rho_xy(8.8 T) = 3.55 mOhm cm gives R_H = 4.0 x 10^-6 m^3/C, n = 1/(e R_H) = 1.5 x 10^18 cm^-3, and with rho_xx(120 K) = 6.05 mOhm cm, mu_H = R_H/rho = 670 cm^2 V^-1 s^-1. At 2 K the high-field slope (3-8.8 T) is 0.48 mOhm cm/T, so n = 1.3 x 10^18 cm^-3 and mu = 1100 cm^2 V^-1 s^-1.
- Zero-field conductivity implied by the fitted carriers, sigma_0 = e sum(n_i mu_i): 2 K (three-band values in SI S3) 1530 S/cm, against 1/rho(2 K) = 230 S/cm measured (factor 6.7); 4 K (Fig. S3(f): n_h 1.2 x 10^18, mu_h 1200; n_e 7.5 x 10^16, mu_e 5500) 300 S/cm against 160 S/cm; 30 K 210 against 120 S/cm; 50 K 270 against 123 S/cm.
- sigma_xy at about 9 T computed from Fig. 2 as rho_xy/(rho_xx^2 + rho_xy^2), with rho_xx(B) from Fig. 2(a),(b): 4 K 11 kS/m (Fig. S3(b) shows about 10); 8 K 9.0 kS/m (Fig. S3(c) about 9.5); 30 K 7.1 kS/m (Fig. S3(d) about 2.0); 50 K 5.6 kS/m (Fig. S3(e) about 0.43, axis labelled S m^-1). Two-band sigma_xy(9 T) from the Fig. S3(f) parameters: 4 K 10.2, 30 K 2.0, 50 K 4.5 kS/m.

### C-01: Nonlinear Hall signal

**Check.** Fig. 2(d) and its inset show rho_xy negative below about 1-1.5 T at 2-50 K, with a minimum of about -0.4 mOhm cm near 0.5-0.7 T, and positive, nearly linear at high field; the curvature fades with temperature. The observation is plain in the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Linear Hall response above 120 K

**Claim (verbatim).** "the Hall response becomes nearly linear above 120 K, indicating that the contribution from one type of carrier becomes dominant." (Sec. III.B)

**Internal evidence.** The highest temperature shown in Fig. 2(d) is 120 K, where rho_xy is linear; no data above 120 K are shown, so "above 120 K" is an extrapolation. The paper also gives the threshold as 50 K ("hole-dominated transport above 50 K", Sec. III.D) and 100 K ("nonlinear Hall response below about 100 K", Sec. V), whereas the 50 K and 70 K curves in Fig. 2(d) are still curved (P-16).

**Literature.** Not needed.

**Alternatives.** A linear rho_xy is also produced by two carrier types whose mobilities have become low enough that mu B << 1 at 9 T, without one type dominating; linearity alone does not decide.

**Standard practice.** Consistent threshold, data across the stated range.

**Strongest reading.** At 120 K rho_xy is linear and positive, consistent with hole-dominated transport there.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d) inset; Sec. III.D; Sec. V
- **Would settle it:** rho_xy(B) at 150-300 K and a single stated threshold.

### C-03: Multiband transport with hole and electron pockets

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets" (Abstract); "The nonlinear Hall response below about 100 K clearly shows that both electron- and hole-like carriers participate in the electrical transport." (Sec. V)

**Internal evidence.** The low-field negative and high-field positive slope of rho_xy (C-01) is the classic two-carrier signature: a minority of high-mobility electrons dominating sigma_xy at low field and holes at high field. The fits in Fig. S3 reproduce sigma_xy at all temperatures shown. However (P-25): the fitted carriers do not reproduce the measured zero-field conductivity (factor 1.7-2.2 too high at 4-50 K, 6.7 at 2 K; see calculations above), sigma_xx(B) was not fitted jointly, no parameter uncertainties are given, and at 30 K and 50 K the sigma_xy curves in Fig. S3(d),(e) disagree with those computed from Fig. 2 by factors of about 3.5 and 13. The qualitative inference survives; the quantitative pockets do not have a consistent basis.

**Literature.** For magnetic conductors the Hall resistivity contains an anomalous term, rho_xy = R0 B + Rs M [C-012]. The paper's introduction cites large anomalous Hall effects in DyPtBi and DyPdBi; in DyPtBi the anomalous Hall conductivity reaches 1540 S/cm in a field-induced phase [C-013], and in DyPdBi the Hall resistivity depends irregularly on field and temperature [C-014]. Yet the Hall analysis here does not include or exclude such a term (P-24).

**Alternatives.** An anomalous Hall term of sign opposite to R0 that follows M(B): M rises steeply below 1-2 T at 2-8 K and bends over at higher field (Fig. 1(c)), so R0 B + Rs M with Rs M < 0 gives a negative low-field slope and a positive high-field slope, the same shape as Fig. 2(d); its curvature would fade with temperature as M(B) becomes linear, as observed. Nothing in the paper excludes this. At 30-70 K, where M(B) is closer to linear, the remaining curvature favours more than one carrier type, but that is not quantified.

**Standard practice.** Joint fits of sigma_xx(B) and sigma_xy(B) constrained by sigma_xx(0); an M-proportional term tested at low temperature; uncertainties; a statement of the model-selection criterion (P-8, P-24, P-25).

**Strongest reading.** The Hall data show at least two contributions of opposite sign at low temperature, consistent with electron and hole carriers; an anomalous contribution from the Dy magnetization is not excluded below about 10 K, and the fitted pocket parameters are not internally consistent.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Fig. S3; Fig. 1(c); Fig. 2(a); C-012; C-013
- **Would settle it:** a joint fit of sigma_xx(B) and sigma_xy(B), including an Rs M term with the measured M(B), at 2-50 K, with parameter uncertainties.

### C-04: Carrier densities of order 10^18 and mobilities of order 10^3

**Check.** Independently of the fits, the high-field Hall slopes give n of 1.3-1.5 x 10^18 cm^-3 and mu_H of 670-1100 cm^2 V^-1 s^-1 at 2 and 120 K (calculations above), and the optical plasma frequency is compatible with n of about 2 x 10^18 cm^-3 for m* of about 0.1 m_e (Eq. 4 with omega_p = 180 meV gives n/m* = 2.6 x 10^55 m^-3 kg^-1). The fitted electron densities in Fig. S3(f) are lower (0.4-2 x 10^17 cm^-3), so the order-of-magnitude statement applies to the dominant holes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Three-band parameters at 2 K

**Claim (verbatim).** "This procedure reveals two hole-type pockets and one electron-type pocket with carrier concentration nh1 = 1.3×10^18 cm−3, nh2 = 1.16×10^18 cm−3, ne = 9.18×10^17 cm−3 and mobilities µh1 = 691 …, µh2 = 3873 …, µe = 4571 cm2V−1s−1." (SI S3)

**Internal evidence.** These parameters reproduce sigma_xy(9 T) = 10 kS/m (my evaluation of SI Eq. 2 gives 10.1 kS/m), but they imply sigma_xx(0) = e(1.3e18 x 691 + 1.16e18 x 3873 + 9.18e17 x 4571) = 1530 S/cm, i.e. rho_xx(0) = 0.65 mOhm cm, while the measured rho(2 K) is about 4.4 mOhm cm (Fig. 2(a); Fig. 5(a) transport point). The paper's own data are therefore inconsistent with the values at a factor of 6.7. Six parameters are fitted to one featureless curve, with no uncertainties (P-3, P-25).

**Literature.** Not needed: this follows from the same Drude model.

**Alternatives.** If an anomalous Hall term is present (C-03), the multiband fit absorbs it and the parameters lose their meaning.

**Standard practice.** Constrain by sigma_xx(0) or fit sigma_xx(B) jointly; report uncertainties and parameter correlations.

**Strongest reading.** A three-band expression can reproduce sigma_xy at 2 K; the particular densities and mobilities are not consistent with the measured resistivity.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S3 values; Fig. 2(a) at 2 K; Fig. 5(a)
- **Would settle it:** a fit constrained by sigma_xx(0) and sigma_xx(B) at 2 K, with uncertainties.

### C-06: Two-band fits at 4-50 K

**Claim (verbatim).** "In contrast, for temperatures ranging from 4–50 K, σxy can be adequately fitted using a two-band model comprising one hole-type and one electron-type pocket." (Sec. III.B)

**Internal evidence.** The fitted lines in Fig. S3(b)-(e) follow the plotted sigma_xy closely. But the plotted sigma_xy at 30 K and 50 K is not what rho_xy and rho_xx of Fig. 2 give (7.1 and 5.6 kS/m at 9 T computed, against about 2.0 and 0.43 kS/m plotted), and at 50 K the parameters of Fig. S3(f) give 4.5 kS/m, ten times the plotted curve; at 4 and 8 K all three agree. The fitted parameters at 4-50 K also overestimate sigma_xx(0) by 1.7-2.2 (P-16, P-17). n_h jumps from 1.3 x 10^18 (8 K) to 8 x 10^18 (30 K) and back to 4 x 10^18 cm^-3 (50 K) without comment.

**Literature.** Not needed.

**Alternatives.** An axis-scaling or unit error in Fig. S3(d),(e), or a different dataset; nothing in the paper says which.

**Standard practice.** As for C-05.

**Strongest reading.** At 4 and 8 K a two-band expression fits sigma_xy consistent with Fig. 2; at 30 and 50 K the plotted curves and parameters are not consistent with Fig. 2 and with each other.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(b)-(f); Fig. 2(a),(b),(d)
- **Would settle it:** the sigma_xy data at 30 and 50 K recomputed from the rho_xx and rho_xy actually measured, and joint fits with uncertainties.

### C-07: Fermi-surface reconstruction from the change of model

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B)

**Internal evidence.** The evidence is that a two-band model does not fit sigma_xy at 2 K while a three-band model does, and that two bands suffice at 4 K. The sigma_xy curves at 2 K and 4 K in Fig. S3(a),(b) have very similar shapes; no fit residuals, goodness-of-fit numbers or model-selection criterion are given, and a model with two more free parameters fits at least as well by construction (P-11, P-21, P-25). The 2 K three-band parameters do not reproduce rho_xx(0) (C-05). The paper's own explanation for the failure of the two-band fit, that "TMR at this temperature shows anomalous behavior", points to the magnetic state, not to a new pocket.

**Literature.** Not needed.

**Alternatives.** At 2 K (below TN, near the 0.8 T metamagnetic anomaly) the magnetization and any anomalous Hall term change most steeply (C-03); this would spoil a two-band fit without any change of the Fermi surface.

**Standard practice.** Quantitative model comparison (residuals, information criterion), joint fits, an Rs M term, and an independent Fermi-surface probe such as quantum oscillations.

**Strongest reading.** The Hall conductivity at 2 K, just below TN, is harder to describe with two carriers than at 4 K; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. S3(a),(b); SI S3 text; C-012
- **Would settle it:** the same model comparison with residuals and an anomalous Hall term, and quantum oscillations above and below TN.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04 (G-01); C-07 (G-02)
- Registry changes made in this phase: none
