# Group A: Probe characterisation and power calibration

Passages re-read: Sec. 2 pp. 3–5, Fig. 1a–c (rendered at 300 dpi), Sec. 3 p. 6, SI 7.5–7.6, Table 1.

### A-01: SQUID area from oscillation period

**Check.** Recomputed: Φ0/(28.3 mT × sin 66°) = 2.068×10⁻¹⁵/(0.0283 × 0.9135) = 8.0×10⁻¹⁴ m² = 0.080 µm², as stated. The effective area exceeding the SEM area by about a third is usual for flux focusing by the surrounding film (the DC PSF study [C-003] attributes resolution to the whole patterned film). Fig. 1b shows a period of about 28–29 mT (maxima near 1 and 29.5 mT).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Ic, Rn and Vc

**Check.** 2.6 Ω × 76.5 µA = 198.9 µV, as stated. Fig. 1c shows the no-microwave switching at about 76.5 µA; Fig. 1b shows the maximum Ic slightly above that, near By ≈ 1 mT. No uncertainties are given (P-12), which is ordinary for device parameters.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: fc = 96.2 GHz and suitability for 1–20 GHz

**Claim (verbatim).** "the characteristic frequency fc = Vc/Φ0 = 96.2 GHz ... For fac > fc, the junction cannot follow the drive on its natural timescale, and the steps are suppressed. As such, the device is ideally suited for probing the 1–20 GHz frequency range" (Sec. 2, p. 4)

**Internal evidence.** 199 µV / 2.068×10⁻¹⁵ Wb = 96.2 GHz, correct. The paper measures only 2–6 GHz (SI Fig. 8) and resonator data near 4.10 GHz. In that range the probe shows strong self-resonances (2–3.1 GHz) that make its coupling frequency-dependent. Nothing is shown at 1 GHz or between 6 and 20 GHz.

**Literature.** The fc criterion comes from Likharev [C-014], which was not opened; it is textbook RSJ physics and not disputed here. Black et al. [C-009] report that their SQUID microwave imaging was limited by cavity resonances in the sensor substrate up to ~12.5 GHz: the junction bandwidth is not the only limit in practice.

**Alternatives.** The upper limit in practice may be set by probe and wiring resonances, filter cut-offs and coupling efficiency rather than by fc.

**Standard practice.** A detector bandwidth claim is normally backed by a measured frequency response with a calibrated source (P-9, P-27). Here it is inferred from a parameter.

**Strongest reading.** fc ≈ 96 GHz places 1–20 GHz well within the junction's intrinsic dynamic range; operation is demonstrated between 2 and 6 GHz with a strongly frequency-dependent probe response.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2 p. 4; SI 7.3 Fig. 8; C-009
- **Would settle it:** ΔIc or step visibility measured against calibrated power from 1 to 20 GHz at a fixed probe position.

### A-04: Bµw = 1.8 µT at −20 dBm and the power calibration

**Claim (verbatim).** "driving the waveguide with a −20 dBm microwave signal, which corresponds to Bµw = 1.8 µT (all reported powers represent the power arriving at the waveguide, see SI 7.6)" (Sec. 2, p. 5)

**Internal evidence.** Table 1 arithmetic is consistent: Psamp = Pin − 23 dB for all rows (6→−17, 3→−20, 2.2→−20.8, −8.8→−31.8 dBm); 20.0, 10.0, 8.3 and 0.66 µW; √(Psamp/Psim) = 2.5, 1.78, 1.62, 0.46 with Psim = 3.16 µW; Bµw = 1 µT × √ratio. The inputs are estimates: the −5 dB cable loss is "estimated ... from transmission measurements" with no uncertainty, against a diode baseline that SI Fig. 7a shows fluctuating by about a factor of 3 across 2.5–5 GHz; the 1 µT reference is simulated for a perfect conductor at 100 nm height, whereas Sec. 2 places the tip at 300 nm; SI 7.6 itself calls the values "a lower estimate".

**Literature.** No outside source; the Sonnet tool [55] and FFT Biot–Savart [66] are methods, not checks.

**Alternatives.** A cable loss off by a few dB, frequency-dependent standing waves (Fig. 7a), or height differences change Bµw by tens of per cent or more.

**Standard practice.** Power at the device is normally calibrated with a stated uncertainty, ideally in situ (P-12, P-13). Neither is given.

**Strongest reading.** Bµw ≈ 1.8 µT is an order-of-magnitude estimate of the feedline field at −20 dBm, with an unquantified uncertainty of probably several dB in power.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 7.6, Table 1; SI Fig. 7a; Sec. 2 p. 5 (300 nm)
- **Would settle it:** an in-situ calibration of power at the sample (e.g. against the resonator's known nonlinear onset or a thermometer) with a stated uncertainty.

### A-05: current enhancement ∼1.6√Ql

**Check.** Pozar [C-015] was not opened. From energy balance for a hanger λ/4 resonator, (I_short/I_feed)² = 8Ql²/(πQc), which gives 1.6√Ql when Qc ≈ Ql and 1.13√Ql at critical coupling (Qc = 2Ql); the "∼" covers this range. With Ql = 5030 the enhancement is about 80–115, consistent with the strong resonator field in Fig. 2b. The claim only motivates placing the probe at the shorted end.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (B-01, A-03), A-04 (B-05, B-08)
- Registry changes made in this phase: none in this group
