# Scrutiny, group B: Oscillations and fit

### B-01: The 8.2 GHz oscillation

**Claim (verbatim).** "The response contained two coherent acoustic components with frequencies of … f2 = 8.2 GHz." (Abstract; Sec. III; Fig. 1(b); Table I)

**Internal evidence.** Fig. 1(a) and (b) both show a slow oscillation with minima near 160 ps and maxima near 100 and 215 ps. 0.0518 rad/ps / 2π = 8.24 GHz (period 121.3 ps). The digitized residual (methods Topic 2) has its dominant spectral peak at 8.0 GHz, and a refit gives 8.19 ± 0.19 GHz. The same feature survives when the background is refitted as an exponential or a quadratic.

**Literature.** Coherent acoustic oscillations are an ordinary feature of pump-probe reflectivity in thin films [C-004], including BaFe2As2 films [C-003].

**Alternatives.** A background-subtraction artefact: a smooth monotonic background cannot easily make two maxima and a minimum, so this is unlikely. A magnetic or electronic oscillation: not discussed, but not expected to be this slow.

**Standard practice.** A Fourier spectrum, an uncertainty and a repeat scan would normally be shown (P-2, P-6). The record holds about two periods, so the frequency is good to roughly ±1 GHz at best.

**Strongest reading.** A damped oscillation near 8 GHz is present in the residual. Its identification as a particular acoustic mode is judged separately (D-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in raw and residual traces; spectrum and refit give about 8 GHz.

### B-02: The 33 GHz oscillation

**Claim (verbatim).** "The response contained two coherent acoustic components with frequencies of f1 = 33 GHz" (Abstract; Sec. III; Fig. 1(b); Table I)

**Internal evidence.** 0.2074 rad/ps / 2π = 33.0 GHz. In Fig. 1(a) a short-lived oscillation is visible before about 70 ps (minima near 22 and 52 ps). In the digitized residual, 14-120 ps, the peak nearest to it is at 29 GHz; over the whole record there is no distinct peak at 33 GHz (the largest near it are at 27 and 31 GHz, comparable to noise). A free refit of the same model gives 28.6 ± 1.5 GHz, and other starting points give 25.6 GHz and other values with almost the same residual. Between 70 and 140 ps the two-component model is worse than the 8 GHz term alone (rms 0.64 against 0.49, units 1e-3; Topic 3).

**Literature.** Ba-122 film oscillations of tens of GHz have been reported [C-003], so the range is plausible.

**Alternatives.** Noise: an AR(1) surrogate fitted to the late record makes a band peak as large as the early one unlikely (p below 0.01), so something is there before 120 ps; over the full record it is not significant (p about 0.16). Time-domain Brillouin scattering in the film or substrate [C-003, C-008]: not considered in the paper.

**Standard practice.** A spectrum, repeat scans and a frequency uncertainty (P-2, P-6). None is given. About two visible cycles limit the resolution to several GHz.

**Strongest reading.** A short-lived oscillation of roughly 25-35 GHz is present before about 70 ps. The value 33 GHz, and an oscillation continuing to about 140 ps as modelled, are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a,b), Table I
- **Would settle it:** Repeated scans with error bars and a spectrum of the early window, with higher signal to noise.
- **Summary:** A short-lived feature near 25-35 GHz exists; 33 GHz is not fixed by the data.

### B-03: The two-component logistic model

**Claim (verbatim).** "The acoustic response was analyzed using a modified logistic-function model" (Abstract; Sec. III, Eqs. (1)-(2); Table I; Fig. 1(b))

**Internal evidence.** Evaluating Table I reproduces the plotted curves (L1 peak 1.25e-3 at 58 ps, FWHM 70.6 ps; L2 peak 0.95e-3, FWHM 162.4 ps). Against the digitized data (14-362 ps, units 1e-3) the rms is 0.69 with no model, 0.48 with R1+R2, 0.47 with R2 alone and 0.70 with R1 alone. R1 helps at 14-70 ps (0.73 to 0.60) and hurts at 70-140 ps (0.49 to 0.64): at 83 ps the fit is -0.5 and the data about +0.6. A least-squares refit of the same 14-parameter form reaches 0.35, with mode-1 envelope parameters undetermined (standard errors larger than the values). So Table I is neither a least-squares optimum on the plotted data nor unique.

**Literature.** Eq. (1) is attributed to [6], which could not be read [C-006].

**Alternatives.** Two plain damped sinusoids (8 parameters) reach rms 0.455, already below the Table I curve.

**Standard practice.** Fit window, objective, constraints, uncertainties and residuals (P-4, P-6, P-10). None is given; kg is 0.111 for both modes, which suggests a constraint that is not stated.

**Reply considered.** The sentence only says which model was used. It is judged as the paper's method for its headline result, so what that method can determine is at issue.

