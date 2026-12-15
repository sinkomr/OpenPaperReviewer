# Phase 3: Group C, Hall effect and multiband analysis

Figures re-read for this group: Fig. 2(a), (d) and inset, Fig. S3(a)-(f), Sec. S3. The three-band recomputation (script in the work folder) is written out in `07_verification.md`, section 2.

### C-01: nonlinear Hall resistivity

**Check.** Fig. 2(d) shows it directly: at 2 K rho_xy dips to about -0.35 mOhm cm near 0.6 T, crosses zero near 1.2 T and reaches about +4.25 mOhm cm at 9 T; the curves at 3 to 8 K are similar; by 120 K the curve is nearly straight (about +3.6 at 9 T), as the text says. The inset shows the low-field part antisymmetric in B, and the dip is large compared with the data scatter. Only symmetrized data are shown (P-9), which is a note, not a gap for this observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: multiband transport with hole and electron pockets

**Claim (verbatim).** "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets" (Abstract; Secs. III.B, V)

**Internal evidence.** Fig. 2(d) shows the nonlinearity and a sign change below about 50 K. With a purely ordinary Hall effect this does require at least two carrier channels of both signs. The fits in Fig. S3 supply densities and mobilities, but they fail the consistency test of C-04 and their parameters are not determined by the data (C-03, C-05). The low-field dip lies at 0.5 to 1 T, close to the field of the metamagnetic anomaly at 2 K (Bc = 0.8 T, Fig. 1(c)), and persists to 30 K, above T_N, where the Dy moments are still substantially polarized by fields of several tesla (about 60% of saturation at 30 K and 9 T for free Dy3+ ions, my estimate), so a Hall term that follows the magnetization is not excluded. No magnetization-related Hall term is discussed, although the introduction cites large anomalous Hall effects in other rare-earth half-Heusler compounds. The paper's own calculation gives a gapped (27 meV) or zero-gap structure, in which electron and hole pockets of order 10^18 cm^-3 at 2 K are not explained.

