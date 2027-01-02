# Phase 3: Group C: Measurements on the film

### C-01: No angular dependence of eta/Bz

**Claim (verbatim).** "η/Bz (60◦ )/ η/Bz (45◦ ) = 1.018 ≈ 1, showing essentially no angular dependence." (p.2)

**Internal evidence.** Recomputed from 2.51 and 1.96 mrad: eta/Bz = 0.483 and 0.474 e^2/h, ratio 1.019. The bands (about +/-0.05) make this a test at the 10% level.

**Literature.** —

**Alternatives.** —

**Standard practice.** Propagated ratio uncertainty is not quoted. (P-4, P-12)

**Strongest reading.** Equal within about 10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Recomputes correctly and agrees within the bands.

### C-02: Angle ratio agrees with model

**Claim (verbatim).** "Experimentally, at 250 GHz we obtain θF (60◦ ) = 2.51 mrad and θF (45◦ ) = 1.96 mrad, yielding a ratio of 1.28, which agrees with theory to within 2%." (SM p.6)

**Internal evidence.** Eq. 39 gives 1.257; 2.51/1.96 = 1.281; difference 1.9%.

**Literature.** —

**Alternatives.** This tests the geometry factor, not the value of sigma_T.

**Standard practice.** — (P-12)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eq. 39
- **Summary:** Arithmetic and model agree.

### C-03: Faraday to Faraday-Kerr ratio

**Claim (verbatim).** "the ratio θF /θF K for 45◦ incidence is 2.43. The experimental data are in good agreement with this prediction." (SM p.6, Fig. S3)

**Internal evidence.** Eq. 40 gives theta_FK/theta_F = 2.43, and the data give about 2.5. The ratio is written inverted in the text.

**Literature.** —

**Alternatives.** —

**Standard practice.** — (P-12)

**Strongest reading.** theta_FK/theta_F is 2.43, matching the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM Eq. 40, Fig. S3
- **Would settle it:** Invert the ratio as written.
- **Summary:** Agreement holds; the ratio is inverted.

### C-04: Temperature dependence

**Claim (verbatim).** "The rotation angle decreases monotonically with increasing temperature and becomes essentially undetectable above 10 K." (p.3, Fig. 3)

**Internal evidence.** At 250 GHz, Fig. 3b falls monotonically; at 200-210 GHz the 3 K trace lies slightly above 2.1 K, within bands. At 10 and 12 K, 0.2+/-0.15 mrad.

**Literature.** —

**Alternatives.** —

**Standard practice.** — (P-3)

**Strongest reading.** As written at 250 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Seen in the data within uncertainties.

### C-05: Charge accumulation per field measured

**Claim (verbatim).** "We measure the charge accumulation per unit magnetic field on a chromium-doped (Bi, Sb)2 Te3 thin film" (p.2; Figs. 2c, 3b)

**Internal evidence.** The number is theta_F times a geometry factor (recomputation agrees). Eq. 4 says it equals sigma_T to 0.3%. The paper's own transport (Fig. S4) gives sigma_T = sigma_L/(ratio) of about 0.43, 0.35, 0.25, 0.145, 0.095, 0.057 e^2/h at 2.1-12 K. Optics gives 0.47, 0.44, 0.41, 0.35, 0.05, 0.045: ratios 1.1, 1.25, 1.6, 2.4, 0.55, 0.8. Direct reading of Fig. S4(b) at zero field gives the same transport values (about 0.42, 0.35, 0.25, 0.15). Even the 1 T values (0.37, 0.33, 0.28, 0.23) stay below optics at 5 and 8 K, so magnetization history does not close the gap. At 5 and 8 K the gaps (0.16 and 0.20) are many times the quoted bars (0.008, 0.040). The SM notes sample inhomogeneity and different probed areas but does not compare values.

**Literature.** Okada et al. analyse the THz rotation as a complex conductivity [C-002].

