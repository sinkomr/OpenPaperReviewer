# Group B: Spectroscopy protocol and extraction of the spectral function

Passages re-read: Sec. II (p. 3, Fig. 2), Sec. III (pp. 3–5, Fig. 3, Eqs. 1–3), Sec. IV p. 5 and footnote [46], App. A, App. B (Fig. 8), Fig. 4 at 220 dpi; Ref. [8].

### B-01: Waiting time optimized until spectra stop changing

**Check.** Fig. 2 shows ejection spectra at 1/(k_F a)=0.48(5) for waiting times 0–5 ms; the peak moves from near 0 toward −1.1 E_F and the 4 and 5 ms spectra are similar and close to the FDA curve. The procedure is as described, though shown at one interaction strength and the waiting time finally used is not stated (Q-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Ejection spectra describe thermal equilibrium

**Claim (verbatim).** "This demonstrates that the presented ejection spectra indeed describe the thermal equilibrium state of the heavy Fermi polaron." (Sec. II, p. 3)

**Internal evidence.** Fig. 2 establishes that, at one interaction strength (1/(k_F a)=0.48), the ejection spectrum stops changing after a few ms and then agrees with the FDA equilibrium prediction. Stationarity is necessary for equilibrium but does not demonstrate it. The waiting time used for each dataset is not given; no relaxation series is shown for attractive interactions, near unitarity, or for the lower-density samples of Sec. V, where τ_F is about 4.5 times longer (E_F falls from 32 to ~7 kHz, recomputed from the stated densities). The paper notes that the waiting times are comparable to the repulsive-polaron lifetime [42], which means losses and heating occur on the same time scale, but their size is not reported.

**Literature.** Ref. [39] (C-009, abstract) shows that in equilibrium injection and ejection spectra are related by detailed balance; that relation is the direct test of equilibrium, and the paper says it is pursued in the unpublished Letter [35].

**Alternatives.** (i) A long-lived non-thermal steady state (for example a molaron/polaron population ratio not yet thermalized) would also be stationary. (ii) Loss and heating during ms-long waits could change the state the spectrum reflects. (iii) Slower relaxation at lower density (Sec. V). Nothing in the paper excludes these beyond the single Fig. 2 series.

**Standard practice.** P-34 and P-35: a demonstration of a thermal state normally shows relaxation across the conditions used and a temperature-sensitive check, such as detailed balance between protocols (P-38). Here one series is shown.

**Strongest reading.** At 1/(k_F a)=0.48 and T/T_F=0.19 the ejection spectrum is stationary after the chosen wait and consistent with the FDA equilibrium prediction; equilibrium at other interactions and at higher T/T_F is assumed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 2; C-009
- **Would settle it:** A detailed-balance test, Iej(−ω) = Iinj(ω)exp[β(ΔF−ω)], on the measured injection and ejection spectra at several interactions and temperatures, together with the waiting-time series for each condition.

### B-03: Quadratic response at low drive, saturation at α ≈ 0.6

**Check.** Fig. 3 and Fig. 8 show the rescaled data following the FGR quadratic line (dotted) at small Ω0/Ω̃_FDA and flattening near α ≈ 0.55–0.65. Breakdown of linear response at strong drive is as reported in Ref. [8] (C-007).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Same response for all interaction strengths and both methods

**Claim (verbatim).** "We find the same response for all interaction strengths and for both spectroscopic methods upon rescaling the drive strength by Ω̃FDA." (Sec. III, p. 4)

**Internal evidence.** Fig. 3 (six interactions each, "representative selection") shows approximate collapse. Fig. 8, which shows all 13 ejection interaction strengths with error bars, shows a systematic spread: at Ω0/Ω̃_FDA ≈ 1, α ≈ 0.6–0.7 for 1/(k_F a) = −1.02 and −0.71, ≈ 0.5 for intermediate values, ≈ 0.4 for +0.54 and ≈ 0.3 for +0.96 (read from the figure at 220 dpi). The +0.96 points depart from the fitted curve by far more than their error bars. The fitted parameters also differ between methods: C0 = 0.615(8) vs 0.64(1), C1 = 1.96(6) vs 1.74(6) (App. B), so "the same" response for both methods holds approximately, not within the quoted uncertainties.

**Literature.** No outside source bears on this specific collapse.

**Alternatives.** The spread could reflect error in the FDA-predicted peak amplitude used for rescaling (largest on the repulsive side, where Sec. IV finds FDA peak positions off), or a genuinely interaction-dependent nonlinear response.

**Standard practice.** P-19, P-18: the main-text figure is a selection; the extended data show the spread.

**Strongest reading.** Collapse is approximate for |1/(k_F a)| ≲ 0.5; the most repulsive ejection data fall well below the common curve.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, App. B
- **Would settle it:** Fits of C0 and C1 per interaction strength, with uncertainties, to show whether one desaturation function is adequate.

### B-05: Spectral function extracted slightly above linear response

**Claim (verbatim).** "As a preliminary step, we demonstrated that the spectral function I can be extracted from the measured transferred fraction α also slightly above the regime of validity of linear response theory" (Sec. VI, p. 6)

**Internal evidence.** The scheme (Eqs. 2–3) is calibrated only at the polaron peak, assumes the correction depends on α alone, and is then applied to every frequency of every spectrum, including the high-frequency tails. The calibration uses rescaling by the FDA prediction, so it is not independent of that theory. Fig. 8 shows the calibration is not interaction-independent at the repulsive end (B-04). The paper itself reports that the treatment fails at higher T/T_F ("mismatch at the polaron peak", Sec. V; flat-top predicted spectra, App. E). Corrections at the peak are large where used: at α=0.5 the ejection correction is +83%, at α=0.3 +20% (recomputed from Eq. 2 with C0=0.64, C1=1.74). The headline theory comparisons are made in α-space, applying the inverse of Eq. (2) to the theory, so they do not depend on the correction being exact, as long as both are treated the same way.

**Literature.** Ref. [8] (C-007) supports the linear-response framework, not the heuristic.

**Alternatives.** Frequency-dependent saturation (off-peak response differs from on-peak at the same α) is not tested.

**Standard practice.** P-37: drive-strength scans at several detunings, not only at the peak, would validate an α-only correction.

**Strongest reading.** At T/T_F = 0.19 a two-parameter empirical correction, calibrated on peak drive-strength scans and anchored to FDA amplitudes, maps α to I approximately; its validity off-peak, at the most repulsive interactions and at higher T/T_F is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)–(3), Fig. 8, Sec. V, App. E; C-007
- **Would settle it:** Drive-strength scans at several detunings across the line, including the tails, at each interaction and temperature, showing that one α-only correction holds.

