# Group B: Superconducting state

### B-01: Diode effect

**Claim (verbatim).** "In the induced superconducting state, nonreciprocity takes the form of a Josephson diode effect – a different critical current for positive and negative current bias." (Abstract; Figs. 3, 4, 15, 18)

**Internal evidence.** Fig. 3a shows Ic+(B) and Ic−(B) displaced in opposite directions; η reaches about ±0.1 (0°) and ±0.15 at other angles (Fig. 4b). η nearly vanishes at −20°, which serves as an internal null.

**Literature.** Diode effects in junctions and interferometers with skewed current-phase relations are established in theory (Souto et al.; Fominov and Mikhailov, abstracts) [C-013, C-014].

**Alternatives.** A field offset or remanence would shift η(0) but could not give the angle-dependent slope. The cause of the effect is judged in F-01.

**Standard practice.** Uncertainties and repeat sweeps are not given (P-3, P-16); not needed for an effect of this size. (P-6, P-13)

**Strongest reading.** The wire shows a field-odd difference between the two critical currents.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4b
- **Summary:** Ic+ and Ic− differ clearly and reverse with field.

### B-02: η is odd and linear at low field

**Claim (verbatim).** "As generally observed, we find that at low magnetic field η(B), an odd function of B, is linear in B for a fixed in-plane field orientation." (Sec. I, p2; Fig. 3 caption)

**Internal evidence.** η is close to linear near zero. But the plotted curves are not odd: in Fig. 3a η(0) ≈ −0.012 and crosses zero near +0.04 T; the two peaks sit at −0.13 and +0.17 T, so their midpoint is +0.02 T. At ±0.6 T η is −0.07 and +0.105.

**Literature.** Ic+(B) = Ic−(−B) is required by time reversal, as the paper itself says (Eq. 18).

**Alternatives.** A remanent or trapped field of a few tens of mT, or hysteresis, would explain it; neither is mentioned.

**Standard practice.** An offset correction or both sweep directions would be normal (P-5, P-24). (P-24)

**Strongest reading.** η is approximately linear and odd after a small unstated offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4b
- **Would settle it:** State the magnet's field offset or remanence, or show η after correcting for it, with Ic+(B) overlaid on Ic−(−B).
- **Summary:** Plotted η is offset from oddness at zero field and not discussed.

### B-03: Decay field of Ic

**Claim (verbatim).** "Ic,± decreases with field on a scale given by ±Bc , defined as the field at which the critical current is half of its maximum value i.e. 0.7 T at θ = 0◦ ." (Fig. 3 caption, p8)

**Internal evidence.** In Fig. 3a Ic is still 0.57 and 0.73 of maximum at ±0.6 T, so 0.7 T is an extrapolation. Fig. 5c, with Ac = 1/Bc² as defined on p8, gives 1/Bc² ≈ 0.85 T⁻² at 0°, so Bc ≈ 1.08 T. A half-maximum definition with the same parabola would give 0.77 T.

**Literature.** No outside source is involved.

**Alternatives.** Different definitions of Bc in caption and text.

**Standard practice.** Fit function and range are not stated (P-9). (P-3, P-20, P-21)

**Strongest reading.** Bc at 0° is of order 1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 5c
- **Would settle it:** Give the fit used for Bc and one definition.
- **Summary:** Half value is never reached in the plotted range and Fig. 5c implies another value.

### B-04: Shifted maximum of Ic

**Check.** Fig. 3a shows peaks at −0.13 and +0.17 T, far larger than the ~0.02 T offset of B-02. Fig. 4a shows the sign reversing between 0° and −30°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4a
- **Summary:** Both bias directions peak away from zero, in opposite senses.

### B-05: Angle dependence of the diode slope

**Claim (verbatim).** "Interestingly, both ηB (θ) and Bmax (θ) change sign at θm ≃ −25◦ . However, while ηB (θ) is purely sinusoidal, with a maximum occurring at θM = 65 ± 5◦ , Bmax (θ) is strongly anharmonic." (Sec. III.2, p8; Figs. 5, 8)

**Internal evidence.** A least-squares fit of a cosθ + b sinθ to the ten measured ηB points read from Fig. 8 gives a zero at −19° ± 2° (statistical), so a maximum near 71°. Fig. 4b agrees: the −20° curve is flat, not negative. Data scatter by about 0.2 T⁻¹ around the sinusoid. Bmax and ηB are consistent with ηB ≈ 2 Bmax/Bc² at most angles, a useful internal check.

**Literature.** None needed.

**Alternatives.** Any response linear in an in-plane field vector is necessarily a sinusoid in θ, so the sinusoidal shape does not test a mechanism; only amplitude and phase carry information.

**Standard practice.** No uncertainty on θm; field-alignment accuracy not stated (P-5). (P-3, P-11, P-17)

**Strongest reading.** ηB(θ) is sinusoidal with a zero near −20° and maximum near 70°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5a, 8
- **Would settle it:** Fit ηB(θ) alone and report phase with its uncertainty.
- **Summary:** Diode data give a zero near −20° and a maximum near 70°.

### B-06: Field-scale anisotropy

**Claim (verbatim).** "This can be understood by considering that at low field, Ic scales with B as Ic (B) = −Ic (0)Ac (B − Bmax )2 , where Ac = 1/(Bc )2 varies as cos(θ − θM )2 , as shown in Fig. 5(c)." (Sec. III.2, p8; Fig. 5c)

**Internal evidence.** The text writes cos(θ−θM) with a square. Fig. 5c gives Ac ≈ 14.9 at 100°, 13.7 at 90°, 12.3 at 70°, 7.5 at 45°, 0.85 at 0° and 0.3 at −20°. The drawn green curve peaks near 85–90°. Scaling cos²(θ−65°) to 14 predicts 9.4 at 100°, 2.5 at 0° and 11.5 at 90°: wrong in order and size. cos²(θ−90°) fits far better. The formula also lacks the leading 1: it should read Ic(0)[1 − Ac(B−Bmax)²].

