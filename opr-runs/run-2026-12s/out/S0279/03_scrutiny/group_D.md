# Group D: Angular-jitter model

### D-01: Echo attenuation for 1/f angular noise

**Claim (verbatim).** "Hahn-echo attenuation function becomes [51] χ(2τ ) = (Γθ,eff τ )2 = (2√ln(2) ∂(2πν) ∂θ δθτ )2" (Sec. III C 2)

**Internal evidence.** Eq. (8) writes chi = (1/2pi) int_0^inf S F_H dw with F_H = 16 sin^4(w tau/2)/w^2. For Gaussian phase noise C = exp(-<phi^2>/2) and <phi^2> = (1/2pi) int_0^inf S |filter|^2 dw with |filter|^2 = F_H, so chi carries a further 1/2. With S_theta = 2 pi dtheta^2/w and D = d(2 pi nu)/dtheta, int sin^4(x)/x^3 dx = ln 2 gives <phi^2>/2 = 2 ln2 D^2 dtheta^2 tau^2, half the paper's 4 ln2 D^2 dtheta^2 tau^2. The paper's own dtheta_rms = sqrt((1/2 pi) int S dw) confirms that S_theta is one-sided in this sense.

**Literature.** Ref. 51 [C-001] defines a two-sided S = A/|w| with variance integrated over all w and obtains exp(-t^2 D^2 A ln2), t = 2 tau. The paper's S_theta, one-sided with the stated 1/2pi, corresponds to A = dtheta^2/2, which again gives 2 ln2 D^2 dtheta^2 tau^2.

**Alternatives.** A two-sided S_theta could absorb the factor; the paper states one-sided and uses it so for dtheta_rms.

**Standard practice.** P-11 departs.

**Strongest reading.** For a measured T2, dtheta and sqrt(S_theta) are sqrt(2) larger than printed: 1.8 becomes about 2.5 microdegrees and 36 about 51 n deg per root Hz, under the paper's own definitions. The field and temperature scalings are unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 8-10, p.8; C-001
- **Would settle it:** Recompute Eq. (8)-(9) with the 1/2, or state the spectral-density convention that removes it, and refit.
- **Summary:** The formula lacks a factor 1/2, so fitted angular noise is low by sqrt(2).

### D-02: Stretched-exponential convention

**Claim (verbatim).** "The coherence time T2 is extracted by fitting the echo decay to a stretched exponential exp −(2τ /T2 )β ." (Sec. III B)

**Internal evidence.** With this form the signal falls to 1/e at tau = T2/2. In Fig. 4b enlarged, all four fitted curves reach 1/e near tau = T2 on the labelled axis (about 140, 75, 107, 132 us against stated 142, 83, 108, 142), after removing the 50 us offsets. So either the axis is 2 tau or T2 was fitted as exp(-(tau/T2)^beta). Eq. (8)-(9) and App. F use the 2 tau form, so a mislabelled axis is a live explanation that the paper cannot confirm or exclude.

**Literature.** Ref. 51 [C-001] uses total time t = 2 tau.

**Alternatives.** A mislabelled axis would leave all numbers intact; a different fit formula would change T2 or dtheta by two.

**Standard practice.** P-12: not enough detail to tell which.

**Strongest reading.** T2 comes from stretched-exponential fits and relative changes are sound; which time variable the fit used is not established (factor of two).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, p.5; Fig. 4b, p.7
- **Would settle it:** State the fit function and axis used by the code and show one raw decay with its fit parameters.
- **Summary:** Fig. 4b reaches 1/e at tau = T2 on its labelled axis, so the time variable of the stated fit is not established.

### D-03: Exponent justifies 1/f noise

**Claim (verbatim).** "The measured stretched-exponential exponent β = 1.8 ± 0.3 ... at low temperature justifies this 1/f approximation" (Sec. III C 2)

**Internal evidence.** App. G gives 1.8 +/- 0.3 for T < 6 K and Br > 3000 G but plots no such set. Fig. 15, the only beta plot, shows mostly 1.1-1.7 below 6 K (one point near 2.0), and values from 1.1 to 2.5 elsewhere. The reference decay of Fig. 4b at 4 K, 2565 G looks close to exponential (beta about 1.4 by eye). The paper's own jitter model in Fig. 15 predicts beta near 1.8-1.9 at 3-5 K, above most of the points there.

