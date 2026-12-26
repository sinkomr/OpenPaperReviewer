# Group C: Fits of the model to the data

### C-01: Fit to the oval loci

**Claim (verbatim).** "The model provides a well fit to the observed oval-shaped resonance circle distortion across a wide range of operating conditions" (Abstract)

**Internal evidence.** Fig.8a shows dots and dashed circles. The caption does not name the dashed curves; they are circles, so they are linear references as in Fig.3, not Eq.8. No other figure, table or residual compares the model with a measured locus, and Figs.2-3 use Qqp,th/Qc = 0.5 and large Qother, not the fitted values. Fig.8b fits one number per trace, not the shape.

**Literature.** Point-by-point fitting of the complex data after background calibration is standard [C-010].

**Alternatives.** Re-solving Eq.8 with the fitted Pc = 0.0311 mW and Qother/Qc = 1.1 gives height/width of 1.10, 1.16, 1.22, 1.25 at -10, -5, 0, 3 dBm; the data give 1.09, 1.29, 1.50, 1.32. With those values the model locus is only about half as wide as measured (0.41 against 0.79 at -10 dBm). For any parameters height/width stays below 3^(1/2)/2^(1/3) = 1.375, which 0 dBm exceeds. The two-maximum traces (B-07) are also outside the model.

**Standard practice.** A fit claim needs model curves over the data with residuals (P-11).

**Strongest reading.** Model (Fig.3) and data (Fig.8a) both give loci that turn oval with power, with similar aspect ratio at -10 dBm. That qualitative statement stands. A good fit across a wide range is not shown, and fails at 0 dBm. The p.9 caveat names other mechanisms only above 0 dBm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs.3, 7a, 8a, Eq.8, Table 1; Sec.3, p.9
- **Would settle it:** Plot Eq.8 with one stated parameter set over the measured complex S21 at each power, with residuals.
- **Summary:** Model and data both give oval loci, but no fit is shown, and the 0 dBm locus and line shapes lie outside what the model can produce.

### C-02: Fit to the extracted Q

**Claim (verbatim).** "The model successfully fits the extracted quality factors across different bath temperatures and readout powers" (Sec.4, p.10; Fig.8b)

**Internal evidence.** Evaluating 1/(u + 1/1.1) with Table 1 reproduces the four dashed plateaus (0.976, 0.963, 0.945, 0.917) and the fall (0.68 at -10 dBm, 0.34 at 0 dBm): the curves are Qi/Qc. The axis says Qr/Qc. The points behave as Qr: at -70 dBm the ratios to 0.5 K (0.02 K 0.947, 0.9 K 0.976, 1.1 K about 0.947) match Fig.6b's Qr ratios (0.937, 0.967, 0.949) within 1.5%, and follow the Fig.8a diameters. With Qother/Qc = 1.1, Qr/Qc = 1/(u+a) cannot exceed 0.52, yet the points reach 0.99. The points at -10, -5, 0 and 3 dBm equal the linear peak heights of Fig.7a (0.72, 0.50, 0.30, 0.22), so they are measured peak |S21|, which p.5 identifies with Qr/Qc.

**Literature.** No outside source needed.

**Alternatives.** A mislabelled axis does not explain this. Nor can other parameters: Eqs.7-8 give |d ln Qr / d ln Pr| <= u/(3u+a) < 1/3, but the points fall from 0.72 at -10 dBm to 0.19 at 5 dBm, a factor 3.8 where at most 3.2 is possible. A least-squares refit of Qr/Qc = 1/(u+a) to the 20 mK points from -40 to 5 dBm misses by up to 22%.

**Standard practice.** Qc, the extraction of Q and the normalisation are not given (P-3, P-5).

