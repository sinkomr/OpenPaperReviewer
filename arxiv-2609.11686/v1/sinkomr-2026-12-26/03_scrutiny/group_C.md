# Group C: LK model and fit

### C-01: LK attenuation formula

**Claim (verbatim).** "Attenuation due to the LK mechanism takes the form αLK (ω, T ) = (2/v) |∆v/v| ω² τ∆ (T ) / (1 + (ωτ∆ (T ))²)" (Eq. 1, p. 3)

**Internal evidence.** The relaxation form ω²τ/(1 + ω²τ²) is standard. Prefactor check for an amplitude attenuation: with c(ω) = c − Δc/(1 − iωτ), k = ω/v(ω), Im k = (Δv/v)(1/v) ω²τ/(1 + ω²τ²), with Δv/v = Δc/2c. Units: (s/m)(1/s) = 1/m. Eq. 1 is twice this. A factor 2 is what an intensity (power) attenuation would carry, but the data are labelled Np/cm and the paper does not say which is meant.

**Literature.** Kamat et al. write an LK term of the same frequency form [C-002].

**Alternatives.** Δv/v could be defined differently in the SI derivation.

**Standard practice.** The amplitude should be compared with the measured jump and sound velocity (P-8). The paper gives no velocity. From a DFT c33 ≈ 32 GPa [C-010] and an assumed density of 6.1 g/cm³, v ≈ 2.3 km/s. My refit needs v ≈ 2.5 km/s with Eq. 1 as written and Δv/v = 30 ppm, and about half that without the factor 2.

**Strongest reading.** The functional form is right; the prefactor is unexplained by a factor of 2 for amplitude attenuation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; C-010
- **Would settle it:** State whether Δα is amplitude or power attenuation, the velocity used, and whether the prefactor was fixed or fitted.
- **Summary:** Form is standard; the factor 2 is unexplained for an amplitude attenuation in Np/cm.

### C-02: Condition for a peak

**Check.** x/(1 + x²) with x = ωτΔ is maximal at x = 1, so the LK term peaks in temperature where ωτΔ = 1; the quasiparticle background shifts the net maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. 1.

### C-03: Gap model not crucial

**Claim (verbatim).** "details of how we model ∆(T ) (i.e. whether we use one or two gaps) are not crucial for our analysis." (p. 3)

**Internal evidence.** My refit of the curves recovered from Fig. 4 (methods topic 3): near the peak (2.0–2.85 K), τN at exponent 1/2 is 24.4 ps with the gap fixed at 1.76 kBTc and 24.5 ps with it free. Over the full temperature range a 1.76 kBTc single gap fails (rms 0.29 against 0.08 Np/cm); the model curves of the paper are reproduced with Δ0 = 1.21 kBTc.

**Literature.** None.

**Alternatives.** A two-gap form was not tried here.

**Standard practice.** The fitted gap should be reported (P-11).

**Strongest reading.** For τN from the peak region the gap choice hardly matters, as claimed; the full-range fit does depend on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Refit: τN near the peak is insensitive to the gap value.

### C-04: Agreement of the fit

**Claim (verbatim).** "We find excellent agreement with the data using a temperature-dependent relaxation time of the form" (p. 4, Fig. 4; all six frequencies fit with one parameter set)

**Internal evidence.** Fig. 4 shows close agreement at six frequencies. The plotted model curves are smooth through Tc and extend to about 2.70 K, which Eqs. 1–3 with one sharp Tc cannot do. In my reconstruction, a sharp-Tc version misses the paper’s own model curves by 0.021 Np/cm rms; a Gaussian spread of Tc with σ ≈ 26 mK around 2.614 K reproduces them to 0.0016 Np/cm (τN = 25.15 ps). The Fig. 2 caption speaks of strain broadening of Tc for the modulus step, but the main text does not list a broadening among the fit’s ingredients; p. 4 defers "the remaining fit parameters" to the SI.

**Literature.** None.

**Alternatives.** Another rounding mechanism would serve equally.

**Standard practice.** All ingredients of a fit are normally listed (P-4, P-11); they may be in the SI.

**Strongest reading.** As written; the description of the model is incomplete in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 2 caption; p. 4
- **Summary:** Agreement is visible; the curves imply a Tc spread not listed among the fit ingredients.

### C-05: Value of τN

**Claim (verbatim).** "From the measured frequency dependence of the peak, we extract a microscopic scattering time of τN = 25 ps." (Abstract; p. 4, Eq. 3)

**Internal evidence.** My independent fits to the curves recovered from Fig. 4 give τN = 24.5–26.3 ps at exponent 1/2, over two fit windows, with and without Tc broadening and with the gap free or fixed. Fitting one frequency at a time gives 17–25 ps (17 ps at 2.42 GHz, which has no peak). No uncertainty is quoted.

**Literature.** None.

**Alternatives.** τN is a prefactor of the assumed τΔ law. With the exponent left free it ranges from about 35 ps (0.4) to 17 ps (0.6). The paper states that order-one prefactors link τN to the microscopic time (below Eq. 4).

**Standard practice.** Quote a range. From these refits, about 20–30 ps within the stated model (P-2).