**Literature.** Gaussian 1/f gives beta = 2; App. G itself says beta > 2 points to a different spectrum.

**Alternatives.** A mixture of a Gaussian term with exponential terms, or a different spectrum (Lorentzian, white), gives intermediate beta.

**Standard practice.** No test of the spectrum by multi-pulse sequences (P-13), which the paper leaves to future work.

**Strongest reading.** Some decays are steeper than exponential, consistent with slow noise; the shape of the spectrum is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 15, p.25; App. G
- **Would settle it:** CPMG or other dynamical-decoupling spectroscopy, and beta for the quoted subset.
- **Summary:** The quoted exponent is not shown, and the plotted low-temperature values are lower.

### D-04: Two-parameter model reproduces everything

**Claim (verbatim).** "A two-parameter extension, including dynamical angular fluctuations of the crystal axis, reproduces the full dataset across multiple setups and laboratories." (Abstract)

**Internal evidence.** Fig. 3c,d follow the pooled and 6.5 K data roughly, with misses of about 40-50 percent at 3.2-3.6 K. Fig. 19a (MD5, 5.6 K) has the jitter band at about 430-540 us near 1-2 kG against data near 160 us, and about 85-120 us near 5-6 kG against about 140 us. App. K fits per-setup amplitudes from 0.5 to 3.8 microdegrees, so the global values do not describe all setups.

**Literature.** None needed.

**Alternatives.** The agreement in Fig. 3c is at the best-T2 point of each temperature, with the model evaluated at that point's field.

**Standard practice.** No goodness of fit or residuals (P-2, P-9).

**Strongest reading.** With the jitter amplitude adjusted per run or setup, adding a term proportional to Br sin(theta) brings the model much closer to most data, especially at high field and at high temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 19a, App. K, Fig. 3c
- **Would settle it:** Residuals of a single fit to every data point, with per-run parameters declared.
- **Summary:** The model needs per-setup amplitudes and misses one series by a factor of three.

### D-05: Only two free parameters

**Claim (verbatim).** "Only two scalar parameters are free, δθext and αph" (Sec. III C 4)

**Internal evidence.** The same page raises dtheta_ext to 3.3 microdegrees below 4 K; Fig. 4c uses two further values for the two tightness states; App. K and Fig. 19d give further values per setup; Fig. 19 bands use them or the global ones without saying which. The gray external band in Fig. 19d steps at 4 K.

**Literature.** None needed.

**Alternatives.** The step below 4 K is attributed to the helium pump, which is plausible but is an added parameter chosen with the data.

**Standard practice.** P-6, P-8 depart. Marked not headline: the abstract's headline statement is the reproduction by the extension (D-04); this is the methods-section count of its parameters.

**Strongest reading.** The narrower statement that holds: the global fit (Eq. 11) has two free parameters above 4 K. The curve of Fig. 3 also uses a second amplitude below 4 K, and other figures use per-setup values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C 4, p.9; Fig. 19d
- **Would settle it:** List every fitted value, the data it was fitted to and the fit method.
- **Summary:** Two parameters describe the global fit above 4 K only; the same section adds a third value and others appear per setup.

### D-06: Per-setup split into external and phonon parts

**Claim (verbatim).** "δθext ∼ 0.4 µ◦ at 5.6 K and δθext ∼ 0 µ◦ to 0.3 µ◦ at 6.35 K while the Spinside setup results in δθext ∼ 1.2 µ◦ at 6.5 K, δθext ∼ 0 µ◦ to 0.6 µ◦ and δθext ∼ 2.3 µ◦ at 7 K depending on the tightness, and δθext ∼ 1.8 µ◦ at 7.5 K." (App. K)

**Internal evidence.** With alpha_ph = 0.28 m deg us and T1 from Eq. (7), dtheta_ph is about 0.19, 0.86, 1.13, 2.6, 5.4 microdegrees at 5.6, 6.35, 6.5, 7, 7.5 K, matching the phonon curve of Fig. 19d. The fitted totals are 0.5, 0.5, 1.4, 1.4/2.8, 3.8 (text). At 6.35 and 7 K (tight) the total is below the phonon part alone by about 40 and 45 percent, beyond the 10 percent quoted. At 7.5 K the text value (3.8) is 30 percent below, while the value plotted in Fig. 19d (about 4.8) is about 11 percent below, close to the uncertainty. The quoted dtheta_ext of 0-0.3, 0-0.6, 2.3 and 1.8 microdegrees at these temperatures do not follow (at 7.5 K, 1.8 would need a total near 5.7, against 3.8 in the text and 4.8 plotted). The 5.6 K value follows (0.46); 6.5 K follows only roughly (0.8-1.0 against 1.2).

