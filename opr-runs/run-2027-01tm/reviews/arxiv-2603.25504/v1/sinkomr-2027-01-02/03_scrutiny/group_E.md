# Group E: anomalous Hall conductivity and scaling

### E-01: anomalous Hall conductivity of 8.6x10^3

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** p. 7 uses sigma_xy = rho_yx/(rho_yx^2 + rho_xx^2). Inverting the 2x2 tensor [[rho_aa, -rho_H],[rho_H, rho_bb]] gives sigma_ab = rho_H/(rho_aa rho_bb + rho_H^2), which reduces to the paper's form only if rho_aa = rho_bb. The crystal is orthorhombic (b/a = 1.75) with Gd chains along a, and rho along b is not reported. The high-field rho^A is also divided by the zero-field rho_aa: at 9 T rho_aa(2 K) is about 10% higher (Fig. 3a), which alone gives about 7.2x10^3. Fig. 3g plots about 7700 at 2 K, not 8600 (E-03).

**Literature.** [C-001], same compound, current along b, reports anomalous Hall resistivity about 0.18 uOhm cm (here 0.17), rho_bb of about 19.5 uOhm cm at 2 K and 150 at 300 K (read from its Fig. 1e) and AHC 410 Ohm^-1 cm^-1. sigma = 0.172/(4.46 x 19.5) x 10^6 = 2.0x10^3. The 300 K values, less sample-dependent, give rho_bb/rho_aa of about 3.3 against this paper's 46, and 2.6 against the a-axis crystal of [C-002] (about 58); such a ratio would give 2.6 to 3.3x10^3. The factor of 21 between the two AHC values is close to (19.5/4.46)^2 = 19.

**Alternatives.** a-axis crystals differ too: [C-002] (Fig. 1d) shows about 11.5 uOhm cm at 2 K against 4.46 here. No source measured both directions on one crystal, so the 2 K anisotropy of this crystal is unknown.

**Standard practice.** Measure both in-plane resistivities (Montgomery or two bars) with dimensions (P-23, P-24).

**Strongest reading.** rho^A is about 0.17 uOhm cm. The conductivity is not determined; if the in-plane anisotropy of other crystals applies, it would be roughly 2 to 3x10^3.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 7 formula, Figs. 3a, 3g; C-001; C-002
- **Would settle it:** rho_aa(H), rho_bb(H) and rho_H on the same crystal, with dimensions.
- **Summary:** The inversion assumes an in-plane isotropy that an orthorhombic crystal need not have.

### E-02: a large anomalous Hall effect

**Check.** Steps in rho_yx tied to magnetization and an extrapolated rho^A of about 0.17 uOhm cm show a sizeable anomalous Hall effect. Even the anisotropy-corrected estimate (2 to 3x10^3) is large. The size claimed here is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A sizeable anomalous Hall effect is seen, whatever the exact conductivity.

### E-03: anomalous Hall angle of 3.45%

**Check.** With the zero-field resistivity, 0.172/4.46 = 3.86%. With the in-field value (Fig. 3a, about 10% higher at 9 T), 0.172/4.9 = 3.5%, which matches 3.45%; the paper does not say which it used. The conductivity of 8.6x10^3 uses the zero-field value. Fig. 3g and Fig. 3i also disagree: sigma^A markers in 3g, read at 900 dpi (+/-200), are about 7700, 6300, 5700, 5300, 3900 and 1200 at 2, 3, 4, 5, 7 and 10 K, against 8600 to 2900 in 3i. At 10 K, AHA in 3g is about 0.8%, while 0.119 uOhm cm over about 6 uOhm cm is near 2%.

**Strongest reading.** An angle of about 3.5% at 2 K, computed with the in-field resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Figs. 3a, 3g, 3i
- **Would settle it:** a table of rho^A, rho_xx, sigma^A and AHA at each temperature.
- **Summary:** 3.45% follows only with the in-field resistivity, unlike the quoted conductivity, and Fig. 3g disagrees with Fig. 3i.

### E-04: coexisting skew and intrinsic parts

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** Fig. 3h fits rho^A against rho_xx^2 over six temperatures from 2 to 10 K, rho_xx running from 4.46 to 6.37; the 2 K point lies above the line. rho^A falls as rho_xx rises, giving a negative coefficient for the squared term. The magnetic state and M change with temperature over this range. Refitting with the 9 T resistivity changes the slope from about -2.3x10^3 to -3.7x10^3; dropping the 2 K point gives -2.1x10^3.

