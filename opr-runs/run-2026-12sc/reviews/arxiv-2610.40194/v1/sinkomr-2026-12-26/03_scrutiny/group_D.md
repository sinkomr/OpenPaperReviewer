# Group D: Linearity

### D-01: One efficiency confirms linear behaviour

**Claim (verbatim).** "The detector response was further tested for linearity by comparing the measured photon-number distributions against those predicted from the independently calibrated number of photons sent … and a single, globally estimated detection efficiency, confirming Poissonian, linear behaviour across nearly two orders of magnitude in photon number." (Abstract)

**Internal evidence.** η̂ = Σµ_meas/Σµ_sent = 2.02 × 10⁻⁵ (p. 8), one free constant over nine datasets with µ from 1.06 to 101.96 (a factor of 96). Fig. 6c gives fidelity F = Σ√(p l) from 99.52 to 99.99 %. This shows that µ_meas tracks µ_sent closely.

How closely: if p is Poisson(µ_m) (which the self-comparison supports) and l is Poisson(µ_l), then F = exp[−(√µ_m − √µ_l)²/2], so |µ_m − µ_l| ≈ 2√µ √(−2 ln F). From values read off Fig. 6c: µ ≈ 59, F = 99.86 %: 0.8 photons (1.4 %); µ ≈ 86, 99.52 %: 1.8 photons (2.1 %); µ ≈ 96, 99.91 %: 0.8 (0.9 %); µ ≈ 102, 99.81 %: 1.2 (1.2 %). The statistical error of a mean, √(µ/N), is about 0.1 photon or less for N ≳ 10⁴ events (N is not stated; the panel counts suggest 10⁴ to 10⁵). So the single-efficiency model is rejected statistically; agreement is at the 1-2 % level, with no monotonic trend.

Fidelity is weakly sensitive at low µ: at µ = 1.06, F ≈ 99.99 % bounds the difference between the means only to about 3 % (a 10 % error would read 99.87 %), so the flat values at the low end are not a tighter test than the high-µ ones. The tallest n = 0 residual bar in Fig. 6b, about 0.0065 at the lowest setting, corresponds to roughly 2 % in µ.

What the test probes: µ_meas is built from which peak each event falls in. The ordinal number of a peak does not change under a smooth compression of the pulse-height scale, except through how the absolute index is assigned at high µ, where no zero-photon peak exists; the paper does not say how that is done. So the comparison mainly tests that detected photon number is proportional to the power-meter estimate (source, coupling, meter), and tests the detector's pulse-height versus energy curve only weakly.

**Literature.** Brida et al. show linearity of a TES photon counter up to 11 detected photons by POVM reconstruction [C-007]; the paper states its own test is less stringent.

**Alternatives.** Agreement or disagreement at the per-cent level could come from power-meter repeatability, the two different optical paths (p. 5), source drift, or coupling changes; none is separated from detector response.

**Standard practice.** An uncertainty on µ_sent and η per dataset, a residual plot of µ_meas − η̂µ_sent, and for energy linearity the fitted spacing in pulse-height units against photon number (P-3, P-15, P-16). Jaeckel et al. fitted a quadratic pulse-height-to-energy map to peak centroids and reported the nonlinear term [C-001].

**Strongest reading.** The detected mean photon number is proportional to the power-meter estimate to within a few per cent from µ ≈ 1 to 102, with distributions of Poisson shape. No quantitative bound on detector nonlinearity follows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 9; §3, p. 8
- **Would settle it:** µ_meas/(η̂µ_sent) per dataset with its uncertainty, and the peak spacing in raw pulse-height units against photon number.
- **Summary:** Proportionality holds to a few per cent; the test barely probes the detector's energy linearity and has no uncertainty budget.

### D-02: µ_sent independently calibrated

**Claim (verbatim).** "using the mean number of photons independently sent to the detector for each acquisition, μsent. This quantity was obtained from power-meter measurements of the laser output, taken at pulse widths and diode currents matching each acquisition" (p. 8)

**Internal evidence.** No meter model, averaging method, repetition rate during power reading, uncertainty or table of µ_sent is given. At µ_sent ≈ 5.3 × 10⁴ a pulse carries 5.3 × 10⁴ × 3.06 eV = 2.6 × 10⁻¹⁴ J, about 1.3 pW average at one pulse per 20 ms; at 5 × 10⁶, about 120 pW. Reading picowatt powers to per-cent accuracy is demanding, and if a higher duty cycle or continuous light was used and scaled, that scaling (and the AOM or diode rise behaviour at 0.2 µs) carries its own error. For the highest µ the AOM was bypassed and the diode modulated directly into a different fiber path (p. 5); which datasets is not stated. Fig. 3 draws the meter on a branch at the feedthrough.

