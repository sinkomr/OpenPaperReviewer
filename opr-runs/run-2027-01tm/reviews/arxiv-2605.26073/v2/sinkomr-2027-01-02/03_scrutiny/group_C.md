# Group C: temperature dependence

### C-01: no new resonances below Tc

**Check.** Fig. 2a shows the same set of peaks from 296 to 4.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No new peak appears within the noise.

### C-02: anharmonic model captures the widths

**Claim (verbatim).** "the Raman linewidth narrows at cryogenic temperatures as shown in Figure 2c, with the anharmonicity model capturing these dependencies well." (p. 4)

**Internal evidence.** Widths narrow from about 0.8 to 0.2-0.3 meV for II and III; that trend is clear. III points between T/Tc 2.7 and 5.8 lie 0.03 to 0.05 meV above the curve, several error bars. IV scatters by more than its variation. The widths are below the stated resolution (A-04).

**Literature.** Ref. [24] was not opened [C-011]. The fitted characteristic temperature is a free parameter; see C-04.

**Alternatives.** Other monotonic laws would fit; no test discriminates.

**Standard practice.** Report goodness of fit and the decay energy implied (P-2, P-9).

**Strongest reading.** Widths fall on cooling and follow a saturating curve approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** residuals and reduced chi-squared for each fit.
- **Summary:** The trend holds; peak III departs from the curve by several error bars.

### C-03: no frequency or width anomaly below Tc

**Check.** In Figs. 2b,c the positions and widths pass smoothly through T/Tc = 1 for I to III within error; IV is too noisy to test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No anomaly is visible at the quoted precision.

### C-04: printed fit parameters

**Claim (verbatim).** "Fitting parameters for the peak positions by anharmonicity model given by" (p. 26, Table S1 with Eqs. S3 and S4)

**Internal evidence.** Recomputed with T in the plotted units T/Tc. Table S1, peak III column (0.368, -0.034, x = 0.08): Eq. S3 gives about -9.2 meV at T/Tc = 11.3, where Fig. 2b shows 0. Table S2 for that peak (0.322, 0.36) gives a 20 meV width where Fig. 2c shows 0.8. Multiplying every x by 26 (the value of Tc in kelvin) reproduces all the curves (for example -0.002 meV and 0.82 meV). The printed definition x = Tc hbar w0 / 2kB is also dimensionally wrong, and the column headings label peaks II to IV as III to V. The corrected x values (T/Tc units: about 2 to 5 for positions, 6 to 25 for widths) disagree between position and width fits and mostly differ from hbar w/(2 kB Tc) (1.8, 2.8, 4.6, 4.9), so the fit is empirical.

**Literature.** Not applicable.

**Alternatives.** A transcription or unit error; the plotted curves themselves agree with the data.

**Standard practice.** Parameters should reproduce the plotted curves (P-7).

**Strongest reading.** The curves exist; the tables as printed do not generate them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S1, S2, Figs. 2b,c
- **Would settle it:** corrected equations and tables.
- **Summary:** As printed, the parameters miss the data by orders of magnitude; x is off by a factor of Tc.

### C-05: intensity falls, then rises below Tc

**Claim (verbatim).** "the intensity of each phonon mode in FM-EuCd2As2 reduces as temperature decreases but tends to increase below the Curie temperature" (p. 9)

**Internal evidence.** Fig. 2d, read at 600 dpi (±0.02): II stays at 0.43 to 0.47 from T/Tc = 2 down to 0.3 and rises to 0.50 and 0.54 only at the two lowest temperatures. III stays at 0.73 to 0.79 from T/Tc = 2.7 down to 0.6 and then climbs to 0.98. I scatters from 0.66 to 1.08 with a band of about ±0.15, including neighbouring low-T points of 0.81 and 1.05. So II rises only below about 0.3 Tc (8 K) and III below about 0.6 Tc (16 K), well inside the ordered phase. IV is not plotted, so "each mode" is not shown.

