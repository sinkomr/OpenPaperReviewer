# Phase 3: Group B, Angular analysis of the critical field

### B-01: angle calibration

**Claim (verbatim).** "by defining 99.59◦ as the experimental parallel orientation (θ = 0◦ ), the systematic alignment uncertainty with respect to the true in-plane direction is kept well within 0.1◦" (SM Sec. II.1; Fig. S2)

**Internal evidence.** Fig. S2: Ic is flat within about 1% from 99.57° to 99.60° and drops 7% at 99.61°, 21% at 99.50° and 28% at 99.70°. The maximum is sharply located. "Approximately 20%" understates the high side.

**Literature.** Hou et al. [C-001] calibrate by angle and report that 0.01° can reverse an apparent in-plane diode effect in their films.

**Alternatives.** The Ic maximum need not be the true parallel direction if Ic(θ) is itself asymmetric, or if remanent field adds a small component; neither is checked.

**Standard practice.** Repeat the calibration for both current signs and field polarities and at more than one field (P-3).

**Strongest reading.** The rotator angle of maximum Ic is found to a few hundredths of a degree at 1.8 K, 1.4 T. At 0.1° the residual perpendicular field is 2.6 mT at 1.5 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; C-001
- **Would settle it:** Repeat Fig. S2 for ±J and ±B and at a second field.
- **Summary:** The current maximum is located to about 0.02°, but its coincidence with the true in-plane direction is assumed, at one field and temperature.

### B-02: parity assignment

**Claim (verbatim).** "the out-of-plane field component changes sign under θ → −θ, giving rise to an antisymmetric contribution associated with asymmetric vortex dynamics" (Sec. II, p. 4)

**Internal evidence.** The geometric statement is right: θ → −θ flips Bz and keeps the in-plane field. It follows that the odd part contains only Bz-odd terms. It does not follow that the even part is free of the out-of-plane field: |Bz| suppresses superconductivity and can change the size of an in-plane diode response, which is even in θ.

**Literature.** Vortex rectification from small Bz is well documented [C-001].

**Alternatives.** Any other Bz-odd mechanism (for example edge screening currents) would also appear in the odd part.

**Standard practice.** Show that the odd part behaves as vortex rectification should, for example with edge asymmetry or width (P-5).

**Strongest reading.** The odd part is the Bz-odd response; the even part is the response at Bz = 0 plus Bz-even corrections that vanish at θ = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 4; paper: Fig. 1d
- **Would settle it:** Devices with deliberately asymmetric edges: only the odd part should change.
- **Summary:** Parity separates terms odd and even in the perpendicular field, but even terms in it also sit in the symmetric part and the vortex origin of the odd part is assumed.

### B-03: separating vortices from in-plane response

**Claim (verbatim).** "By measuring the angular dependence of the nonreciprocal critical field ∆Bc2 , we separate the contribution of misalignment-induced out-of-plane vortices from the in-plane response." (Abstract, p. 1)

**Internal evidence.** Fig. 1d and Figs. S4–S6 show a clear split of ΔBc2(θ) into even and odd parts. But Fig. S3 shows that at 0.95 Jc the critical fields are at most 0.145 T. The diode signal the abstract calls emerging near Bc2 sits at 0.3–1.5 T and 2.0–3.2 K (Fig. S8), and no angular decomposition is given there. ΔBc2 here is the low-field ΔJc read along the field axis: ΔBc2 ≈ −ΔJc/|dJc/dB|. At 1.8 K, 0.15 T, ΔJc ≈ −2.0 ± 0.3 kA/cm² (Fig. S8) and the slope is 140 ± 15 kA cm⁻² T⁻¹ (Fig. S7), giving −14 ± 3 mT, against −11.7 mT measured (Fig. S4).

**Literature.** Hou et al. [C-001] show that out-of-plane leakage matters at very small fields.

**Alternatives.** At higher field the same tilt gives a larger Bz, so a low-field result does not carry over.

**Standard practice.** Apply the diagnostic to the signal it is meant to vet (P-12). Fig. S9 (tilts ±0.5°, ±1°) is a partial test without decomposition.

**Reply from the paper, weighed.** The sentence is about ΔBc2, and Fig. 1d separates it as stated, with the conditions in the caption; ΔBc2 is itself the low-field diode effect (see the estimate above). The paper also calibrates the angle with Ic at 1.4 T and tilts the diode data (Fig. S9). The sentence stands for that low-field response. It does not reach the sharp signal near Bc2, which the title and the same abstract put at the centre.