**The authors' best reply.** η̂ is fitted, so the meter's absolute scale cancels, and the meter sits just before the cryostat (p. 8), downstream of both source arrangements. What the test still needs is that the meter is linear and repeatable over a factor of about 96, and that the two arrangements couple into the in-cryostat splices alike. Neither is shown.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Instrument, range, linearity and uncertainty of the flux reference (P-4).

**Strongest reading.** Power-meter readings were used to estimate µ_sent; their accuracy and independence across the two source configurations are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1.2, p. 5; §3, p. 8
- **Would settle it:** The µ_sent table with meter model, readings, scaling method, uncertainty and source configuration.
- **Summary:** The reference for the linearity test has no stated method detail or uncertainty.

### D-03: Low efficiency mainly from splice losses

**Claim (verbatim).** "The low value of ˆη mainly reflects the intentional splice losses inside the cryostat" (p. 9)

**Internal evidence.** Core sizes 200 → 5 → 3 µm. A geometric estimate for overfilled cores, (3/200)² = 2.3 × 10⁻⁴, shows splice loss can be large. No loss was measured, and the remaining factor of about 10 to reach 2 × 10⁻⁵ (beam spread onto the chip, Bi reflectance) is not budgeted.

**Literature.** None.

**Alternatives.** Fiber-to-pixel misalignment (see A-01), absorber reflectance, connector losses.

**Standard practice.** Measure transmission at room temperature.

**Strongest reading.** Splice losses are a likely large contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 9
- **Would settle it:** A measured loss budget.
- **Summary:** No loss measurement apportions the efficiency.

### D-04: Centroids follow the theoretical scale

**Claim (verbatim).** "The measured centroids follow the theoretical photon-energy scale with excellent linearity over the full investigated range (Etheory = 1.0025 Emeas − 0.0439, R2 = 0.99999, RMSE = 0.322 eV)." (p. 10)

**Internal evidence.** The fit model constrains photon peaks "to follow a common spacing" (p. 6), and each dataset's energy axis is set from that spacing with 3.06 eV per photon (p. 6; Fig. 8b is the only fit stated to free the centroids, and it is not this one). Centroids in eV are then N × 3.06 eV plus an offset by construction, within each dataset. Any change of pulse height per photon between datasets is divided out by the per-dataset spacing. A compressive response would therefore still give a straight line in Fig. 6d. The log-log axes would also hide departures of a few eV. No spacing values in pulse-height units are given. The RMSE of 0.32 eV, about 0.1 photon, and slope 1.0025 cannot be interpreted without knowing how the centroids were obtained.

What does survive: an equally spaced comb fits each spectrum with χ²/ν of 0.74 to 1.69, so within the photon-number window of any one dataset (for example n ≈ 73 to 131) no large curvature of the pulse-height scale is present.

**Literature.** Jaeckel et al. determined the map with a free quadratic term and found it significant (19.6 eV at 235.6 eV) on their detector [C-001]; this review does not transfer that size to the present device.

**Alternatives.** Linearity imposed by the fit and calibration; nothing excludes it.

**Standard practice.** One pulse-height scale for all datasets, free centroids, then a polynomial fit (P-15).

**Strongest reading.** Each spectrum is compatible with locally equal peak spacing. Linearity across the full range is not tested by Fig. 6d.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.2, p. 6; Fig. 6d, p. 9
- **Would settle it:** Centroids in raw pulse-height units from unconstrained fits, against N, with residuals.
- **Summary:** Equal spacing and per-dataset calibration build the straight line into the result.

### D-05: Fitted spacing matches the photon energy

**Claim (verbatim).** "with the fitted peak spacing matching the 405 nm photon energy throughout" (p. 12)

**Internal evidence.** The spacing is the calibration: it is assigned 3.06 eV (p. 6). It matches by definition. The laser wavelength was not measured either, so the absolute scale carries the diode's wavelength tolerance (a ±5 nm tolerance, assumed here, would be ±1.2 %).

**Literature.** Roy et al.'s abstract notes that line energies are limited only by knowledge of the laser wavelength [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Report the spacing in detector units per dataset (P-9, P-15).

**Strongest reading.** The comb was used to calibrate the axis. No independent match is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2.2, p. 6; §4, p. 12
- **Would settle it:** Spacing in pulse-height units for every dataset from one common analysis.
- **Summary:** The energy scale is defined by the spacing, so agreement is automatic.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
