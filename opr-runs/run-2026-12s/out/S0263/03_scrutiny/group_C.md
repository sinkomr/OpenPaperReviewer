# Group C: Hall effect

### C-01: Multiband transport with electrons and holes

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets." (Abstract; Fig. 2(d))

**Internal evidence.** rho_xy is negative at low field and positive at high field from 2 to about 50 K, a sign change that two carrier types of different mobility produce naturally. It persists at 30-50 K, where M(B) is expected to be close to linear, so magnetization is unlikely to be its sole cause.

**Literature.** An anomalous Hall contribution is documented in the related DyPtBi [C-003].

**Alternatives.** Anomalous or topological Hall effect from Dy moments could contribute at 2-8 K, where M(B) is nonlinear. The paper does not test it; the persistence of the curvature well above T_N limits its role.

**Standard practice.** An AHE term proportional to M in the fit, or a scaling check (P-5).

**Strongest reading.** At least two carrier types of opposite sign conduct at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** The sign change of rho_xy up to about 50 K supports carriers of both signs.

### C-02: Hall-conductivity fit parameters

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket." (Sec. III B; Sec. S3; Fig. S3)

**Internal evidence.** With the quoted 2 K values, sigma(0) = e sum(n mu) = e (1.3e24 x 0.0691 + 1.16e24 x 0.387 + 9.18e23 x 0.457 per m^3 m^2/Vs) = 1.54 x 10^5 S/m, or rho(0) = 0.65 mOhm cm. Fig. 2a gives about 4.5 mOhm cm: a factor of about 7. The same parameters give rho_xx(9 T) = 4.0 mOhm cm and sigma_xy(9 T) = 1.0 x 10^4 S/m, close to the data, so they imply a magnetoresistance of about +500 % where about -4 % is measured (the fit's rho_xy at 9 T is 2.1 against 4.25 mOhm cm measured, because its sigma_xx is too large). Only sigma_xy was fitted, but that does not remove the problem: any further carriers would add to sigma(0) and push rho(0) still lower. The two-band values read from Fig. S3f also give rho(0) about 1.7 to 2.5 times below Fig. 2a at 4-50 K. Also, Fig. S3d reaches 2 kS/m at 30 K, but rho_xy = 3.75 and rho_xx about 6.2 mOhm cm (Fig. 2) give 7 kS/m; Fig. S3e is in S/m and reaches 450, against about 5 kS/m from Fig. 2 (perhaps a factor-10 label error). Eq. 2 omits the carrier sign. The electron density is 9.2e17 at 2 K and about 7e16 at 4 K (Fig. S3f).

**Literature.** No source needed; this is arithmetic on the paper's numbers.

**Alternatives.** Different samples or geometry factors for rho_xx and rho_xy would explain part, but none is stated.

**Standard practice.** Simultaneous fit of sigma_xx and sigma_xy with parameter uncertainties and correlations (P-4).

**Strongest reading.** A three-term form can trace the 2 K sigma_xy curve; its parameters are not a physical description of the carriers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. S3; paper: Fig. S3; paper: Fig. 2(a)
- **Would settle it:** Joint fit of sigma_xx(B) and sigma_xy(B) from one crystal, with uncertainties.
- **Summary:** The fitted carriers predict a zero-field resistivity about seven times below the measured one.

### C-03: Carrier densities and mobilities

**Claim (verbatim).** "The apparent carrier densities are of order 1018 cm−3 , the mobilities are of order 103 cm2 V−1 s−1" (Sec. III D)

**Internal evidence.** The high-field Hall slope (rho_xy about 4.25 mOhm cm at 9 T) gives n_h - n_e of about 1.3 x 10^18 cm^-3 independent of the fit. With rho near 5 mOhm cm, sigma/(ne) is about 900 cm2/Vs. So the orders of magnitude hold. Individual fitted values span 4e16 to 8e18 cm^-3 and are unreliable (C-02).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainties on n and mu (P-4).

**Strongest reading.** Net hole density and an average mobility of the stated orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); paper: Fig. S3
- **Would settle it:** The joint fit named in C-02.
- **Summary:** Orders of magnitude follow from the raw data; the pocket-by-pocket values do not.

### C-04: Hall evidence for Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III B; Sec. S3)

**Internal evidence.** The evidence is that a third term is needed at 2 K. The fit does not reproduce sigma_xx (C-02), no fit-quality comparison or parameter uncertainty is given, and the fitted densities move non-monotonically by factors of 5 between 4, 8, 30 and 50 K.

**Literature.** None.

**Alternatives.** An anomalous Hall term in the ordered state, a field-dependent carrier set (the paper's own claim of change near 4 T would invalidate a single field-independent fit), or fit degeneracy.

**Standard practice.** Model comparison and field-window stability (P-4).

**Strongest reading.** The 2 K sigma_xy shape differs somewhat from that at 4 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Sec. S3; paper: Fig. S3
- **Would settle it:** Joint tensor fit with an AHE term, or quantum oscillations.
- **Summary:** Rests on a fit whose parameters are inconsistent with the resistivity.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