**Literature.** The multivariable scaling [C-006] separates static-impurity and phonon scattering in ferromagnetic films at a fixed magnetic state. It is not established for an antiferromagnet whose order evolves with temperature. [C-001] obtains a positive intrinsic term of about 360 from its own data.

**Alternatives.** A temperature dependence of M or of the Fermi surface in the ordered state gives the same falling rho^A without skew scattering.

**Standard practice.** Several crystals of different disorder at fixed low temperature, and normalization by M (P-27).

**Strongest reading.** rho^A falls as temperature and rho_xx rise; a two-term form can describe it, without identifying the terms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h, S15; C-006; C-001
- **Would settle it:** scaling across crystals with different residual resistivity, with both in-plane resistivities.
- **Summary:** The fit describes the data, but its two terms are not identified.

### E-05: values of the skew and intrinsic terms

**Check.** These are the coefficients of the fit in E-04, converted with the isotropic formula of E-01. Their sizes shift by tens of percent with the choice of rho_xx, and by a factor of several if rho_bb enters. The quoted uncertainties (about 4-13%) are fit errors only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-04
- **Basis:** paper: p. 9, Fig. 3h-i; C-001
- **Would settle it:** as E-01 and E-04.
- **Summary:** The numbers inherit the unverified conductivity and model.

### E-06: simpler models verify skew dominance

**Check.** In S15a rho^A decreases with rho_xx (slope -0.025), although it is labelled rho = alpha rho_xx. The log-log slope in S15b is -0.96(7); the text says alpha about 1, and skew scattering predicts +1. The line in S15c has slope near 0.08 but does not pass through the origin (it crosses zero near sigma_xx = 1.2x10^5), so it is not sigma^A = alpha sigma_xx; the actual ratio is about 0.04.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S15a-c, p. 34
- **Would settle it:** removing or correcting the three panels' interpretation.
- **Summary:** The plotted slopes have the wrong sign or offset for skew scattering.

### E-07: side jump is small

**Check.** The estimate (e^2/h)(E_SO/E_F) per layer with E_SO/E_F of 10^-3 to 10^-2 [C-007] gives of order 1 Ohm^-1 cm^-1 for a lattice spacing of about 25 angstrom, negligible against 10^3. It is a generic estimate, and the paper says "typically".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The standard order-of-magnitude argument applies.

### E-08: mechanism read from the universal scaling plot

**Check.** Fig. 4a places sigma_xx of about 2x10^5 S/cm inside the intrinsic or good-metal range (10^4 to 10^6 in [C-008]) with sigma^A far above typical intrinsic values. The plot's position cannot say which mechanism acts, and the same page concludes from scaling that extrinsic mechanisms predominate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 4a; C-008
- **Would settle it:** as E-04.
- **Summary:** A position on a compilation plot does not identify a mechanism.

### E-09: Berry curvature induced giant anomalous Hall response

**Claim (verbatim).** "Berry curvature induced giant anomalous and spin texture driven Hall responses" (title; the anomalous half is judged here)

**Internal evidence.** The paper's decomposition gives intrinsic -2.3x10^3 and skew +1.06x10^4: the Berry-curvature part opposes the total, which the extrinsic part produces. p. 9 says extrinsic mechanisms predominantly influence the effect. The calculated intrinsic value at E_F is about +420 (Fig. 4b), opposite in sign to the fitted one (the paper states no sign convention linking the two, so this last comparison is the weaker point).

**Literature.** [C-001] finds a positive, much smaller intrinsic AHC for the same compound. That would support an intrinsic origin for its 410, not for a giant value.

**Alternatives.** Skew scattering, by the paper's own account, or the conductivity artefact of E-01.

**Standard practice.** A title attribution to Berry curvature needs the intrinsic term to account for the sign and most of the size.

**Strongest reading.** A Berry-curvature term may be present; on the paper's own numbers it does not induce the large positive response.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 3i, Fig. 4b; C-001
- **Would settle it:** an intrinsic term with the sign and size of the total, from a measured tensor.
- **Summary:** The paper's own intrinsic term has the opposite sign to the total.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
