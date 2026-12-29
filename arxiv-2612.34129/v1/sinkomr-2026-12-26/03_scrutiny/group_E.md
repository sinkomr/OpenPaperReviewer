# Group E: Mechanism

### E-01: No rho_AH-rho_xx power law

**Check.** Fig. 4d shows a non-monotonic, mostly decreasing rho_AH with rho_xx.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** rho_AH falls while rho_xx rises.

### E-02: R_AHE linear in rho implies skew

**Claim (verbatim).** "Nevertheless, the linear relationship demonstrates that the possible scattering mechanism is skew scattering." (Sec. 2.4, Fig. 4e)

**Internal evidence.** Read from Fig. 4e, the line is about R = 7.2 + 0.29 rho (1e-4 units); skew scattering predicts R proportional to rho (intercept 0). R = 11.4 + 0.0049 rho^2 fits the end points equally well. The abscissa is the rho_corr of C-08 although the legend says "Raw".

**Literature.** Skew scattering gives a term proportional to rho, others to rho^2, separated by varying residual resistivity [C-001].

**Alternatives.** Intrinsic or side-jump (rho^2) plus a constant; magnetization error; correction artefact. The form with a constant and rho^2 puts 70 % or more of R_AHE in the constant, which a Tian-Ye-Jin reading would call extrinsic (see E-04); the paper does not make that argument.

**Standard practice.** Vary residual resistivity (several specimens) (P-17).

**Strongest reading.** rho_AH/Msp increases with temperature along with rho.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Scaling over a set of samples with different rho0.
- **Summary:** Over a 19 % range of rho, linear and quadratic forms cannot be told apart, and the line does not pass through the origin.

### E-03: sigma_AH linear in sigma_xx

**Claim (verbatim).** "EEI-corrected 𝑥𝑦 has been plotted against EEI-corrected𝜎𝑥𝑥 , which demonstrates a clear linear relationship" (Sec. 2.4, Fig. 4f)

**Internal evidence.** Least-squares on points read from Fig. 4f: sigma_AH = 0.063 sigma_xx - 1370 S/cm; a log-log fit gives sigma_AH proportional to sigma_xx^2.8. Part of that steepness is the fall of Msp: sigma_AH/Msp goes roughly as sigma_xx^1.5, still with a negative offset (about half the mean value). sigma_xx is derived from the corrected rho of C-08.

**Literature.** None needed.

**Alternatives.** sigma_AH = rho_AH sigma_xx^2 with rho_AH nearly constant gives a steep rise by construction.

**Standard practice.** Report slope and intercept.

**Strongest reading.** Over 3.15-3.75e4 S/cm the corrected sigma_AH rises approximately linearly, with a large negative offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Publish the fit parameters and repeat with measured rho.
- **Summary:** The points follow a line with a large negative intercept (about -1370 S/cm); they are not proportional.

### E-04: Extrinsic skew scattering dominates

**Claim (verbatim).** "A detailed anomalous Hall scaling indicates that extrinsic skew scattering, driven by antisite disorder, is the dominant mechanism governing the large AHE." (Abstract; Sec. 2.4; Sec. 3)

**Internal evidence.** All variation comes from temperature: measured rho_xx rises about 9 % (19 % after correction) and Msp falls 26 % on one specimen. The paper's sigma_AH-sigma_xx line is not proportional (exponent about 2.8, E-03), and it mixes in M(T). Reviewer re-analysis in the Tian-Ye-Jin form, sigma_AH/Msp = c sigma_xx^2 + b, on values read from Figs. 3 and 4 gives a c term of about 60 % (measured rho, R^2 0.83) to 75 % (corrected rho, R^2 0.97) of the total at 5 K. This is the strongest point in the authors' favour. It does not show skew dominance: the form is a model, b is extrapolated far outside the data, and with one residual resistivity the c term cannot be separated from any other term set by static disorder, such as side jump from impurities.

**Literature.** Skew scattering dominates, with sigma_AH proportional to sigma_xx, in very clean metals (sigma_xx above about 1e6 S/cm); at 1e4-1e6 sigma_AH is nearly independent of sigma_xx [C-001, C-009].

**Alternatives.** (1) Intrinsic and side-jump terms with their own temperature dependence. (2) Phonon and magnon scattering changing rho_xx without changing sigma_AH proportionally. (3) The sigma_xx values themselves depend on the correction of C-08 and the resistivity of C-02. (4) A large disorder-type side-jump term. None is excluded.

**Standard practice.** Scaling of sigma_AH/M against sigma_xx0 over samples with different disorder, e.g. anneals or thickness (P-17).

**Strongest reading.** The data are compatible with a sizeable term tied to static disorder; that it is skew scattering, or driven by antisite disorder, is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f, Fig. 2b inset; C-001, C-009
- **Would settle it:** Several specimens with different rho0; fit rho_AH/M = a rho_xx0 + b rho_xx^2.
- **Summary:** A temperature sweep on one specimen cannot isolate skew scattering; the paper's linear plots have large offsets, and a disorder series is missing.

### E-05: Intrinsic region, yet skew

**Claim (verbatim).** "These results also break the conventional scaling of AHE in the intrinsic region" (Sec. 2.4, Fig. 5)

**Internal evidence.** In Fig. 5 the present points trace a short T sweep.

**Literature.** The MnGe analogue rests on a linear sigma_AH-sigma_xx relation and a spin-chirality mechanism in a sigma_xx above 1e4-1e5 range [C-008]; no chirality is shown here.

**Alternatives.** Conventional intrinsic behaviour with M(T) and phonons.

**Standard practice.** Evidence strong enough to overturn a scaling law.

**Strongest reading.** The sample sits at sigma_xx about 3e4 S/cm if rho is right.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-008
- **Would settle it:** As for E-04.
- **Summary:** It follows only from the unsupported skew assignment; a temperature sweep on one sample is not the disorder scaling of the diagram.

### E-06: Conductivity values

**Check.** 1/29.3e-6 = 3.4e4 and 1/31.8e-6 = 3.1e4 S/cm (metallic: sigma falls with T). The text's exponents are printed as "104".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 4f
- **Summary:** 1/31.8 uOhm cm = 3.1e4 S/cm at 300 K, lower than at 5 K, not 5e4.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