**Alternatives.** Inhomogeneity between a 100 um Hall bar and a mm spot; sample heating or a different temperature in the optical cryostat; a real 250 GHz versus dc difference; a calibration error. None is tested. A single scale factor does not explain a ratio that runs from 2.4 to 0.55.

**Standard practice.** A second, independent value of the same quantity on the same area (P-9, P-16). (P-9, P-16)

**Strongest reading.** A magnetization-odd Faraday rotation was measured and converted to an equivalent sheet Hall conductance of about 0.47 e^2/h at 2 K, within 10% of transport there; the temperature dependence is not validated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. S4(a)-(c)
- **Would settle it:** Van der Pauw or Corbino transport on the optically measured piece, at the same temperatures and remanent state.
- **Summary:** Disagrees with the paper's own transport by up to a factor of 2.4.

### C-06: Elevated temperature shows immunity to sigma_L

**Claim (verbatim).** "The fact that charge accumulation can be detected at elevated temperatures, where σL /σT becomes large (see Fig. S4), further underscores that the optical method is immune to the influence of σL ." (p.3)

**Internal evidence.** Eq. 4 predicts a correction of about 0.2%, far below the error bars, so detection at large sigma_L/sigma_T cannot test it. Where sigma_L/sigma_T is largest (10-12 K) the signal is barely detected, and optics and transport disagree.

**Literature.** —

**Alternatives.** Detection shows only that theta_F is nonzero.

**Standard practice.** A test needs an independent sigma_T. (P-7)

**Strongest reading.** Immunity follows from the model (E-01), not from these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. S4
- **Would settle it:** Independent sigma_T on the same area.
- **Summary:** The data cannot test a 0.2% effect.

### C-07: Imaginary part close to zero

**Claim (verbatim).** "The imaginary component remains close to zero over the measured frequency range" (SM sensitivity section, Fig. S5)

**Internal evidence.** Read from Fig. S5: Im rises almost linearly from about 0.02 mrad at 200 GHz to 0.13+/-0.15 at 250 and 0.36+/-0.25 mrad at 315 GHz. At the top it is about 1.5-2 half-widths from zero. Errors are likely correlated across frequency, so the trend is not discussed by pointwise bars.

**Literature.** Timing drift between channels is the reason Tagay et al. measure both simultaneously [C-006].

**Alternatives.** A relative channel delay of some tens of fs (70 fs gives the top-of-band value, though also about 0.2 mrad at 200 GHz, above the value read there); a Drude-like imaginary Hall conductance; finite film thickness (my estimate for same-sign surfaces at 10 nm is about 1% of what is seen). None is tested on these data; the supplement plans delay calibration with reference pulses for the future experiment (SM p.14).

**Standard practice.** A repeat showing whether the slope reproduces. (P-8, P-14, P-15)

**Strongest reading.** Im is below about 0.4 mrad and consistent with zero only at the low end of the band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Repeated scans with reference traces to separate delay drift from sample response.
- **Summary:** A frequency-linear rise of up to 0.36 mrad is not discussed.

### C-08: Film bridges 2D and 4D QHE

**Claim (verbatim).** "shares the same surface state physics as the axion insulator state (a 4D QHE system), and therefore our optical detection scheme bridges the 2D QHE and 4D QHE" (p.2)

**Internal evidence.** The film is not in a quantized state at 2.1 K (sigma_xy about 0.43, sigma_xx about 0.77 e^2/h, Fig. S4). The antiparallel configuration is never realised. The conclusion says the system turns into QAH when cooled further; that is not shown for this film. Thickness and composition are not given.

**Literature.** Ji et al. show thickness-dependent QAH behaviour in the same material family [C-010].

**Alternatives.** —

**Standard practice.** — (P-10)

**Strongest reading.** A magnetically doped TI film with a finite anomalous Hall response; the link to the TME is through the model only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; C-010
- **Would settle it:** Report thickness and a quantized state, or measure an axion-insulator sample.
- **Summary:** No quantized or axion-insulator state is measured.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