**Strongest reading.** The analysis was done with this model, and it draws the slow oscillation well. Its envelope parameters, especially for mode 1, are not determined by the data and should not carry physical conclusions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1(b)
- **Would settle it:** The fit with stated weights and window, parameter covariances, plotted residuals, and comparison with simpler damped-oscillator models.
- **Summary:** Fit is not unique; the 33 GHz term does not improve the overall residual.

### B-04: Envelope widths

**Claim (verbatim).** "The fitted logistic components have characteristic widths F W HML1 = 70.6 ps and F W HML2 = 162.4 ps" (Sec. III; Fig. 1(c))

**Internal evidence.** Recomputed from Table I: 70.6 ps (half points 32.0 and 102.7 ps) and 162.4 ps (75.4 and 237.8 ps). The arithmetic is exact. No uncertainty is given. In the refit of the digitized data the mode-1 parameters are undetermined. Mode 2 rises near 44 ps and decays near 201 ps, a width of about 162 ps, close to the paper's value although both times differ. Other solutions of similar quality give somewhat different mode-2 times.

**Literature.** Not applicable.

**Alternatives.** Other envelope shapes or other minima of the same model give other widths.

**Standard practice.** Uncertainties from the fit covariance (P-6).

**Effect.** The conclusion drawn from the widths, that f1 is the shorter-lived, stands on the traces themselves (Sec. III, Fig. 1(b); B-05), so the missing uncertainty and the undetermined mode-1 value call for a caveat.

**Strongest reading.** These are the widths of the plotted curves, not measured widths with any stated precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1(c)
- **Would settle it:** Parameter uncertainties from repeated scans and a fit covariance.
- **Summary:** Arithmetic is right; no uncertainty, and the mode-1 width is undetermined.

### B-05: The faster oscillation dies first

**Claim (verbatim).** "the high-frequency f1 mode is noticeably shorter-lived than the low-frequency f2 mode." (Sec. III)

**Internal evidence.** In sliding 120 ps windows the 30-36 GHz amplitude is 0.46-0.49 (units 1e-3) for windows starting at 14-40 ps and about 0.2, near the noise, for later ones, while the 6-10 GHz amplitude stays above 0.4 for windows starting up to 130 ps. The qualitative ordering therefore holds without the logistic model.

**Literature.** Stronger damping of higher frequencies is expected (reviewer's knowledge, not checked against a source).

**Alternatives.** Escape of a short pulse from the probed region would give the same ordering without any mode coupling.

**Standard practice.** Decay times with uncertainties.

**Strongest reading.** The faster oscillation is no longer seen after roughly 100 ps while the slower one persists. No lifetime ratio is established (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordering is visible independently of the fit.

### B-06: Delayed onset of the slow mode

**Claim (verbatim).** "The delayed onset of the lower-frequency mode" (Sec. III; Fig. 1(c))

**Internal evidence.** Table I places the half-rise of L2 at 75.5 ps. The data are positive from about 65 ps with no earlier 8 GHz swing, so a later build-up than the fast feature is suggested. A refit of the same model gives tg,2 = 44 ± 5 ps. Two damped sinusoids that both start at zero delay, with no build-up, give rms 0.455 against 0.48 for Table I, so the data do not require a delayed onset. The signal before 60 ps also contains the fast feature, background uncertainty and noise of about 0.4e-3.

**Literature.** Not applicable.

**Alternatives.** A wave that reaches its detecting region late (propagation), or the choice of background and envelope shape, would also give an apparent delay.

**Standard practice.** Onset time with uncertainty, tested against background choice (P-4).

**Strongest reading.** The slow oscillation is not clearly seen before roughly 45-75 ps. The onset time is model dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b,c), Table I
- **Would settle it:** Refit with free onset, uncertainties and several background models, on repeated scans.
- **Summary:** Some delay is suggested; its size depends on the fit.

### B-07: FWHM as lifetime

**Claim (verbatim).** "The full width at half maximum (FWHM) of Li (t) can be used as an estimate of the phonon-mode lifetime." (Sec. III, below Eq. (2))

**Internal evidence.** The width of Li combines the growth time, any plateau and the decay. For mode 2, td - tg = 162.1 ps is nearly the whole width, while the decay constant 1/kd is 19 ps. Neither this width nor 1/kd has been shown to be a phonon lifetime.

**Literature.** In picosecond ultrasonics the detected stress pulse depends on the optical, electronic and acoustic properties of the material [C-007]; signal duration is therefore not by itself a scattering time (reviewer's reasoning).

**Alternatives.** Width set by propagation and interface leakage rather than by phonon scattering.

**Standard practice.** Separate decay rates from generation and detection effects.

**Strongest reading.** The width estimates how long the fitted feature lasts in the reflectivity signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)
- **Would settle it:** Thickness-dependent measurements separating escape from intrinsic damping.
- **Summary:** Signal duration is not shown to equal phonon lifetime.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-05, B-06
- Registry changes made in this phase: none
