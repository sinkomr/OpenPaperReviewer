# Group A: Setup, calibration and power accounting

### A-01: lens focal length

**Claim (verbatim).** "a FLIR T560 infrared camera, featuring a detector array of 640 × 480 pixel and equipped with a lens of 10 cm focal length." (Experimental Setup, p. 2)

**Internal evidence.** The same section gives 1.8 mm per pixel at 1.5 m, and Fig. 2 a 42° field of view. A microbolometer pitch of 10 to 25 µm behind a 100 mm lens would subtend 0.1 to 0.25 mrad, or 0.15 to 0.4 mm per pixel at 1.5 m, five to twelve times finer than stated, with a field of view of only 4° to 9°.

**Literature.** No datasheet could be opened (host blocked).

**Alternatives.** A 10 mm lens (1.0 to 1.7 mrad per pixel for the same pitches) fits the stated 42° and 1.8 mm.

**Standard practice.** P-11.

**Strongest reading.** The camera used a wide-angle lens of about 1 cm focal length.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2–3, Fig. 2
- **Would settle it:** The lens model from the camera's datasheet.
- **Summary:** A 10 cm lens cannot give the stated 42° view and 1.8 mm pixels; 10 mm is evidently meant.

### A-02: pixel footprint

**Check.** Geometry: 42° over 640 px is 1.15 mrad per pixel; at 1.5 m this is 2 × 1.5 m × tan 21° / 640 = 1.80 mm. Matches the text. Fig. 15 iris spacing (about 57 px for a 115 mm cell pitch, about 2.0 mm per px) is consistent within the depth of the object.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the 42° field of view, 640 pixels and 1.5 m distance.

### A-03: coverage above 50 percent

**Check.** One view of a cylinder gives less than half the circumference at usable emissivity; an added rotation of 77° to −3° (Fig. 3) extends it to well over half. Stiffening rings and supports shadow parts, and Fig. 9 shows the profiles in both positions. No coverage map is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An 80° rotation added to one camera view plausibly gives more than half coverage.

### A-04: rotation time short against thermal time

**Check.** Figs. 10 and 12 show temperatures still rising after 20 min, so the time constant is of order 10 min, about 100 times the 5 s rotation. The dips in the traces during rotation are view effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Thermal time constant of about 10 minutes against a 5 s rotation.

### A-05: coating and temperature rise

**Claim (verbatim).** "This enhances the radiative loss by a factor > 3, which reduces the absolute temperature level increase after stabilization for a fixed power deposition (i.e. level and field pattern) also by such a significant factor." (Introduction, p. 2)

**Internal evidence.** No measurement of the uncoated cavity and no heat balance is given. Total surface loss is convection plus radiation, from inner and outer surfaces. Estimate with h_rad = 4 ε σ T³ at 305 K: ε = 0.95 gives 6.1 W/m²K, ε = 0.1 to 0.2 (bare Nb, recalled) gives 0.6 to 1.3. Natural convection is typically 3 to 6 W/m²K (recalled).

**Literature.** No source is cited.

**Alternatives.** If convection were negligible the rise would fall by the full radiative ratio; in still room air it is not.

**Standard practice.** P-15.

**Strongest reading.** Coating raises the radiative loss severalfold; the temperature rise falls by a smaller factor, about 1.4 to 2.5 in this estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, no data
- **Would settle it:** A heating run at the same power before coating, read by PT100.
- **Summary:** The radiative factor does not carry over to the temperature rise, because convection also removes heat.

### A-06: emissivity 0.95

**Check.** The four PT100 points in Fig. 4 lie closest to the 0.95 trace. With error bars of about ±0.4 K they exclude 0.92 and 0.98 only weakly (residuals reach about 0.6 to 0.8 K at the hottest point). The claim says 'best consistent', which is what is shown. The 0.95 trace is zero at all temperatures, so the plot's reference is evidently the ε = 0.95 IR value, not the PT100 reading; the caption says otherwise (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** PT100 points agree best with 0.95, though they discriminate weakly.

### A-07: sensitivity to emissivity

**Check.** Fig. 4 gives about ±0.72 K at 50 °C for ∓0.03 in ε, with 24 °C ambient: 0.72 / 26 = 2.8 percent of the rise. Temperature differences scale similarly, so a 14 K span changes by about 0.4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A ±0.03 emissivity error changes temperature differences by about 3 percent.

### A-08: polynomial interpolation

**Claim (verbatim).** "This supports the suitability of the fourth-order polynomial for the interpolation." (Calibration, p. 4)

**Internal evidence.** R² = 0.975 is for the fit with the taped region excluded, and 0.988 for a complete profile of another cell. R² over fitted points does not measure the error inside a gap.

**Literature.** Not applicable.

**Alternatives.** A fit can have high R² and still miss a feature in the excluded span.

**Standard practice.** P-5: the direct test is to remove the same pixel span from the complete profile and compare the interpolated value with the measured one.

**Strongest reading.** The polynomial describes the profiles well where there are data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 5
- **Would settle it:** The gap test on the uncovered cell, quoted in kelvin.
- **Summary:** R² on fitted points does not test the interpolation across the excluded region.

### A-09: uncertainty of derived powers

**Claim (verbatim).** "An uncertainty of ±7.5 W was assigned to the derived power values." (Azimuthal Equator Analysis, pp. 6–7)

**Internal evidence.** The components are named (amplifier ±2.5 W, damping values, an added systematic allowance) but their sizes, except the first, are not given, so ±7.5 W cannot be recomputed. Transmitted powers at the TTF coupler and pickup are estimated from S-parameter ratios. The 0.76 ± 0.05 dB cable loss is about ±2 W at 200 W. The amplifier readout steps are about 5 W.

**Literature.** Not applicable.

**Alternatives.** Frequency detuning changes reflection and port transmission ratios during a run.

**Standard practice.** P-2, P-12: no component table. Reflected power must be divided, not multiplied, by the cable transmission when referred to the coupler; the text does not say which (effect of 1 to 2 W).

**Strongest reading.** An uncertainty of ±7.5 W was assigned by judgement; its size is plausible for P_diss (about 5 percent).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5–7, Fig. 8
- **Would settle it:** A component-by-component uncertainty budget.
- **Summary:** The components are named but not quantified, so the figure cannot be reproduced.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
