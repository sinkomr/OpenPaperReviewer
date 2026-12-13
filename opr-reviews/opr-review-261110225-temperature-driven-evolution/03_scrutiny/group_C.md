# Group C: Room-temperature FMR and parameters

Re-read: pp. 6-8, Eqs. 1-4, Fig. 2 (rendered and inspected), Fig. S4; [25] and [17] read in full.

### C-01: single resonance at 300 K, Hr rising with f

**Check.** Fig. 2(a) shows one derivative feature per trace from 9 to 17 GHz moving from ~1.5 to ~3.5 kOe; signal-to-noise falls at the highest frequencies but the feature is visible. No second feature is seen at 300 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Kittel relation describes f(Hr)

**Check.** Fig. 2(c) shows the Kittel curve through about 13 points from 3 to 17 GHz with no visible systematic deviation; residuals are not shown (P-32). Recomputing with g = 2.45 and 4πMeff = 3.515 kOe gives f ≈ 16.6 GHz at Hr = 3.4 kOe, matching the top point.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: g_eff = 2.45 ± 0.03 and 4πMeff = 3515 ± 335 Oe at 300 K

**Claim (verbatim).** "gef f = 2.45 ± 0.03 and 4πMef f = 3515 ± 335 Oe." (p. 8)

**Internal evidence.** Fig. 2(c), 3-17 GHz, Hr ≈ 0.15-3.4 kOe. The values reproduce the plotted curve (C-02). At 300 K the highest Hr is comparable to 4πMeff, so g and Meff are only moderately correlated here, unlike at 200-275 K (D-03). The quoted uncertainties are fit errors only: no field-axis calibration or g standard is mentioned (P-5), and the dependence on fitting range is not tested (P-22). The lowest points (Hr ≈ 150-300 Oe) lie near or below the in-plane saturation field (Fig. S1 caption: 200 Oe is "below ... the saturation field"), where the uniform-mode Kittel relation need not hold (Q-18).

**Literature.** [25] shows that the fitted g of a Permalloy film shifts between 2.02 and 2.10 with the upper fitting frequency alone [C-003], so a fit-only ±0.03 understates the uncertainty. Like-for-like bulk Fe5GeTe2 values are g = 2.061 with 4πMeff = 3340 Oe [C-005] and in-plane g 2.05-2.23 [C-002]; CFGT's 2.45 is higher, which is plausible for a different composition but makes the value worth checking.

**Alternatives.** Bias from unsaturated low-field points; field offset or remanence in the superconducting magnet (unstated calibration); in-plane anisotropy or misalignment not included in Eq. 3 (orientation not stated, Q-11).

**Standard practice.** P-3, P-5, P-22: an effective g from a single in-plane fit over 3-17 GHz is standard; calibration and range dependence would be expected for a quoted ±0.03.

**Strongest reading.** An effective in-plane g ≈ 2.4-2.5 and 4πMeff ≈ 3.5 kOe at 300 K from this fit; the ±0.03 covers fit scatter only. The paper itself calls it "an effective value".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), p. 8; C-003

### C-04: α = 0.15 and ΔH0 = 63 Oe at 300 K

**Claim (verbatim).** "A linear fit of ∆H versus f [Eq. 4] gives a Gilbert damping parameter α = 0.15 and inhomogeneous linewidth broadening ∆H0 = 63 Oe" (p. 8)

**Internal evidence.** Fig. 2(d): ten points, 3-13 GHz, with visible scatter (e.g. 4 GHz ≈ 545 Oe above 5 GHz ≈ 520 Oe). Reading the fit line (≈ 240 Oe at 2 GHz to ≈ 1200 Oe at 14 GHz) gives a slope ≈ 80 Oe/GHz, hence α = slope·g·(μB/h)/2 ≈ 0.137 with g = 2.45, and an intercept ≈ 80 Oe; close to the stated 0.15 and 63 Oe (Fig. 5(b) gives 0.149). No uncertainty is given for α. Spectra at 14-17 GHz are shown in Fig. 2(a) but left out of the linewidth fit without comment (P-18). ΔH is the FWHM of Eq. 2, consistent with Eq. 4 (P-21).

**Literature.** In bulk Fe5GeTe2 measured the same way, αexp ≈ 0.06, of which an eddy-current model accounts for α ≈ 0.048 for a ~30 µm crystal [C-005]; parent αeff is 0.007-0.032 [C-002].

**Alternatives.** Eddy-current (radiative-conductive) damping in a bulk metallic crystal of unstated thickness; two-magnon scattering in the in-plane geometry; inhomogeneous broadening; modulation broadening (modulation amplitude unstated, P-20). None is separated.

**Standard practice.** P-23 asks for intrinsic and extrinsic contributions to be separated; the paper instead labels α "effective" and says it "may include extrinsic contributions". That wording matches the evidence.

**Strongest reading.** At 300 K the ΔH-vs-f slope corresponds to an effective α ≈ 0.14-0.15 (no uncertainty), which includes unquantified extrinsic terms.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 8; C-005

### C-05: g > 2 implies sizable orbital contribution

**Claim (verbatim).** "The value gef f = 2.45 lies well above both the free-electron value (2.0023) and the typical value of gef f ≈ 2.1 for 3d metals [25], suggesting a sizable orbital contribution to the magnetic moment mediated by spin orbit coupling [26]." (p. 8)

**Internal evidence.** The inference uses g_eff as a spectroscopic g. The same analysis gives g_eff = 1.8 at 200 K (Fig. 5(a)), which read the same way would imply an orbital moment of the opposite sign; the paper itself warns that g_eff and Meff are correlated. So the paper's own data show that g_eff is not a clean spectroscopic g across the temperature range.

**Literature.** [25] gives g = 2.109 for Permalloy [C-003], a narrower basis than "3d metals". For the parent compound, in-plane g is 2.05-2.23 [C-002] and 2.061 [C-005], and [C-005] attributes the g anisotropy to critical spin fluctuations rather than orbital moment. [29] (CrX3 insulators) was read at abstract level only and concerns g shifts correlated with anisotropy fields [C-008]. Kittel 1949 [26] was not opened.

**Alternatives.** Field calibration, fit-range bias and unsaturated low-field points (C-03); critical fluctuations near TC (300 K is 35 K below TC) [C-005].

**Standard practice.** P-12, P-22: an orbital-moment inference from g normally uses an asymptotic or out-of-plane analysis [C-003] or an independent probe (XMCD).

**Strongest reading.** g_eff ≈ 2.45 at 300 K is above the values reported for parent Fe5GeTe2 and Permalloy; an orbital contribution is one possible reason among several.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), p. 8; C-002; C-003; C-005
- **Would settle it:** out-of-plane FMR (where g and Meff decouple) or an asymptotic analysis to higher frequency, or XMCD orbital/spin moment ratio.

### C-06: g_eff and α large compared with conventional 3d ferromagnets

**Check.** Permalloy g = 2.109 [C-003] and Permalloy-like α of order 10⁻² [C-002]; 2.45 and 0.15 exceed both by any reading. Refs. [32]-[35] were not opened; the comparison does not depend on them.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, p. 15; C-002; C-003

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (D-03), C-04 (D-08, F-04, F-06)
- Registry changes made in this phase: none
