# Group C: Timing jitter and its model

Passages re-read: p. 5–7; Fig. 3 (110 dpi); eqs 1–3; references [51], [53], [58] (see citations).

### C-01: Jitter 230 → 115 ps from 0.6 to 0.95 Ic at 3.7–7.0 K

**Claim (verbatim).** "The jitter values measured from 3.7 to 7.0 K collapse onto a common curve, falling from ≈230 ps at 0.6 Ic to a minimum of ≈115 ps at 0.95 Ic ." (p. 6)

**Internal evidence.** Fig. 3c shows the 3.7, 5.0, 6.0 and 7.0 K points overlapping, from ≈210–235 ps at 0.6 Ic to ≈110–125 ps near 0.95 Ic; the 3.7 K point at the highest bias reads ≈115 ps. The values match the text and abstract. No error bars are shown on the jitter points, the number of events per histogram is not given (P-15, P-17), and the optical power used for Fig. 3 is not stated in the main text (P-26). The FWHM method (linear interpolation of half-maximum crossings on 10 ps bins) is described (P-12). The value is a system jitter including the ≈54 ps laser/instrument term and the electrical-noise term (C-03); the paper reports it as measured, which is correct practice.

**Literature.** System jitter of SNSPDs depends on the signal-to-noise ratio of the pulse [C-009].

**Alternatives.** None that would change the measured number; they affect its interpretation (C-08).

**Strongest reading.** As written, as a system jitter for this readout chain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; p. 6

### C-02: Jitter at 8–10.1 K; 370–470 ps at 10.1 K

**Claim (verbatim).** "The 8.0 and 9.0 K sets lie systematically above this curve, and the 10.1 K set lies well above it, remaining between 370 and 470 ps over the whole accessible bias range." (p. 6)

**Internal evidence.** Fig. 3c: 10.1 K points at ≈470, 450, 430, 400 and 370 ps from ≈0.63 to ≈0.94 Ic; 9.0 K from ≈360 to ≈210 ps; 8.0 K from ≈300 to ≈150 ps. Matches the text and the abstract's "370 ps at 10.1 K". Same caveats on missing error bars and counts as C-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c

### C-03: Instrument contribution 54 ps; 12% effect

**Check.** Recomputed: √(115² − 54²) = √(13 225 − 2 916) = √10 309 = 101.5 ps, a reduction of 11.7% ≈ 12% (agrees). The 54 ps value is in SI S1, not supplied; the arithmetic and the decision not to deconvolve are sound.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Centroid shift ≈250 ps from 3.7 to 10.1 K

**Check.** Fig. 3a: peaks move from ≈59.8 ns (3.7 K) to ≈60.1 ns (10.1 K), and the 10.1 K distribution has a long tail to ≈61 ns, so a centroid shift of order 250–300 ps is consistent with the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Asymmetric tail is characteristic of latency variation

**Claim (verbatim).** "The weak asymmetry and tail of the distributions are characteristic of contribution (ii)." (p. 6)

**Internal evidence.** Fig. 3a shows tails toward later times, growing with temperature. No analysis separates contributions.

**Literature.** In SNSPD models the delay varies with absorption position and Fano fluctuations [C-006], which can skew the delay distribution, but this is not the only source of a tail.

**Alternatives.** (1) Amplitude walk: with a fixed leading-edge trigger, smaller pulses cross the threshold later, which produces a late tail. The paper shows that pulse amplitudes scatter widely at low power (D-01) and that amplitudes grow with power and bias; this is not excluded. (2) Ringing and the band-limited rising edge of a ≈1 GHz chain. (3) Laser pulse shape. Nothing in the paper separates these.

**Standard practice.** Constant-fraction timing or amplitude-sorted histograms to remove walk (P-8, P-28).

**Strongest reading.** The histograms have late tails; their origin is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 4a; p. 6
- **Would settle it:** histograms built from amplitude-sorted events, or with constant-fraction timing.

### C-06: λ ∝ (1 − T/Tc) and eq 3 (derivation in SI)

**Claim (verbatim).** "Combining this factor with the leading critical scaling λ ∝ (1 − T /Tc ) gives a simplified expression for the timing jitter (Supporting Information, section S5)," (p. 7)

**Internal evidence.** Eqs 1 and 2 follow directly from exponential growth: ts = [ln δTcrit − ln δT0]/λ, so σ(ts) = σ_lnδT0/λ and FWHM = 2√(2 ln 2) σ for a Gaussian, as written. The temperature scaling λ ∝ (1 − T/Tc), the only physical input of eq 3 (the bias factor is declared empirical), is asserted with its derivation in SI S5, not supplied. The scaling is not derived from [58] in the main text.

**Literature.** [58] (Skocpol et al. 1974) is the classic self-heating hotspot treatment; it could not be opened in this run [C-004, unverified].

**Alternatives.** Other forms (e.g. λ depending on Ic(T), which here follows [1 − (T/Tc)²]^0.97) would give a different temperature dependence; no comparison is shown.

**Strongest reading.** Eqs 1–2 are a correct consequence of the stated linear-instability assumption; the scaling in eq 3 cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, eqs 1–3; SI S5 not supplied
- **Would settle it:** the derivation in SI S5 showing how λ depends on T and Ib from the heat-balance equation with stated parameters.