**Literature.** An anomalous Hall term, with intrinsic (Berry-phase) and extrinsic (skew-scattering) origins, is a standard contribution in metallic magnets [C-016, abstract level]; its usual form follows the magnetization (reviewer's judgement). A Bayesian mobility-spectrum analysis is one established way to justify the number of carrier species without over-fitting [C-021, abstract level].

**Alternatives.** (1) A magnetization-dependent Hall term, whose negative low-field part followed by a positive ordinary slope would look the same. (2) Field-dependent scattering (the MR is negative, so mobilities change with field), which a fixed-parameter semiclassical model cannot represent. The paper separates neither by measurement.

**Standard practice.** In a magnetic compound the ordinary and magnetization-related Hall terms are separated before carrier types are assigned (P-23), and the species count is justified by a model-selection argument or a mobility spectrum (P-22).

**Strongest reading.** The nonlinear Hall effect at T below about 50 K shows more than one conduction channel; both carrier signs are indicated if the nonlinearity is ordinary. The pocket description is an inference, and the fitted densities are not reliable.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 1(c), Sec. S3; C-016; C-021
- **Would settle it:** Hall data against magnetization on the same crystal (to fit the ordinary and magnetization-related terms separately), with a mobility-spectrum analysis.

### C-03: three-band model at 2 K, two-band model at 4 to 50 K

**Claim (verbatim).** "Interestingly, at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket. In contrast, for temperatures ranging from 450 K, σxy can be adequately fitted using a two-band model comprising one hole-type and one electron-type pocket." (Sec. III.B, p. 5)

**Internal evidence.** Fig. S3(a)-(e) show the fits to sigma_xy; the failed two-band fit at 2 K is described but not shown, and no fit statistic, parameter uncertainty or comparison of fit quality is given. The three-band model has six free parameters and the two-band model four, fitted to one curve. Fig. S3(f) has only four temperatures (4, 8, 30 and 50 K) although Fig. 2(d) covers 2 to 120 K; "450 K" in the text is a typo for 4-50 K. The sigma_xy curves at 2 and 4 K (Fig. S3(a), (b)) are similar in shape and in the 9 T value and differ by at most 22% of it (near 3 T; my digitization), yet the two fits give electron densities of 9.2 x 10^17 and about 7.5 x 10^16 cm^-3.

**Literature.** See C-02. A fixed-parameter model is justified by a model-selection test or a mobility spectrum [C-021, abstract level; the method is described there for semiconductor devices].

**Alternatives.** The 2 K fit may fail with two bands only because field-dependent scattering violates the model; a third band then absorbs the misfit without representing a pocket.

**Standard practice.** Fit rho_xx and rho_xy together, report uncertainties and an information criterion, and show the failed alternative (P-3, P-10, P-20, P-21, P-22).

**Strongest reading.** Three bands describe sigma_xy at 2 K and two bands at 4 to 50 K; the data do not show that the third band is needed or that the two descriptions are physically distinct.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** Fits to rho_xx and rho_xy together at 2 and 4 K with uncertainties and a model-selection statistic.

### C-04: fitted densities and mobilities at 2 K

**Claim (verbatim).** "two hole-type pockets and one electron-type pocket with carrier concentration nh1 = 1.3×10^18 cm^−3 , nh2 = 1.16×10^18 cm^−3 , ne = 9.18×10^17 cm^−3 and mobilities µh1 = 691 cm^2 V^−1 s^−1 , µh2 = 3873 cm^2 V^−1 s^−1 , µe = 4571 cm^2 V^−1 s^−1" (Sec. S3, p. 14)

**Internal evidence.** The zero-field conductivity of the model is e times the sum of n_i mu_i: 144 + 720 + 672 = 1536 S cm^-1, so rho_xx(0) = 0.65 mOhm cm. The measured resistivity at 2 K is about 4.5 mOhm cm (Fig. 2(a)): the model conductivity is 6.9 times too large. The same parameters give a magnetoresistance of about +520% at 9 T, against about -3.7% measured (Fig. 2(b)). The model reproduces sigma_xy at 9 T (10.1 kS m^-1 against about 10.3 in Fig. S3(a)) and fixes the net density n_h - n_e = 1.5 x 10^18 cm^-3; the individual densities and mobilities are what the data do not fix. The two-band values of Fig. S3(f) give a resistivity too small by a factor of 1.4 to 2.6 at 4, 8, 30 and 50 K (my digitization of Figs. S3(f) and 2(a)). The zero-field comparison needs no magnetic term; the MR comparison does (the measured MR includes a negative magnetic term), so it is secondary.

**Literature.** None cited for these numbers.

**Alternatives.** A different normalization of sigma_xy or a typo would change the sum; the paper gives neither. Fitting sigma_xy alone does not remove the inconsistency: in the model sigma_xx(0) follows from the same parameters, which the paper presents as carrier concentrations and mobilities.

**Standard practice.** Report fit uncertainties and check that the parameters reproduce rho_xx(0) and the MR (P-3, P-4, P-16, P-22).

**Strongest reading.** The fit reproduces sigma_xy and the net density; the individual densities and mobilities cannot all be right.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. S3 (quoted parameters), Fig. 2(a), Fig. 2(b)
- **Would settle it:** Refit with sigma_xx(0) and the measured MR as constraints, with uncertainties.

### C-05: temperature evolution corroborates Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (Sec. III.B, p. 5; also Sec. S3)

**Internal evidence.** The "evolution" is the change from a three-band fit at 2 K to two-band fits at 4 to 50 K. The sigma_xy curves at 2 and 4 K are similar in shape and in the 9 T value (about 10.4 and 10.1 kS m^-1) and differ by at most about 2.3 kS m^-1 (22% of the 9 T value) near 3 T (my digitization of Fig. S3(a), (b)), while the fitted electron density changes about twelvefold. Between 8 and 30 K the hole density rises about sixfold and the electron density falls fivefold, and then reverses by 50 K (Fig. S3(f)); no physical mechanism is given. A change of fitted model on modestly changed data, with parameters changing out of proportion, is not an observation of a change of electronic structure. The 2 K curve is the only one below T_N at zero field, so band folding at the ordering is conceivable, but the fit covers the whole sweep to 9 T, over which the sample leaves the antiferromagnetic state (A-06), and five temperatures cannot show an evolution tied to T_N.

**Literature.** None cited.

**Alternatives.** Ill-conditioned fits (C-03, C-04) and field-dependent scattering produce parameter changes of this kind with no change of the Fermi surface.

**Standard practice.** A Fermi-surface change is shown by oscillations, photoemission or a calculation, or at least by parameters that are stable and consistent with rho_xx (P-7, P-11, P-22).

**Strongest reading.** The fit parameters vary strongly and erratically with temperature; that does not corroborate a Fermi-surface reconstruction.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** Quantum oscillations or photoemission at 2 K and above T_N, or constrained fits showing a stable parameter evolution.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (E-07, E-08, G-02, G-03), C-05 (G-01)
- Registry changes made in this phase: none