**Strongest reading.** Within Eqs. 1–3, τN ≈ 25 ps is reproducible; as a microscopic time it carries an order-one factor, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Independent refit reproduces about 25 ps within the stated model.

### C-06: Exponent of the relaxation time

**Claim (verbatim).** "attempts to fit with (1 − T /Tc )−1 produce large quantitative and qualitative discrepancies" (p. 4)

**Internal evidence.** The alternative fits are in the SI. Refit here with all other parameters free and Tc broadened: rms residual at exponent 1 against 1/2 is 0.126 against 0.082 Np/cm over the full range and 0.077 against 0.029 Np/cm from 2.0 to 2.85 K. The best exponent is 0.4–0.5.

**Literature.** C-002 uses τ ∝ 1/(Tc − T) for UTe2, so both laws are in use.

**Alternatives.** A two-gap background or another broadening form could narrow the difference; not tested.

**Standard practice.** Show both fits with residuals.

**Strongest reading.** Within a single-gap background with Gaussian Tc spread, the data clearly prefer exponent 1/2 to 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Summary:** Reproduced: exponent 1 fits worse by 1.5–2.7 times in rms.

### C-07: Scattering-limited regime

**Claim (verbatim).** "CsV3 Sb5 occurs in the regime where ∆(T )τN /ℏ ≫ 1, and that gap relaxation is limited by the quasiparticle scattering time rather than by the gap susceptibility." (p. 4–5)

**Internal evidence.** With the parameters that reproduce Fig. 4 (Δ0 = 1.21 kBTc, Tc = 2.614 K, τN = 25 ps), Δ(T)τN/ħ = 4.9, 3.7, 2.4 and 1.3 at 2.40, 2.50, 2.565 (peak) and 2.60 K. It falls to zero at Tc. So at the peak the parameter is a few, not ≫ 1.

**Literature.** The two limits of Eq. 4 rest on [43] (abstract only) and [46] (not opened).

**Alternatives.** A crossover regime, where neither power law holds exactly.

**Standard practice.** Evaluate the parameter at the temperatures that carry the fit.

**Strongest reading.** The exponent favours the scattering-limited form, with Δτ/ħ of order 1–5 near the peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2–4, Fig. 4
- **Would settle it:** Quote Δ0 and Δ(T)τN/ħ at the peak, or fit a crossover form.
- **Summary:** Δ(T)τN/ħ is about 1–4 around the peak, not ≫ 1.

### C-08: Factor relating collective and microscopic times

**Check.** With Δ(T) ∝ (1 − T/Tc)^1/2 near Tc, kBTc/Δ scales as (1 − T/Tc)^−1/2, as Eq. 4 itself has it; the printed sqrt(1 − T/Tc) is inverted. The rendered page shows the root without a reciprocal, and the same inversion recurs in "our data are consistent with τ∆ ∼ √(1 − T/Tc)" (p. 4), against Eqs. 3 and 4. Those equations show it is a slip that does not enter the fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 4, p. 4
- **Would settle it:** Correct to (1 − T/Tc)^−1/2.
- **Summary:** The exponent sign is inverted relative to Eq. 4.

### C-09: Rb prefactor

**Claim (verbatim).** "we measure the pre-factor of Equation 1, 2∆v/v 2 , to be more than an order of magnitude smaller for RbV3 Sb5 than for CsV3 Sb5 ." (p. 4)

**Internal evidence.** With the text values (10 and 60 ppm) and equal velocities the ratio is 6, not above 10. With the Fig. 2 bars (6.9 and 72 ppm) it is about 10. The prefactor goes as (Δv/v)/v, so reaching 10 from the text values needs vRb/vCs > 1.67; no velocity is given.

**Literature.** None.

**Alternatives.** Different velocities.

**Standard practice.** Give both velocities.

**Strongest reading.** The Rb prefactor is several times (about 6–10) smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 2; Fig. 2
- **Would settle it:** Report v for both compounds and the two prefactors.
- **Summary:** The stated jumps give a factor 6, the figure bars about 10.

### C-10: Suppression of the Rb peak

**Claim (verbatim).** "This is sufficient to completely suppress the attenuation peak" (p. 4)

**Internal evidence.** The calculation is in the SI. A test with Fig. 3b alone (gap, background and Tc spread free; τN fixed) gives peakless fits of similar quality (rms 0.042–0.043) for prefactors of zero, 1/10 or 1/6 of the CsV3Sb5 value. With the full CsV3Sb5 prefactor at τN = 25 ps the fit is also peakless, but worse (rms 0.056) and only with an implausible gap of about 9 kBTc; at τN = 400 ps it is nearly as good (0.043). The figure alone therefore constrains the prefactor only weakly and does not isolate it as the reason for the absent peak.

**Literature.** None.

**Alternatives.** The absence could also come from a different τN or background-to-prefactor ratio.

**Standard practice.** Show the model with independently fixed Rb inputs on the Rb data.

**Strongest reading.** LK is compatible with no peak in RbV3Sb5; the stated reason cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Overlay the Rb data with the LK plus gap model using its measured jump and velocity.
- **Summary:** The suppression calculation is in the unavailable SI.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