**Literature.** None.

**Alternatives.** A setup-dependent phonon term or a temperature offset between setups would contradict the stated setup independence.

**Standard practice.** P-8 departs.

**Strongest reading.** The fitted totals are what they are; the decomposition into external and phonon parts is inconsistent with them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. K, p.27-28; Fig. 19d; Eq. 7, 11
- **Would settle it:** Refit all series jointly with one alpha_ph and report residuals and the implied external amplitudes.
- **Summary:** Several fitted totals are smaller than the phonon term they are said to contain.

### D-07: Orbach amplitude linear in sensitivity

**Claim (verbatim).** "The fitted Orbach amplitude a(Br ) depends linearly on the resonant field or equivalently on the angular sensitivity ∂ν/∂θ" (Fig. 18 caption)

**Internal evidence.** Inset enlarged: a is about 295, 500, 1155 at 21.4, 31.5, 59.7 GHz/rad. A straight line passes near them but extrapolates to about -190 at zero sensitivity, so a is not proportional to the sensitivity (a over sensitivity rises 14, 16, 19). Eq. (10) requires proportionality. Three fields, one degree of freedom; blue series has two points, so the uncertainty on its amplitude, not stated, limits how firmly a zero intercept is excluded. The caption says linear, which the plotted line satisfies; Eq. (10) needs proportional.

**Literature.** None.

**Alternatives.** A quadratic component, expected for fast phonon noise, or a field-independent negative offset in the subtraction.

**Standard practice.** Fit parameters and uncertainty on the slope are not given (P-6).

**Strongest reading.** The extra high-temperature rate grows with field at three fields, apparently somewhat faster than proportionally. The single alpha_ph still follows the high-temperature data (Sec. III C 3, "suffices to match the high-temperature dataset"; Fig. 3c above 7.5 K), so a caveat is what is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 18 inset, p.27
- **Would settle it:** Measure a(Br) at more fields, up to 12 kG, and fit a free power law.
- **Summary:** The amplitude rises with field, but three points with a negative intercept do not show the proportionality the model assumes.

### D-08: Field growth selects the angular phonon pathway

**Claim (verbatim).** "The linear growth of a(Br ) therefore selects the angular pathway." (App. J)

**Internal evidence.** The argument excludes modulation of Delta, whose sensitivity is field independent. It does not address how fast phonon noise enters an echo. An Orbach process fluctuates on the excited-state lifetime, far shorter than tau; fast noise gives exponential decay with a rate proportional to (d nu/d theta)^2 times a correlation time, not the quasi-static 1/f Gaussian form of Eq. (10) that yields a rate linear in the sensitivity.

**Literature.** Refs 52 and 53 concern NV centres, where ref. 53 attributes decoherence to zero-field-splitting modulation [C-004, C-005]; neither shows local axis jitter.

**Alternatives.** Field-dependent spectral diffusion from bath spins, temperature offsets, or errors in T1 subtracted from 1/T2 (Fig. 2 scatter).

**Standard practice.** A tier-3 mechanism needs a microscopic estimate or an independent test; the paper says a first-principles derivation is still needed (Sec. III C 3; App. J, last paragraph), and the abstract calls the phonon origin assumed. The limitation is stated and the headline text does not ignore it.

**Strongest reading.** There is an extra rate that tracks the Orbach exponential and grows with field. Its microscopic origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. J, p.27; Eq. 10; C-004; C-005
- **Would settle it:** An estimate of the phonon-induced tilt amplitude and correlation time, giving the rate and its field power law.
- **Summary:** The quasi-static form used does not apply to fast phonon noise, so the field law does not identify the mechanism.

### D-09: NV precedent

**Check.** Ref. 53 computes NV T2 from two-phonon modulation of the zero-field splitting [C-005]. Ref. 52 is experimental and finds T2 near 0.5 T1 under dynamical decoupling [C-004], not under a Hahn echo. The statement as worded holds; neither concerns angular jitter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Summary:** The cited works report phonon-limited NV T2 following T1.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