**Literature.** Not applicable.

**Alternatives.** Peak height against area matters: II narrows from 0.79 to 0.19 meV, and the paper does not say which is plotted. Focus or spot drift during cooling is not excluded (one cooldown apparently; P-8).

**Standard practice.** Define intensity, correct for the Bose factor, show repeats (P-5, P-8, P-10).

**Strongest reading.** In one data set, II and III gain intensity on cooling well below Tc (below about 8 and 16 K).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** integrated areas with uncertainties over a repeated cooldown.
- **Summary:** Only II and III clearly rise, and well below Tc rather than at it.

### C-06: enhancement attributed to spin-phonon coupling

**Claim (verbatim).** "We attribute the anomalous enhancements in Raman intensities below the Curie temperature are due to spin-phonon coupling." (abstract)

**Internal evidence.** The paper writes I(T) = |R + M<SiSj>/S^2|^2 and compares it qualitatively with Fig. 2d. No fit is made.

**Literature.** The cited theory [25] gives S(T) = (n0+1)|R + M<S0·S1>|^2 in its abstract [C-005]. The paper drops the thermal factor (n0+1). Calculation, n0+1 = 1/(1 - exp(-E/kB T)), divided out of the Fig. 2d readings, relative to 296 K:

| T (K) | 200 | 100 | 26 | 4.2 |
|---|---|---|---|---|
| II, raw | 0.945 | 0.585 | 0.455 | 0.54 |
| II, corrected | 1.26 | 1.16 | 1.17 | 1.39 |
| III, raw | 1.04 | 0.845 | 0.785 | 0.98 |
| III, corrected | 1.31 | 1.39 | 1.42 | 1.77 |

So most of the fall on cooling that the paper calls a trend is thermal occupation. A rise of about 20 to 25 percent between 26 and 4.2 K survives. The spin correlation function of a ferromagnet grows most steeply at Tc and is already large at 0.6 Tc; the measured rise is absent from Tc to 0.6 Tc (III) and to 0.3 Tc (II).

**Alternatives.** Temperature-dependent optical constants or resonance (the gap of this material moves strongly with magnetization [C-004]), focus drift, laser heating that holds the spot above the cryostat temperature (A-05), or the height/area choice. None is tested. The AFM crystal shows no rise (Fig. S9), which is the authors' best control, but it is a different crystal measured only down to 0.47 TN, while the FM rise of II starts near 0.3 Tc.

**Standard practice.** Bose correction and a fit to the measured magnetization or spin correlation (P-4, P-10).

**Strongest reading.** II and III gain intensity well below Tc; the cause is not identified. Spin-dependent scattering remains a possible explanation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2d, p. 5; C-005
- **Would settle it:** Bose-corrected integrated intensities, with repeats, fitted against the spin correlation from magnetization on the same crystal.
- **Summary:** The onset does not follow the magnetic transition and the thermal factor of the cited theory is omitted.

### C-07: rapid increase aligned with the FM transition

**Claim (verbatim).** "The temperature at which the rapid intensity increase is observed is well-aligned with the FM phase transition." (p. 5)

**Internal evidence.** Fig. 2d: the susceptibility steps at T/Tc = 1. At that temperature II (0.45) and III (0.79) equal their values at 1.5 to 2 Tc; the increase begins below about 0.6 Tc for III and 0.3 Tc for II, that is near 16 and 8 K against 26 K.

**Literature.** Not applicable.

**Alternatives.** Not applicable: the comparison is between two curves in one figure.

**Standard practice.** An onset temperature with uncertainty (P-7).

**Authors' reply considered.** Page 5 says the increase below Tc is gradual because of long-range order; that does not make the onset of a rapid increase coincide with Tc.

**Strongest reading.** The rise occurs inside the ordered phase, well below Tc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** denser temperature points with uncertainties between 4 and 35 K.
- **Summary:** The figure shows flat intensity through Tc and a rise only well below Tc.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
