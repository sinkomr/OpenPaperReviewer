# Phase 3: Group D, Effective mass from SdH

### D-01: Amplitude temperature dependence and LK fit at ν = 5

**Check.** With X = 14.69 T m*/(m0 B) and B = 1.53 T, X/sinh X scaled to 0.308 kΩ at T = 0 gives 0.121 kΩ at 5.6 K and 0.023 kΩ at 10.6 K; read values are 0.117 and 0.026 kΩ. The caption's wording 'oscillation period' should read 'amplitude', and the lower inset is labelled 1.6 K against 0.75 K in the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Table 1
- **Summary:** The plotted points follow the LK factor for 0.048 m0 at 1.53 T.

### D-02: Dingle temperature

**Claim (verbatim).** "The Dingle temperature could vary during the fit and is found to have an average value of 𝑇𝑇𝐷𝐷 = 3.2 ± 0.2 K." (Sec. IV B, p. 6)

**Internal evidence.** In Eq. 3 as written, α depends on m* and B only. In a temperature sweep at one field, exp(−αT_D) does not vary with T, so the data fix only the product of prefactor and exponential. T_D is determined only if the prefactor is fixed independently (for example to a multiple of R0), which is not stated.

**Literature.** Shoenberg [41] (not opened) is cited for the LK form.

**Alternatives.** The quoted value then reflects an assumed prefactor or the fit's starting values.

**Standard practice.** A Dingle plot against 1/B, or a stated prefactor (P-11).

**Strongest reading.** The mass is unaffected, since it is set by the temperature dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 5
- **Would settle it:** The prefactor used, or a Dingle plot over field.
- **Summary:** At fixed field exp(−αT_D) is a constant degenerate with the unstated prefactor.

### D-03: Heavy value at ν = 3 from a level crossing

**Claim (verbatim).** "the extracted effective mass at 𝜈𝜈 = 3 (𝐵𝐵 ≈ −2.52 T) is much higher than the average, presumably due to the crossing" (Sec. IV B, p. 6)

**Internal evidence.** Fig. S2 shows CB2 and CB1 levels near E_F around 2 to 3 T. No simulated temperature dependence shows that this produces an apparent mass of 0.243 m0. In Fig. S3 the ν = 3 region also sits on a strongly temperature-dependent background, and Table 1 gives 2.52 T where the raw minimum reads 2.43 T.

**Literature.** None.

**Alternatives.** A failure of the neighbouring-maxima amplitude construction as the outer oscillation merges into the background; large Zeeman splitting.

**Standard practice.** Apply the same analysis to the model's computed Rxx(B,T).

**Strongest reading.** The ν = 3 fit is anomalous and was excluded; the cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S2, S3
- **Would settle it:** The same amplitude analysis run on simulated Rxx(B,T) from the model.
- **Summary:** The hedged explanation is plausible but no calculation shows it yields 0.24 m0.

### D-04: Average SdH mass 0.053 m0

**Claim (verbatim).** "Averaging the effective masses measured with 𝜈𝜈 ≥ 4 gives 𝑚𝑚∗ = 0.053 𝑚𝑚𝑒𝑒 ." (Sec. IV B, p. 6; Table 1)

**Internal evidence.** The seven values average to 0.0530 (standard error 0.004). ν ≥ 5 gives 0.049 ± 0.002, since ν = 4 (0.075) is high; an inverse-variance mean of ν ≥ 4 gives 0.051 with reduced chi-square about 14, so the per-point 'Variance' column (units m0, undefined) understates the scatter.

**Literature.** Comparable with InAs-based wells [C-003, C-004].

**Alternatives.** Multi-subband beating modulates amplitudes and can bias single-minimum fits; the scatter is consistent with this.

**Standard practice.** Quote an uncertainty and state the exclusion rule (P-2, P-7).

**Strongest reading.** The low-field SdH mass is 0.05 m0 within about 10%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** The average recomputes to 0.053; its realistic uncertainty is about ±0.004.

### D-05: Fourier analysis agrees

**Claim (verbatim).** "The average effective mass calculated from the SdH oscillation amplitudes of individual filling factors agrees with that calculated using a separate Fourier transform analysis method" (Sec. IV B, p. 6; Figs. S5, S6)

**Internal evidence.** Fig. S5 plots the FFT in 1/B and marks a peak at 1.32 T that moves to 1.04 T by 7.3 K, with a second near 2.77 T. The oscillations in Fig. S3 cannot have these frequencies: Table 1 labels imply F = ν B = 7.0 to 8.1 T, and n = 1.9 x 10^11 cm^-2 gives nh/e = 7.9 T or nh/2e = 3.9 T. A 1.3 T oscillation would give fewer than two periods over the cropped range, whereas eight or so minima are seen. I digitized the lowest-temperature Fig. S3 trace, removed a polynomial, and Fourier-transformed against 1/B (several field windows and polynomial orders): the strongest peaks are near 5.2 and 2.5 T, with a weaker one near 10.4 T, and nothing dominant at 1.3 T. Fig. S5 is flat between 4 and 6 T, where my strongest peak lies. My two strong peaks equal neither nh/e nor nh/2e, as expected if two subbands and spin splitting mix, and are broadly consistent with the minima spacing (mean about 0.17 T^-1). They lie at about 1.9 times the marked 1.32 and 2.77 T. The marked peak also drifts to 1.04 T on warming, which an SdH frequency at fixed density should not. The amplitude in Fig. S6 is taken from these marked peaks.

**Literature.** SdH analysis of InAs/GaSb bilayers reads densities from the FFT peak position in 1/B [C-003].

**Alternatives.** A frequency axis compressed by about 2 would reconcile both peaks and leave the amplitudes, and so the 0.056 mass, unchanged. Background leakage or windowing could instead produce the marked peak and its drift. The paper does not give enough to decide.

**Standard practice.** FFT peaks are checked against n from Hall data and stay fixed with temperature (P-8).

**Strongest reading.** The paper's FFT amplitudes give 0.056 ± 0.008 m0, matching Table 1; as plotted, the peaks are not shown to be the SdH oscillation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S3, S5, Table 1
- **Would settle it:** The FFT code, window and field range, with peak frequencies compared with nh/e and nh/2e.
- **Summary:** Fig. S5 peak frequencies do not match the paper's traces, so the cross-check is not established.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
