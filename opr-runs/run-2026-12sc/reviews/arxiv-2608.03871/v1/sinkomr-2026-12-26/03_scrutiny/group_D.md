# Phase 3: Group D, Quantitative discrepancy and three-tone model

### D-01: Single-mode reduction fails quantitatively

**Claim (verbatim).** "we demonstrate that a conventional single-mode reduction fails to capture the system quantitatively: the predicted AC Stark shift is severely underestimated" (Abstract; p.4)

**Internal evidence.** The predicted 3.2 MHz follows from F = 175 MHz, a value whose origin is not given (p.3 states it without relating it to +12 dBm). The measured shift is about 7.3 MHz. Cross-check by this review from the authors' data [C-008]: in the Fig. 2(b) setting (-8 dBm, Δ12 = 80 MHz) the midpoint resonance is shifted by about 0.40 ± 0.10 MHz. A pump-only shift scales as power/Δ12², a factor 16 to the Fig. 2(c) setting, giving about 6.4 ± 1.6 MHz, consistent with the measured value (assumes the same line transmission at ±40 and ±100 MHz).

**Literature.** Stark shifts are the standard in-situ photon-number calibration [C-005].

**Alternatives.** A drive amplitude about 1.5 times the one used (about 265 MHz) accounts for the shift with no quantum effect. It does not by itself reproduce the narrow window and flat baseline: equal tones force Geff = half the shift, while the data look like a much weaker pair drive.

**Standard practice.** An independent calibration of F is needed (P-12).

**Strongest reading.** With the parameters used, no model in the paper reproduces the measured positions; that the reduction underestimates the Stark shift is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 2(c); C-008
- **Would settle it:** Independent calibration of each tone's intraresonator amplitude (single tone on, measure the shift against power).
- **Summary:** The model as run does not match the data, but the shift deficit depends on an uncalibrated drive amplitude and the data's lower-power panel implies a much larger one.

### D-02: Failure caused by dropped drive fluctuations

**Claim (verbatim).** "This failure stems from a strict physical boundary: the reduced model discards the drive-tones’ quantum fluctuations, thereby underestimating the AC Stark shift and missing the saturation of the parametric population." (p.2; p.4)

**Internal evidence.** Eqs. (1), (2) with κD[a] can be solved without any tone decomposition. This review did so twice at F = 175 MHz, by two numerical routes (05_methods.md, Topic 1). The linear resonance is at -2.95 to -3.5 MHz, not -7, and the midpoint photon number follows the single-mode reduction with the same dissipator: 4.42, 4.75, 4.21, 2.30 at -7.26, -6.7, -6, -4 MHz against 4.52, 4.77, 4.22, 2.30. The stored three-mode curve gives 1.88, 2.02, 2.08, 0.42.

**Literature.** Displacing strong pumps into classical fields and keeping one quantum mode is the established treatment, including for two pumps on one cavity [C-001]. The cited pump-counting method [C-002] treats one drive; the multi-mode method [60] is unpublished.

**Alternatives.** The three-mode model gives each Fourier component its own commutator and vacuum noise, although there is one physical oscillator. This lets pairs of pump-mode photons be created resonantly: stored pump occupations reach 1.3-1.7 against 0.77 for the coherent drive.

**Standard practice.** The reduction should be checked against the unreduced equations (P-13).

**Strongest reading.** Nothing narrower: for the stated model the drive-tone fluctuations do not produce an extra Stark shift or saturation.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (2); paper: Fig. 2(c); paper: Fig. 4(b); C-008
- **Would settle it:** Solve the time-dependent Eqs. (1)-(2) directly and compare with both reductions.
- **Summary:** An exact solution of the paper's own one-oscillator, two-drive model agrees with the single-mode reduction, not with the three-mode one.

### D-03: Three-tone model reproduces experiment

**Claim (verbatim).** "Instead, we show that a full three-tone quantum description accurately reproduces the experimental observables." (Abstract; p.2)

**Internal evidence.** Fig. 4(b) shows only a photon number, which the experiment did not measure, and no S21 from the three-mode model appears. Its curve is above half maximum from about -10.7 to -5.2 MHz: centred near the measured window (-9.1 to -6.7 MHz) but more than twice as wide, and a photon number is not a spectral window. Outside the window the stored occupations n1 + n2 are 1.7 to 2.1, which by the cross-Kerr term implies a resonance shift of about 3.6 to 4.5 MHz (4.7 to 5.5 MHz with the extra detuning term found in the script, 05_methods.md), against 7.1 to 7.6 MHz measured [C-008]. The text also says the treatment prevents "quantitative parameter fits" (p.5).

**Literature.** No opened source supports the three-mode construction [C-002].

**Alternatives.** The position of the stored curve includes the unstated detuning term: without it the same model's curve sits about 1.05 MHz toward zero detuning, centred near -7 MHz. The independent vacua also enter (D-02).

**Standard practice.** "Accurately reproduces" needs the model's prediction of the measured quantity (P-8).

**Strongest reading.** The three-mode model, as coded, puts its enlarged midpoint population in roughly the measured detuning range. That is not a reproduction of an observable.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); paper: Fig. 4(b); paper: p.5; C-008
- **Would settle it:** Compute S21 from a model that solves Eqs. (1)-(2) with calibrated parameters and overlay it on Fig. 2(c).
- **Summary:** No three-tone spectrum or measured quantity is compared with data, and the implied resonance position falls well short of the measured one.

### D-04: Three-mode Lindblad recovers shift and saturation

