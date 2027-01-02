# Scrutiny, group B: Charge transport

### B-01: Negative low-field magnetoresistance

**Claim (verbatim).** "shows a strong initial decrease with ﬁeld at all temperatures, with the largest change occurring at low ﬁelds and a progressively weaker dependence at higher ﬁelds" (Results, p. 2; Fig. 2a)

**Internal evidence.** At 10 K rho falls from 4.36 to about 3.85 µΩ cm; at 2 K it changes by about 0.05 µΩ cm, comparable to the error bars. Above about 4 T rho rises at all temperatures.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-1, P-9; see the close-out in 05_methods.md.

**Strongest reading.** A low-field decrease at all temperatures, strong only at the higher ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 4
- **Would settle it:** Drop "strong ... at all temperatures".
- **Summary:** The drop is large at 6-10 K and within about two error bars at 2 K.

### B-02: Sign of the subtracted peak

**Claim (verbatim).** "Background-subtracted longitudinal resistivity ρxx (H) revealing a central low-ﬁeld peak consistent with spin-dependent scattering." (Fig. 2b caption)

**Internal evidence.** Fig. 2b is about -0.5 µΩ cm at H = 0 for the 10 K curve and returns to zero above about 2 T: a dip. Fig. 2a at 10 K has the opposite sign, about +0.5 µΩ cm above the 3 T value. Either the plotted quantity is background minus data, or the subtraction is not as described. The two-carrier background is said to be in the caption and SI; the caption gives no expression and no SI was supplied.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-5, P-9; see the close-out in 05_methods.md.

**Strongest reading.** A low-field anomaly of magnitude up to about 0.5 µΩ cm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b against Fig. 2a
- **Would settle it:** Define the subtraction with its sign, and give the background expression and parameters.
- **Summary:** The plotted residual is a dip, negative at zero field, whereas the raw data have excess resistivity there.

### B-03: Resistivity follows M squared

**Claim (verbatim).** "This correspondence indicates that the dominant low-ﬁeld contribution to ρxx (H) is strongly linked to magnetization-dependent scattering mechanism." (Results, p. 2; Fig. 2b,e)

**Internal evidence.** The low-field change in rho and the rise of M² occur over similar fields and grow together with T, which supports a link. The correspondence is not plotted, and the model used (background plus A_M M² plus a tanh term) is shown only through two of its parameters. A two-band background is an established tool [C-009], but its parameters are not given.

**Literature.** Cited: [53], [54].

**Alternatives.** Domain-wall or field-dependent critical scattering; not separated.

**Standard practice.** Checklist P-5, P-12; see the close-out in 05_methods.md.

**Strongest reading.** The negative low-field magnetoresistance correlates with the magnetization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,e; C-009
- **Would settle it:** Plot the residual against M squared and show the fits.
- **Summary:** A qualitative link is visible; no plot of resistivity against M squared or fit is shown.

### B-04: Crossover scale M0

**Claim (verbatim).** "The crossover scale M0 , associated with the system magnetization, decreases monotonically as the system approaches the magnetic transition" (Results, p. 3; Fig. 2c)

**Internal evidence.** In Fig. 2c M0 reads 2.36, 2.38, 2.37, 2.33, 2.36 (x10⁻² emu) between 2 and 4 K, then falls to about 2.03 at 11 K. k, A_M and fit quality are not reported.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-5, P-12; see the close-out in 05_methods.md.

**Strongest reading.** M0 decreases on warming from 4 K to 11 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Give the fits and parameter correlations.
- **Summary:** M0 falls above about 5 K but is not monotonic below 4 K.

### B-05: Extremum of rho_S

**Claim (verbatim).** "pronounced negative extremum in ρS , a resistivity associated with diﬀerent magnetically ordered regions with distinct local resistivities (see SI) occurs near the transition temperature Tc , being progressively suppressed and becoming negligible above the transition." (Results, p. 3; Fig. 2c)

**Internal evidence.** rho_S reads about -0.25 at 8 K, -0.14, -0.15 and -0.09 µΩ cm at 9, 10 and 11 K, with no data higher. The assignment to magnetic regions with distinct resistivities rests on a term the caption calls heuristic, and the SI was not supplied.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-5, P-12; see the close-out in 05_methods.md.