**Strongest reading.** The low-field ΔBc2 at 1.8 K has a θ-even part of about −11.5 mT at θ = 0 and a θ-odd part that vanishes there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. S3; paper: Fig. S7; paper: Fig. S8
- **Would settle it:** Angular decomposition of ΔJc(θ) at the high-field peak, for example 3.0 K, 0.5 T, over ±1° in 0.1° steps.
- **Summary:** The separation is done only for the low-field response (about 0.15 T and below) at 1.8 K under 0.95 Jc, not for the high-field diode signal.

### B-04: even part peaks at zero tilt

**Claim (verbatim).** "The symmetric component exhibits a pronounced peak at θ = 0◦ and is rapidly suppressed by the introduction of a minute out-of-plane magnetic field" (Sec. II, p. 4; Fig. 1d)

**Internal evidence.** Even part about −11.5 mT at 0°, half that near 2–3° (Fig. 1d); pointwise values in Fig. S5 agree. For J < 0 it is +17 mT, so the two polarities differ by about 5 mT (see B-06). The value at 0° is the raw datum there, so it depends on the angle origin only through B-01.

**Alternatives.** An origin error shifts it (Fig. S6), but not to zero within ±0.2°.

**Strongest reading.** As written, at low field and 1.8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. S5
- **Summary:** Seen in spline and pointwise decompositions; half value at about 2–3°.

### B-05: angle of the odd-part maximum

**Claim (verbatim).** "the antisymmetric component reaches its maximum near θ ≈ 1◦" (Sec. II, p. 4)

**Internal evidence.** The purple curve in Fig. 1d peaks at |θ| ≈ 2–3°; the pointwise odd part (Fig. S5) peaks at 3° (J > 0) and 2° (J < 0); SM Sec. II.4 says "around 2◦ to 3◦". The total ΔBc2 is what peaks at +1°.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** One value throughout (P-9).

**Strongest reading.** The odd part peaks at 2–3°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; paper: Fig. S5; paper: SM Sec. II.4
- **Would settle it:** Correct the value in the text.
- **Summary:** Fig. 1d, Figs. S5 and S6 and the SM text put the maximum at 2–3°; 1° is where the total signal peaks.

### B-06: current reversal, overall shape

**Check.** Fig. S4 shows mirrored curves. Magnitudes differ (−11.7 vs +17 mT at 0°; +11 vs −7 mT on the negative-angle side). The mean of the two polarities is a mostly positive 1–3 mT; a field offset of order 1 mT would do this, and none is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** The two polarities are mirror-like in shape, with magnitudes differing by up to about 60%.

### B-07: sign reversal at every angle

**Claim (verbatim).** "the nonreciprocal signal reverses its sign upon current reversal regardless of θ" (SM Sec. II.3; Fig. S4)

**Internal evidence.** At θ = −1°, Fig. S4 shows about +2.7 mT (J > 0) and +1.3 mT (J < 0). All other plotted angles have opposite signs.

**Literature.** Not applicable.

**Alternatives.** A common offset of about 1–2 mT near a zero crossing would explain it.

**Standard practice.** State the offset or uncertainty (P-2).

**Strongest reading.** The sign reverses except near the zero crossing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** Uncertainties on ΔBc2 and a measured field offset.
- **Summary:** At θ = −1° both current signs give small positive values.

### B-08: tolerance to origin error

**Check.** Fig. S6 bears this out qualitatively. Quantitatively the even value at 0° moves from about −8.6 to −13.9 mT, about ±23%, which should accompany any number quoted from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Summary:** Shapes persist, though the even peak ranges from about −8.6 to −13.9 mT.

### B-09: matching angular widths

**Claim (verbatim).** "The angular width of this peak is comparable to the narrow angular range over which the anomalous enhancement of Bc2 (θ) is observed in Fig. 1(c), suggesting a phenomenological correlation between the two features." (Sec. II, p. 4)

**Internal evidence.** θc is "a guide to the eye" with no value or definition. Fig. 1c is at about 2 T and 556 A/cm²; Fig. 1d is at 0.15 T or less and near 0.95 Jc.

**Literature.** None cited.

**Alternatives.** Coincidence; each width is set by its own perpendicular-field scale.

**Standard practice.** Define both widths and follow them with temperature (P-5).

**Strongest reading.** Both features are a few degrees wide.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: Fig. 1d; paper: Fig. S3
- **Would settle it:** Both widths extracted at several temperatures.
- **Summary:** Two widths of a few degrees, measured at very different fields and currents, with one of them not quantified.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04
- Registry changes made in this phase: none