**Claim (verbatim).** "This successfully recovers both the additional AC Stark shift and the photon-number saturation, see Fig. 4(b)." (p.4)

**Internal evidence.** The shipped mesolve scripts use H = -(Δ - 2K) a†a + K a†²a² for every mode, an extra shift of about 1.05 MHz not in the paper's equations. This review's steady-state solution of the three-mode model reproduces the stored points with that term (at -4 MHz n3 = 0.43 with it and 0.86 without, stored 0.42; at -6 MHz n1, n3 = 1.14, 2.07 with it, stored 1.15, 2.08).

**Literature.** No published basis for the three-mode quantization was found [C-002].

**Alternatives.** The saturation at about 2 photons comes from transfer into the independent pump modes (D-02).

**Standard practice.** Cutoffs and Hamiltonian should match the text (P-14).

**Strongest reading.** The three-mode model as coded gives the plotted curve; it does not describe the device.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: Eqs. (3), (4); C-008
- **Would settle it:** Remove the extra term, and compare with a direct one-oscillator solution.
- **Summary:** The saturation is absent from the exact solution of the same physics, and the stored curve includes a detuning term not in Eqs. (3)-(4).

### D-05: TWA recovers enhanced shift

**Claim (verbatim).** "Crucially, the bright parametric window simultaneously shifts toward lower detunings, successfully recovering the enhanced AC Stark effect, cf. Figs. 2(c) and 4(b)." (p.4)

**Internal evidence.** The stored TWA curve is broad, stays above 1 photon from below -15 MHz to about -5 MHz and has no window edges; the measured window is -9.1 to -6.7 MHz. It also differs from the three-mode quantum curve it is said to agree with (1.5 against 0.4 photons at -12 MHz). Its noise enters three independent mode equations.

**Literature.** Truncated Wigner is an approximation with validity conditions that favour large occupations [C-006].

**Alternatives.** The inward pull can come from the duplicated vacuum noise; the exact single-oscillator solution has midpoint occupation about 4.4 at -7.26 MHz.

**Standard practice.** No validity check or trajectory count is given (P-15).

**Strongest reading.** The TWA of the three-mode model gives a broadened, displaced window; this does not show that the device behaves so.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); paper: Fig. 4(b); C-006
- **Would settle it:** TWA of the single physical oscillator under both drives, compared with the exact solution.
- **Summary:** The TWA curve is built on the same three independent vacua and disagrees with both the exact solution and the measured window.

### D-06: K/κ invalidates mean field

**Claim (verbatim).** "the ratio K/κ ≈ 1.6 in our device dictates that single-photon fluctuations exceed the cavity linewidth. This invalidates the mean-field reduction." (p.4)

**Internal evidence.** 523/324 = 1.61. K > κ means the midpoint oscillator itself must be treated quantum mechanically, which the single-mode Lindblad model does. For the pumps, 100 MHz off resonance, the exact solution (Topic 1) shows no sizeable effect.

**Literature.** Number splitting [C-007] concerns a dispersively coupled qubit and a resonant cavity population, not pumps detuned by many linewidths.

**Alternatives.** Pump fluctuations are filtered by the resonator at large detuning.

**Standard practice.** The inference needs a calculation, which contradicts it (P-13).

**Strongest reading.** Kerr shifts per photon exceed the linewidth, so midpoint-mode mean-field theory alone is insufficient.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (2); C-007
- **Would settle it:** The comparison in Topic 1 repeated by the authors.
- **Summary:** The ratio is right, but it does not invalidate the reduction: the exact solution agrees with the single-mode model.

### D-07: Deep few-photon limit

**Claim (verbatim).** "all three interacting tones operate in a deep few-photon limit, i.e., the quantum variance of the drives becomes dynamically dominant over dissipation." (p.2; Abstract)

**Internal evidence.** Coherent pump occupations are about 0.8 each at F = 175 MHz (about 1.7 if F is 265 MHz) and the midpoint mode up to about 5.

**Literature.** [C-001] treats strong pumps as classical fields.

**Alternatives.** The claimed dominance comes from the three-mode model (D-02).

**Standard practice.** No quantity comparing variance and dissipation is defined.

**Strongest reading.** All three tones hold at most a few photons.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: Eq. (5)
- **Would settle it:** Define the comparison and compute it in the one-oscillator model.
- **Summary:** The tones hold few photons, but dominance of drive fluctuations over dissipation is not established.

### D-08: Spectral density discrepancy

**Check.** A measured spectral-density array is in the Zenodo archive, but the paper's comparison is in [40], which is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** The supplement's PSD comparison.
- **Summary:** The analysis is in the missing supplement.

### D-09: Quantum variance dictates steady state

**Claim (verbatim).** "within this truncated space, we conclusively demonstrate that the quantum variance of the pump occupations fundamentally dictates the experimental steady state." (p.5)

**Internal evidence.** Figs. 4(b,c) are simulations. No measured photon number or Wigner function is shown.

**Literature.** No support [C-002].

**Alternatives.** See D-02.

**Standard practice.** A demonstration would need the model to predict a measured quantity (P-7).

**Strongest reading.** Nothing narrower about the experiment.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: Eqs. (1), (2); C-008
- **Would settle it:** Measure the midpoint-field photon number or quadratures and compare.
- **Summary:** The experimental steady state was not measured in this quantity, and the variance effect is absent from the exact model.

### D-10: Physicality of distributions

**Check.** Too vague to test as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Would settle it:** Name the distributions and the physicality criterion violated.
- **Summary:** It is not said which distributions or what is unphysical, and no result in the body shows it.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 5 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