**Strongest reading.** The fitted tanh amplitude is largest in magnitude near 8 K and smaller at 11 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Extend the fits above 11 K and supply the SI model.
- **Summary:** The minimum at 8 K is one point; at 9-11 K rho_S is still -0.09 to -0.15 µΩ cm, not negligible.

### B-06: T squared above 10 K

**Claim (verbatim).** "For T & 10 K, ρxx (T ) follows a T 2 dependence characteristic of a paramagnetic Fermi liquid dominated by electron–electron scattering." (Results, p. 3; Fig. 2f)

**Internal evidence.** The curve in Fig. 2f is a guide to the eye. My fit of rho0 + aT^n to the eight digitized points from 9 to 25 K gives a best n near 1.7, with n = 2 only slightly worse (rms 0.011 against 0.009 µΩ cm), and an rho0 (about 4.29) unlike the low-temperature residual value (about 3.7).

**Literature.** No outside source is needed for this check.

**Alternatives.** Electron-phonon scattering and residual spin-disorder scattering also give smooth increases.

**Standard practice.** Checklist P-12; see the close-out in 05_methods.md.

**Strongest reading.** Resistivity rises smoothly and is compatible with, but does not establish, T².

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Fit exponent and residual term with uncertainties over a stated range.
- **Summary:** No fit is reported; eight points with their own offset do not select an exponent or a mechanism.

### B-07: T cubed below the transition

**Claim (verbatim).** "Below the ferrimagnetic transition near 8–10 K, ρxx (T ) instead follows an approximate T 3 dependence" (Results, p. 3; Fig. 2f; Discussion, p. 6)

**Internal evidence.** I digitized the zero-field points of Fig. 2f (about ±0.01 µΩ cm) and fitted ρ0 + aT^n. Over 3-8 K, n ≈ 3.0 (rms 0.003 µΩ cm); over 4-9 and 5-9 K, n ≈ 2.6-2.8, with T³ nearly as good. Extending down to 1.5 K lowers the best exponent to 1.5-2.4 (upper end 6-9 K): the 1.5-2.5 K points lie 0.04-0.06 µΩ cm below the 3-8 K T³ law, about one to two of their error bars. No fit is reported.

**Literature.** Cited: [55].

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-10, P-12; see the close-out in 05_methods.md.

**Strongest reading.** An approximate T³ law describes the resistivity from about 3 to 8 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, p. 4
- **Would settle it:** State the fit range and residual term, and publish the numerical ρ(T) with a free-exponent fit.
- **Summary:** T cubed fits about 3-8 K well; including the points down to 1.5 K favours a lower exponent, and no fit or range is given.

### B-08: Single-magnon scattering

**Claim (verbatim).** "ρxx ∝ T 3 consistent with single-magnon scattering in the ferrimagnetically ordered state" (Fig. 2f caption)

**Internal evidence.** The T³ law holds only approximately over a limited range (B-07), and an exponent alone does not identify a mechanism. The mechanism cited is the unconventional one-magnon process in half-metals [C-002], observed in half-metallic manganites [C-003]. Nothing indicates that TbCr6Ge6 is half-metallic.

**Literature.** Cited: [55], [58].

**Alternatives.** Electron-electron, electron-phonon or ordinary electron-magnon scattering.

**Standard practice.** Checklist P-4; see the close-out in 05_methods.md.

**Strongest reading.** The cited one-magnon T cubed mechanism is derived for half-metals, which this compound is not shown to be.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f; C-002; C-003
- **Would settle it:** Show half-metallicity and a measured T³ law.
- **Summary:** The cited one-magnon T cubed mechanism is derived for half-metals, which this compound is not shown to be.

### B-09: Metallic from 2 to 20 K

**Check.** Fig. 2f shows dρ/dT > 0 from 1.5 to 25 K with ρ between 3.7 and 4.9 µΩ cm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,f
- **Summary:** Resistivity is a few µΩ cm and increases with temperature.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