### C-07: Fit gives J0 ≈ 72 ps, r ≈ 3.5

**Check.** Recomputed with eq 3: at 10.1 K, 1/(1 − 10.1/13.1) = 4.37; J(0.6 Ic) = 72 × √(1 + 12.25 × 0.16) × 4.37 = 72 × 1.72 × 4.37 = 541 ps; J(0.95 Ic) = 72 × 1.015 × 4.37 = 319 ps. These match the dashed 10.1 K curve in Fig. 3c (≈540 → ≈320 ps), so the parameters reproduce the plotted model. No uncertainties, objective function or goodness of fit are given (P-36, P-17), and Tc is fixed at 13.1 K (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Jitter is qualitatively consistent with a photo-induced electrothermal-instability model

**Claim (verbatim).** "The minimum timing jitter, 115 ps at 3.7 K, rises to 370 ps at 10.1 K, qualitatively consistent with a photo-induced electrothermal-instability model." (Abstract)

**Internal evidence.** What the model gets right: at 0.9 Ic the ratio of 10.1 K to 3.7 K jitter is ≈390/125 ≈ 3.1, and the model ratio is 4.37/1.39 = 3.1; the delay shift and broadening with temperature (Fig. 3a vs 3b) have the right sign. What it gets wrong or puts in by hand: (1) the bias dependence is an empirical factor, so agreement in bias is by construction; (2) from 3.7 to 7.0 K the data collapse onto one curve while the model predicts a rise by 2.15/1.39 = 1.55×; the paper says the model "overestimates the temperature dependence below 8 K"; (3) at 3.7 K, 0.6 Ic the model gives ≈172 ps against ≈220–230 ps measured; (4) at 10.1 K the data (470 → 370 ps) are flatter than the model (540 → 320 ps). The only physical input, λ ∝ (1 − T/Tc), is in the missing SI (C-06). The paper itself states the agreement "does not, by itself, exclude conventional thermal-fluctuation jitter models (53)".

**Literature.** [C-009] shows that SNSPD system jitter is governed by the pulse signal-to-noise ratio, which is "proportional to the absolute bias current", and that jitter stays constant when SNR is held constant. [C-006] shows delay decreasing monotonically with current in a different (two-temperature/TDGL) model.

**Alternatives.** Electrical-noise jitter (the paper's own contribution (i)) scales as noise/slope. Absolute bias at 0.9 Ic falls from ≈22 µA at 3.7 K to ≈10.6 µA at 10.1 K, and within each temperature falls by 1.6× from 0.95 to 0.6 Ic; both trends go the same way as the data. The pulse amplitudes and rise slopes at each bias and temperature in the jitter chain, and the optical power used for Fig. 3, are not reported, so this alternative is neither shown nor excluded (P-55, P-8). Amplitude walk (C-05) is a second unexcluded contributor.

**Standard practice.** Quantify the electrical-noise term (σ_noise/slope) at each point and subtract it before fitting a device model (P-55); report residuals and parameter uncertainties (P-36).

**Strongest reading.** The jitter rises steeply as T → Tc and falls with bias; a model with jitter ∝ 1/(1 − T/Tc) times an empirical bias factor reproduces the high-temperature rise and the delay shift, but not the temperature independence below 7 K, and the data do not discriminate it from noise-limited or other models.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; p. 7; C-009
- **Would settle it:** the measured pulse SNR and rising-edge slope at each bias and temperature in the jitter chain, with the electrical-noise jitter removed before comparing with eq 3.

### C-09: No recorded dark counts from 0.6 to 0.95 Ic

**Claim (verbatim).** "shows no recorded dark counts between 0.6 Ic and 0.95 Ic (Supporting Information, section S4)" (p. 6)

**Internal evidence.** The data are in SI S4 (not supplied). Integration time, trigger level and temperatures are not given in the main text. Fig. 4d shows near-zero counts at the lowest biases under illumination, which concerns noise triggering, not dark counts at high bias.

**Strongest reading.** Asserted; cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; SI S4 not supplied
- **Would settle it:** dark-count rate with integration time and trigger level at each bias and temperature (SI S4).

### C-10: Mechanism "fundamentally distinct" from vortex-crossing detection

**Claim (verbatim).** "We interpret the observed timing jitter within a photo-induced electrothermal-instability model, which is fundamentally distinct from the stochastic, vortex-crossing detection mechanism commonly used to describe conventional SNSPDs (55–57)." (p. 6)

**Internal evidence.** The stated grounds are near-deterministic switching at high fluence (Fig. 4b) and no dark counts (C-09, not checkable). At 50 nW the switching probability is ≈0.48 (Fig. 4d), i.e. stochastic. No measurement discriminates the two mechanisms (e.g. magnetic-field dependence of switching rate, which is the standard probe of vortex-assisted counts in the cited theory [57]; record matches, not opened, [C-024] unverified).

**Alternatives.** Vortex-assisted or fluctuation-assisted switching of a pre-heated region would also give near-deterministic switching at high fluence and bias.

**Strongest reading.** The electrothermal picture is a reasonable working hypothesis, as the paper says ("We hypothesize"); a fundamental distinction from vortex mechanisms is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 4d
- **Would settle it:** switching probability versus perpendicular magnetic field at fixed optical energy and bias.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02 (B-09), C-09 (E-07 context)
- Registry changes made in this phase: none
