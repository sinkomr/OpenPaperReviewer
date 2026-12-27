# Group C: Hall effect and carrier analysis

### C-01: Nonlinear Hall resistivity

**Check.** Fig. 2(d) shows rho_xy at 2-8 K negative below about 0.8 T with a minimum of about -0.4 mOhm cm, then a positive slope above, and an almost straight line at 120 K. The text's "nearly linear above 120 K" and Sec. V's "nonlinear ... below about 100 K" are not the same temperature, a minor inconsistency. The minimum sits at the same field as the metamagnetic anomaly (A-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)

### C-02: Multiband transport from Hall data

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets" (Abstract; Sec. III.B; Sec. V)

**Internal evidence.** The nonlinearity and sign change (C-01) show that more than one contribution to rho_xy exists; a two-carrier picture with opposite signs is the usual reading. Three things limit the inference. First, the extremum of rho_xy at about 0.7-0.8 T coincides with the metamagnetic field Bc = 0.8 T (A-05) and the MR maximum, so a magnetization-driven (anomalous) Hall term is a direct alternative; the same family shows large anomalous Hall effects in the Dy compounds the paper cites ([21], [25]), and no rho_xy against M(B) comparison is shown. Second, the semiclassical fit is to sigma_xy alone (S3, C-03) and its three-band parameters fail the check against rho_xx(0) and MR. Third, no independent Fermi-surface probe (quantum oscillations, ARPES) is offered: in the closely related GdPtBi a single hole pocket is confirmed by Shubnikov-de Haas oscillations whose density matches the Hall analysis (C-001, full text), the kind of check that is missing here.

**Literature.** [17] (C-001, full text) fits rho_xy and the transverse MR together with the same two-carrier parameters, and states that electron mobility and density are "much less reliably determined"; it also concludes the magnetotransport of GdPtBi "cannot be solely explained by Weyl physics" and involves interaction with 4f moments. [21] (C-009) and [25] (C-008), abstracts: large anomalous Hall effects in DyPtBi. So the literature supports the multiband reading as possible and the anomalous-Hall alternative as live.

**Alternatives.** Anomalous Hall contribution proportional to M(B); field-dependent carrier density or mobility across the AFM-to-polarized change; magnetic-scattering effects on rho_xy.

**Standard practice.** Joint rho_xy and rho_xx fits with shared parameters, comparison of rho_xy with M(B), and a Fermi-surface probe (P-22, P-23).

**Strongest reading.** The low-temperature Hall response requires at least two contributions of opposite sign; that they are electron and hole pockets is a reading consistent with the data but not separated from a magnetization-driven term.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 1(c) inset, Fig. S3; C-001; C-008; C-009
- **Would settle it:** rho_xy versus M(B) scaling above and below TN, together with quantum oscillations.

### C-03: Three-band Hall parameters

**Claim (verbatim).** "This procedure reveals two hole-type pockets and one electron-type pocket with carrier concentration nh1 = 1.3×10^18 cm−3, nh2 = 1.16×10^18 cm−3, ne = 9.18×10^17 cm−3 and mobilities µh1 = 691 cm2 V−1 s−1, µh2 = 3873 cm2 V−1 s−1, µe = 4571 cm2 V−1 s−1." (Sec. III.B, p. 5; Supplement S3, Fig. S3(a))

**Internal evidence.** Recomputation from the stated parameters. (1) Zero-field conductivity e * sum(n_i mu_i) = 1.54e3 S/cm, i.e. rho_xx(0) = 0.65 mOhm cm; Fig. 2(a) gives about 4.3 mOhm cm (233 S/cm) at 2 K, a factor of 6.6 lower. (2) The parameters do reproduce sigma_xy(9 T) = 10.1 kS/m (Fig. S3(a): about 10), so units are read correctly. (3) They predict a transverse MR of +16% at 1 T, +60% at 2 T, +199% at 4 T and +519% at 9 T, against a measured TMR of at most +14% and about -10% at 4 T (Fig. 2b). (4) They give rho_xy(9 T) = 2.1 mOhm cm against a measured 4.2. So the model fits sigma_xy(B) and none of the other three quantities; six free parameters fit one smooth curve, with no fit statistics. At 4 K the two-band values (S3f, by eye) give 297 S/cm against about 180 S/cm measured.