**Strongest reading.** A curve computed as Qi/Qc runs near the points up to 0 dBm, and above them at 3 and 5 dBm. That is not a fit of the model to the measured quantity, and the fitted parameters cannot be taken as physical.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig.8b, Table 1, Fig.7a, Eqs.7-8, p.5
- **Would settle it:** State Qc and how each point was computed, plot measured and model Qi (or Qr) on the same definition, and refit.
- **Summary:** The fitted curves are model Qi/Qc, but the points are measured Qr/Qc, which falls faster with power than the model's Qr can for any parameters.

### C-03: TLS saturation at 0.5 K

**Claim (verbatim).** "Above 500mK, TLS effects are fully saturated, yielding a clean measurement of the QPH-limited quality factor regime" (Sec.3, p.10)

**Internal evidence.** Fig.8b: the 0.5 K points rise with power between -70 and -40 dBm, as the 0.02-0.3 K points do, only less. At 0.7-1.1 K no clear trend exceeds the scatter, so three of the four fitted temperatures satisfy the premise.

**Literature.** Two-level-system loss depends on both temperature and power and is modelled jointly with quasiparticles in [C-006].

**Alternatives.** Scatter between sweeps could produce a 2% rise; no uncertainties allow a test.

**Standard practice.** A joint TLS and quasiparticle model would be usual (P-4).

**Strongest reading.** TLS loss is much weaker at 0.5 K and above than at 20 mK; it is not shown to be gone at 0.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig.8b inset
- **Would settle it:** Fit TLS and quasiparticle terms jointly, or show flat low-power data with uncertainties.
- **Summary:** No low-power rise is resolved at 0.7-1.1 K, but at 0.5 K the points still rise from about 0.97 to 0.99.

### C-04: Meaning of the Table 1 values

**Claim (verbatim).** "This parameter represents the contribution of thermally excited quasiparticle loss mechanisms to the measured resonator response." (Sec.3, p.10; Table 1)

**Internal evidence.** p.3 and p.9: Qqp,th = n* Qc/nqp,th. Table 1: 8.68, 7.73, 6.70, 5.51, a ratio of 1.00 : 1.12 : 1.30 : 1.58 for 1/Qqp,th.

**Literature.** With Eq.62 of [C-001] and Tc = 8 K the thermal density ratios are 1 : 3.7e3 : 3.7e5 : 6.9e6 (larger still for Tc = 9.2 K).

**Alternatives.** The values absorb whatever weak temperature dependence the data have (B-04).

**Standard practice.** Fitted thermal densities should be checked against BCS (P-13). No uncertainties are given.

**Strongest reading.** The values are empirical plateau offsets, one per temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p.3 definition; C-001
- **Would settle it:** Fix Qqp,th(T) from Mattis-Bardeen with the measured Tc and see whether the data can still be fitted.
- **Summary:** By the paper's own definition Qqp,th varies inversely with thermal density, which changes about seven million fold from 0.5 to 1.1 K; Table 1 changes 1.6 fold.

### C-05: Common high-power trend

**Check.** Above -10 dBm the points at all temperatures coincide; the name of the mechanism is judged under B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Above -10 dBm the points at all temperatures coincide; the name of the mechanism is judged under B-06.

### C-06: Shift of the onset power

**Claim (verbatim).** "increasing the bath temperature helps saturate TLS losses, thereby raising the power level at which quasiparticle heating losses begin to dominate" (Sec.3, p.9)

**Internal evidence.** Fig.8b points turn over between -30 and -20 dBm at all temperatures; power steps are 10 dB.

**Literature.** Model onset moves only at much larger uth (Fig.1).

**Alternatives.** A shift below the 10 dB step could exist.

**Standard practice.** Finer power steps and uncertainties would be needed (P-2).

**Strongest reading.** Thermal TLS saturation raises low-power Q; a change of onset power is not resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig.8b
- **Would settle it:** Sweep -35 to -10 dBm in 1-2 dB steps at each temperature.
- **Summary:** At every temperature the turnover lies between the same two power steps, -30 and -20 dBm.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
