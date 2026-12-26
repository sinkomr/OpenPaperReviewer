# Phase 3: Group B: Models of the temperature dependence

### B-01: TLS exclusion

**Claim (verbatim).** "the TLS model cannot explain the observed temperature dependence of the frequency and quality factor in our granular aluminum resonators" (Sec. V B, p.7)

**Internal evidence.** Eq. 6 gives a negative shift below about 0.44 hf0/k. Recomputed with the stated Γ = 0.5×10⁻⁴ it is −24 kHz at 150 mK relative to 27 mK. A stronger bound follows from the data: measured total loss is about 5×10⁻⁷, so TLS can shift f0 by at most about 0.24 kHz in magnitude between 27 and 150 mK, against +47 kHz observed.

**Literature.** [39] gives the same sign rule, with a minimum frequency near T = ħω/2k [C-002].

**Alternatives.** TLS with a strongly non-uniform density of states, or driven out of equilibrium, is not treated; the paper assumes weak energy dependence.

**Standard practice.** Bounding TLS by the measured loss is the standard check (P-9); it supports the conclusion.

**Strongest reading.** The claim as written, for the standard TLS model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 6–7, Fig. 5; C-002
- **Summary:** Wrong sign and, bounded by measured loss, about 100 times too small.

### B-02: Size of the plotted TLS shift

**Check.** The sentence says Γ = 0.5×10⁻⁴ corresponds to about 15 kHz. Eq. 6 with f0 = 7.53 GHz gives −16.6, −23.6 and −21.2 kHz at 100, 150 and 200 mK relative to 27 mK, and Fig. 5a shows about −25 kHz. 'Comparable and of the wrong sign' stands; the number 15 kHz is low.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 6, Fig. 5a
- **Would settle it:** Replace 15 kHz by the value of the plotted curve.
- **Summary:** The curve reaches about −24 kHz, not −15 kHz.

### B-03: Residual quasiparticles in uniform MB

**Check.** Evaluating Eq. 2 with x = 2×10⁻⁵, Δ/h = 88 GHz gives −2.6, −15 and −18 kHz at 50, 150 and 200 mK relative to 27 mK: the sign is opposite to the data, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2
- **Summary:** Recomputation gives the wrong sign.

### B-04: Mattis-Bardeen fit at high T

**Check.** Fig. 5 shows the MB curve through the 7.53 GHz frequency data from about 340 mK and close to 1/Qi from 340 to 420 mK. No uncertainty is given on Δ, and α = 1 is used although Table I gives 0.90.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Visible agreement at high temperature on one device.

### B-05: Quality of the JJ-array fit

**Claim (verbatim).** "Josephson junction (JJ) array model (see Sec. V C) with residual quasiparticles can decently fit the data in the whole temperature range" (Fig. 5 caption, p.6)

**Internal evidence.** Read from Fig. 5a, the curve rises with the data at low T, then flattens near 40 kHz and peaks near 250–280 mK, while the data peak at 51 kHz near 200 mK; at 320 mK it is about +25 kHz against +3 kHz, and it crosses zero near 345 mK against 325 mK (reading ±5 kHz, ±10 mK). Three parameters are fitted to one device, with no uncertainties or residuals.

**Literature.** The single asymmetric junction gives a positive, non-monotonic shift [C-006].

**Alternatives.** Other three-parameter forms could match as well; none is compared.

**Standard practice.** A fit used as support would show residuals and apply to other devices (P-11).

**Strongest reading.** The model reproduces the sign, the rise and the order of magnitude of Δf(T), with a turn-over at too high a temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-006
- **Would settle it:** Show residuals and parameter uncertainties, and fit all seven devices with film-consistent parameters.
- **Summary:** Right sign and size; peak about 70 mK and zero crossing about 20 mK too high.

### B-06: Gap disorder as the explanation

**Claim (verbatim).** "The observed temperature and power dependence of the resonance frequency shift can be explained by a distribution of the superconducting gap values across the array with width δ∆0 comparable to the resonator frequency, δ∆0 ∼ hf0 ." (Introduction, p.2; Sec. VI)