### B-06: ξ ≈ 0.3

**Check.** For a Blackman window w(t) = 0.42 − 0.5cos(2πt/τ) + 0.08cos(4πt/τ), (1/τ)∫w²dt = 0.42² + 0.5²/2 + 0.08²/2 = 0.3046 (recomputed; by Parseval this equals the stated frequency integral of S_τ divided by τ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Resolution 0.14 E_F and 0.22 E_F

**Check.** Numerically, the half-power full width of a Blackman window's spectrum is 1.65/τ (recomputed). With τ = 372 µs and 230 µs this gives 4.43 kHz and 7.17 kHz, i.e. 0.138 E_F and 0.224 E_F for E_F/h = 32 kHz, matching the stated values.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: α < 0.3 in the strongly interacting regime

**Claim (verbatim).** "Note that in the strongly interacting regime, where the spectral response is broad, this procedure leaves the results essentially unchanged since the transferred fraction remains small, α < 0.3." (Sec. III, p. 5)

**Internal evidence.** Fig. 4 (read at 220 dpi) shows ejection peak transferred fractions of about 0.35 at 1/(k_F a) = −0.03(4), and about 0.5–0.55 at +0.32(5), +0.41(5) and +0.69(6); injection at −0.01(4) peaks near 0.35 (data) to 0.4 (theory). These are strongly interacting spectra with α above 0.3. With the App. B parameters, Eq. (2) changes α by +20% at α = 0.3, +28% at 0.35 and +83% at 0.5 for ejection (recomputed). The correction is therefore neither confined to α < 0.3 nor "essentially" negligible near resonance.

**Literature.** Not applicable.

**Alternatives.** "Strongly interacting regime" might be meant narrowly (|1/(k_F a)| ≲ 0.1); even then Fig. 4 at −0.03 and −0.01 exceeds 0.3.

**Standard practice.** P-3, P-5: a statement about the size of a correction should match the figure.

**Strongest reading.** Near unitarity the peak α is 0.3–0.4 and the correction is 20–30%; at +0.3 to +0.7 the ejection peaks reach α ≈ 0.5–0.55 and the correction is large (+83% at α = 0.5). Because the theory is passed through the same inverse transform, the comparisons in α-space are not invalidated by this.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (ejection panels −0.03, +0.32, +0.41); App. B (C0, C1); Eq. (2)
- **Would settle it:** A table of peak α and applied correction for each spectrum in Figs. 4 and 7.

### B-09: Predictions contain no free parameters

**Claim (verbatim).** "Importantly, the predictions contain no free parameters [46]." (Sec. IV, p. 5)

**Internal evidence.** No parameter is fitted to the spectra themselves: FDA and Chevy use measured E_F, T/T_F and 1/(k_F a). But the curves shown pass through (i) the desaturation function with C0, C1 fitted to drive-strength data, two per protocol, and (ii) for ejection, subtraction of a background transfer measured without a pulse (App. B, size not given). The calibration rescales drive strength by FDA predictions (Ω̃_FDA), so the FDA curve's amplitude near the peak is partly anchored by construction; footnote [46] correctly notes that the calibration uses separate measurements, averaged over interactions. Peak positions and line shapes are untouched by this anchoring.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-13, P-33: list all quantities that enter the theory curves and how each was fixed.

**Strongest reading.** No parameter is adjusted to the spectra; two calibration constants per protocol, fitted to separate drive scans normalized by FDA, and a background offset enter the comparison.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, App. B, footnote [46]
- **Would settle it:** A statement listing every calibrated input with its value, including the ejection offset.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-03, D-01, E-03, E-05), B-05 (E-11), B-09 (C-02, C-03, F-01)
- Registry changes made in this phase: none