**Literature.** None needed.

**Alternatives.** A minimum decay near the wire axis and a maximum perpendicular to it is what orbital dephasing from flux through the junction would give (see B-09).

**Standard practice.** The fit phase for Ac is not quoted (P-3). (P-21, P-22)

**Strongest reading.** Ac is strongly anisotropic, fastest near 90° to the wire, not along the spin axis of B-05.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Fit Ac(θ) with a free phase and compare with 65° and with the wire geometry.
- **Summary:** The data peak near 90–100°, not at 65° as cos² of the spin axis requires.

### B-07: Temperature independence

**Claim (verbatim).** "Indeed, whereas the inductive contribution should lead to a decrease with T of Bmax and η that is proportional to Ic (T ), we find that these parameters are nearly independent of T between 0.1 and 1.5 K (at θ = 45◦ ), whereas the critical current is more than halfed over that temperature range" (Sec. III.2, p9; Fig. 3b,c)

**Internal evidence.** Fig. 3b: peak Ic ≈ 9.0 µA at 0.1 K and 5.5 µA at 1.5 K, a ratio of 0.61, not below 0.5 (also "a factor of 2" in the caption). Peak positions stay near 0.05–0.07 T, though the 1.5 K trace is noisy and spans a narrow range. No η(T) data appear. The text cites Fig. 5(b,c) for this; the data are in Fig. 3.

**Literature.** None needed.

**Alternatives.** A Bmax proportional to Ic would fall from about 0.055 to 0.034 T, which the data disfavour but with little margin at 1.5 K.

**Standard practice.** One angle, one bias sign, no uncertainty. (P-3, P-22)

**Strongest reading.** Bmax at 45° does not scale with Ic between 0.1 and 1.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Plot Bmax and ηB for both bias signs against Ic(T), with error bars.
- **Summary:** Ic falls by about 39%, not over half, and η(T) is not shown.

### B-08: Self-field and inductance excluded

**Claim (verbatim).** "The angular and temperature dependencies of the nonreciprocal critical current disfavor an interpretation based on a simple inductive phase shift proportional to the current, assuming a temperature-independent inductance." (Sec. III.2, p9)

**Internal evidence.** μ0/(πD) with D = 200 nm is 2 T/A, not the stated 3 T/A; the conclusion (far below the ~10⁴ T/A measured) is unaffected. An inductance with fixed current direction would not by itself reverse sign with in-plane field angle. The claim is worded narrowly.

**Literature.** None needed.

**Alternatives.** It does not cover orbital phases, thermal effects or contact asymmetry.

**Standard practice.** T-dependence test rests on B-07. (P-8, P-21)

**Strongest reading.** A simple T-independent series inductance is unlikely to explain the angle dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p9, Fig. 3b,c
- **Would settle it:** Correct the estimate and test Bmax(T) quantitatively (B-07).
- **Summary:** The argument holds against a simple series inductance, with a numerical slip.

### B-09: Flux interference excluded

**Claim (verbatim).** "Finally, we can also exclude destructive interference generated by the magnetic flux through the wire, since the flux (and thus the effect) would be smallest when the field points along the nanowire axis, which is not what is observed." (Sec. III.2, p9)

**Internal evidence.** Fig. 5c: 1/Bc² is smallest near 0° to −20° (0.3–0.9 T⁻²) and largest near 90–100° (14–15 T⁻²), about a factor of 20 or more. The effect on Ic is therefore smallest close to the wire axis, the pattern the sentence says is absent. App. A3 itself attributes small-field oscillations of Ic to flux between edge channels.

**Literature.** Flux through the loop between channels is the standard origin of field interference and of interferometer diodes [C-013].

**Alternatives.** Orbital phases: for a 1 µm segment and channels separated by 0.2 µm, Φ0/A = 2.07×10⁻¹⁵ Wb / 2×10⁻¹³ m² ≈ 10 mT. A Zeeman phase π needs B = πETh/(gμB) = π×2 K / (20 K/T) ≈ 0.3 T. Orbital phases are then about 30 times larger unless the channels are nearly coplanar with the field. The authors could answer that orbital phases of that size would suppress Ic within about 10 mT, far faster than observed. That limits the effective areas but does not show what sets the measured anisotropy, and the model omits orbital phases without saying why they are small. The sentence's "effect" could also mean the nonreciprocity, which is smallest near −20°, not on the axis; it follows a remark on the decay of Ic, so it is read here as that decay.

**Standard practice.** No measurement separates orbital from Zeeman effects (P-25). (P-8, P-25)

**Strongest reading.** The data do not exclude orbital dephasing; their anisotropy is compatible with it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, App. A3, App. B1
- **Would settle it:** Compare Ac(θ) with projected areas between candidate channels; measure with the field rotated in the plane normal to the wire.
- **Summary:** Fig. 5c shows the slowest decay near the wire axis.

### B-10: Out-of-plane diode slope

**Check.** Fig. 16b out-of-plane low-field slope is about 0.2–0.4 T⁻¹ (reading uncertainty included) against an in-plane maximum of about 1.2 T⁻¹, a factor of 3–6. App. A3 instead compares it with the value along the wire (0.35 T⁻¹), which agrees with the figure. The sign reversal at ±0.15 T means the slope depends on the fit window.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 16b, App. A3
- **Would settle it:** Quote the out-of-plane ηB with its fit range.
- **Summary:** The plotted low-field slope is about a quarter of the maximum.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