**Internal evidence.** The fit (B-05) is the support, with δΔ0/h = 10.5 GHz and x = 2×10⁻⁵. The same parameters predict 1/Qi of about 4–5×10⁻⁵ against 4–5×10⁻⁷ measured (Fig. 5b). Loss adds, so the fitted parameter set is excluded by the paper's own data. The paper states the loss problem (abstract: 'a part of the data'; Sec. II: a complete explanation is still needed; Fig. 5 caption; Sec. VI), yet Introduction and Sec. VI still say the dependences are explained. Sec. V says other devices gave similar results, without showing fits. No independent measurement of a gap spread is given. Fig. 2a shows the 5.31 and 7.29 GHz devices on one wafer almost coinciding, whereas the model's scale (δΔ0 − hf0)/k would be about 250 and 150 mK with the 7.53 GHz value of δΔ0; this is not tested.

**Literature.** [61] supports the mechanism for one junction [C-006]. The cited STM study reports a practically identical gap on the grains measured (292±26 µeV, a BCS-fit value, on films near 300 µΩcm), too coarse to support or exclude a ±5 GHz spread [C-007].

**Alternatives.** Microwave- or phonon-driven non-thermal quasiparticles [C-013] and non-standard TLS are not excluded by measurement.

**Standard practice.** A mechanism claim needs one parameter set that reproduces both parts of the response, and a test across devices (P-11).

**Strongest reading.** A gap-disordered junction array is a candidate that reproduces the sign and order of magnitude of the temperature shift on one device; it is not an established explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Sec. VI, Fig. 2a; C-007
- **Would settle it:** One parameter set fitting Δf and 1/Qi together on devices with different f0, or an independent measurement of the gap spread.
- **Summary:** Candidate mechanism only: its fitted parameters overpredict loss about 100-fold.

### B-07: Loss overestimate as stated

**Check.** Fig. 5b gives about 4–5×10⁻⁵ against 4–5×10⁻⁷ at low T (factor about 100) and about 4–6×10⁻⁵ against 2.4×10⁻⁵ at 420 mK (about 2–2.3). The TLS curve's loss follows from the chosen Γ, not from a fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Read values agree.

### B-08: Fitted expression not given

**Check.** The fitted curve uses an expression that is not written in the paper and is cited to work 'to be published'. Eq. 8 holds for D ≪ 1, while the fit has D = 0.4. The fit therefore cannot be reproduced or checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V C, reference [62]
- **Would settle it:** Print the finite-D expressions for Δf and 1/Qi in an appendix.
- **Summary:** The fitted formula is not available.

### B-09: Printed F(x) against its own plot

**Check.** The typeset expression, −(8√π/3)x^{3/2}e^{−x/2}I₁(x/2) (rendered page 8; the text quoted in the registry loses the radical), gives F = −1×10⁻⁵, −0.74, −10.9 at x = 0.01, 1, 5. Fig. 7 and the asymptotes give about −1.33, −0.37, −0.05. The formula as typeset is therefore not the plotted function, probably a transcription error. The fit is said to use the finite-D expression, so Fig. 5 need not be affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V C, Fig. 7
- **Would settle it:** Correct the expression so that F(0) = −4/3 and F(∞) = 0.
- **Summary:** Printed formula diverges; its plot and limits do not.

### B-10: Kramers-Kronig constraint as stated

**Claim (verbatim).** "once the temperature dependence becomes sizable, the dissipative component must be at least comparable to the reactive one" (Sec. VI, p.11)

**Internal evidence.** Kramers-Kronig relates the reactive part at f0 to loss integrated over all frequencies, not to loss at f0, so weight away from f0 (a detuned absorber) shifts f0 with little loss there. The paper's Eqs. 6 and 7 show the separation under strong drive, where TLS loss saturates and Eq. 6 is unchanged, though that is beyond linear response. The same paragraph of Sec. VI exempts a purely inductive term and then argues from 'the relevant models discussed in Sec. V', whose loss is computed in Fig. 5b.

**Literature.** [39] reports strongly saturated TLS dissipation alongside a measured dispersive shift [C-002].

**Alternatives.** For broad, smooth spectra in linear response, such as the models of Sec. V over the measured range, shift changes and loss are typically of comparable size.

**Standard practice.** A general constraint should be stated with its conditions.

**Strongest reading.** For the smooth-spectrum models the paper considers, a sizable temperature-dependent shift comes with comparable loss. Kramers-Kronig alone does not require it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Eqs. 6, 7, Fig. 5b; C-002
- **Would settle it:** Restate as a property of the models considered, or derive the bound with its assumptions.
- **Summary:** True for the models treated, not a general consequence of Kramers-Kronig.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