**Literature.** [17] (C-001, full text) fits rho_xy and the MR with the same parameters and finds the electron parameters least reliable.

**Alternatives.** A different parameter set, or field-dependent n and mu, fits sigma_xy equally well; a magnetization-driven Hall term fits it without three pockets (C-02).

**Standard practice.** Simultaneous fit of sigma_xy and sigma_xx with the zero-field conductivity as a constraint, and uncertainties (P-22, P-3).

**Strongest reading.** sigma_xy(B) at 2 K can be described by a three-term Drude sum; the resulting densities and mobilities do not reproduce the measured rho_xx(0) (factor 6.6) or the MR.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S2 parameters in S3 against Fig. 2(a) and Fig. 2(b)
- **Would settle it:** Joint fit of rho_xx(B) and rho_xy(B) with shared parameters and reported uncertainties.

### C-04: Hall conductivity and Fermi-surface evolution

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B, p. 5; Supplement S3)

**Internal evidence.** The corroboration rests on the change of model between 2 K (three bands) and 4-50 K (two bands). A change in the number of terms chosen to fit is a change in the fit, not in the Fermi surface, unless the three-band description is physically established, and C-03 shows it is not. Fig. S3(f), read by eye, shows n_h of about 1.2, 1.3, 8 and 4e18 cm^-3 and n_e of about 7.5, 20, 4 and 14e16 cm^-3 at 4, 8, 30 and 50 K, so the fitted densities vary by a factor of 6 for holes and 5 for electrons without monotonic trend and without comment; the electron density at 4 K is about 12 times smaller than at 2 K (9.2e17). Fit sensitivity is the simpler explanation. The temperatures 2 K and 4 K also straddle TN (2.2 K), so a true change of state could exist, but no measurement here distinguishes it from fit instability.

**Literature.** No source is cited for the inference.

**Alternatives.** Non-unique multi-parameter fitting; an anomalous Hall term that changes with the magnetic state (C-02).

**Standard practice.** Field-dependent Hall measurements at temperatures straddling TN analyzed with the same model and parameter uncertainties (P-20, P-21).

**Strongest reading.** The best-fitting number of Drude terms differs between 2 K and 4-50 K; that this reflects a Fermi-surface change is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. S3(f); paper: Eq. S2 parameters (C-03)
- **Would settle it:** Joint fits with parameter uncertainties at 2, 2.5, 3, 4 K, or quantum oscillations across TN.

### C-05: Carrier densities and mobilities

**Claim (verbatim).** "The apparent carrier densities are of order 10^18 cm−3, the mobilities are of order 10^3 cm2 V−1 s−1 and the nonlinear Hall response points to multiband transport." (Sec. III.D, p. 8; Fig. S3)

**Internal evidence.** Independent order-of-magnitude checks that do not depend on the three-band fit. The high-field Hall slope at 9 T and 2 K is about 0.47 mOhm cm per tesla (Fig. 2d), so the net carrier density n_h - n_e = 1/(e * slope) is about 1.3e18 cm^-3. The Hall mobility R_H/rho = (4.7e-6 ohm m/T)/(4.3e-5 ohm m) = 0.11 m^2/Vs = 1100 cm^2/Vs. Both agree with "order 10^18" and "order 10^3". The text says "apparent", which is the appropriate hedge for a multiband system. Electron densities in S3f are lower (about 10^16-10^17 cm^-3), and the individual fitted mobilities are model-dependent (C-03), so only the net density and an average mobility are established. A Drude fit of the optical data gives omega_p of 150-180 meV, which with n between 1e18 and 3.4e18 cm^-3 implies m*/m_e of 0.04-0.2, a light mass, consistent with the narrow-gap calculation in Sec. IV.

**Literature.** None needed.

**Alternatives.** Not applicable at order-of-magnitude level.

**Standard practice.** A low-carrier claim in the title needs a stated density; the net density is supported, the separate pockets are not.

**Strongest reading.** Net carrier density near 1e18 cm^-3 and an average Hall mobility near 1e3 cm^2/Vs at 2 K are established; the split into three pockets is not.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d) high-field slope

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
