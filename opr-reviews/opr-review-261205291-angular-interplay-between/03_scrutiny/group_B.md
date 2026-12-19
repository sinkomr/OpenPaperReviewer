# Group B: Zero-field nonreciprocity (Fig. 1)

Passages re-read: Sec. II.A (pp. 3–4), Eq. (1), Figs. 1(d) and 1(e) rendered at 400 dpi, Methods B.

### B-01: Eq. (1)

**Check.** Recomputed: V = R(I)·I = R0I + γR0I²; with I = I0 sin ωt, I² = (I0²/2)(1 − cos 2ωt), so V = γR0I0²/2 + R0I0 sin ωt − (γR0I0²/2) cos 2ωt, as printed. The expansion holds for weak nonlinearity (γI ≪ 1); the step-like windows in Fig. 1(e) lie outside that regime, which matters for B-07, not for the algebra.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Zero-field V2ω absent in normal state, peaks at 14 K, vanishes at zero resistance

**Claim (verbatim).** "The zero-field V2ω is absent in the normal state, emerges across the superconducting transition, peaks at 14 K and vanishes again upon entering the zero-resistance state." (Sec. II.A, p. 4)

**Internal evidence.** In Fig. 1(d) the 0 T trace (ϕ = 180°, 250 μA) is near 0.00 mV above ~22 K, reaches about −0.07 mV at the marked 14 K, and returns to about 0.00 mV at 2 K. This matches the text. The resolution is not stated (the scatter of the normal-state points is roughly ±0.005 mV, read from the plot), and the lock-in output, phase setting and rms/amplitude convention are not given (P-33, P-34, P-36).

**Literature.** The form (a peak within the resistive transition) is that reported for fluctuation-enhanced nonreciprocity in [10] [C-008]; not opened in this run and not needed for the observation.

**Alternatives.** A second harmonic can arise from source distortion, input overload or heating (P-35). A source or amplifier artefact would not normally be confined to the transition, so the temperature profile itself argues against it; heating-induced second harmonics would also be largest where dR/dT is largest, which is in the transition, so heating is not excluded by the profile.

**Standard practice.** A null measurement (sample replaced by a resistor, or the current direction reversed and the sign checked), the phase of the signal, and the current dependence V2ω ∝ I² in the weak-nonlinearity regime. The angular reversal is reported in Figs. S7–S16 (not available).

**Strongest reading.** A zero-applied-field second-harmonic signal of ~0.07 mV appears only within the resistive transition and peaks at 14 K, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: With field, the V2ω peak shifts down and is "progressively suppressed"

**Claim (verbatim).** "With increasing B⊥, the peak shifts to lower temperature and is progressively suppressed." (Sec. II.A, p. 4)

**Internal evidence.** In Fig. 1(d), read at 400 dpi, the 2 T trace levels off at about −0.04 mV below ~8 K; the 4 T trace reaches about −0.08 mV and the 12 T trace about −0.13 mV at 2 K, still growing in magnitude as T falls, with no peak inside the plotted range. The 0 T peak is about −0.07 mV. The magnitude at 4 T and 12 T therefore exceeds the zero-field peak, which is the opposite of "progressively suppressed" for these fields. The shift of the signal to lower temperature is consistent with the figure.

**Literature.** Field-induced (magnetochiral) nonreciprocity that grows with field is the usual expectation for a noncentrosymmetric superconductor [10, 55] [C-008, C-013]; not opened in this run, and the verdict does not rest on it.

**Alternatives.** If "the peak" means only a zero-field-like component that is separated from a field-induced background, the sentence could be intended that way, but no such separation is shown.

**Standard practice.** P-5: a figure should show what the text says.

**Strongest reading.** With field the signal moves to lower temperature; at 4 T and 12 T it becomes larger in magnitude, not smaller.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), traces at 2, 4 and 12 T versus 0 T
- **Would settle it:** the field-dependent traces down to the temperature of their peak, with a stated decomposition if a zero-field component is meant.

### B-04: Vd.c. defines a rectification window in the dissipative range

**Check.** Fig. 1(e) shows Vd.c. = 0 below a threshold, an abrupt step to about −5 mV, and an abrupt return to zero at higher current, for each temperature: a window, as stated. The I–V branches are not shown in the main text; the window form is the standard one for a rectifier whose critical currents differ between polarities [33, 41] [C-009, C-010], cited appropriately (not opened in this run; not needed for the observation).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Window shifts to lower current with temperature

**Check.** In Fig. 1(e) the windows move from about 770–910 μA (2 K) down to about 150–230 μA at the highest temperature that shows one. The legend lists six temperatures (2, 10, 12, 14, 20, 30 K) but about five windows are visible, and the colours of the 20 K and 30 K traces are hard to tell apart, so which trace is which at the top end cannot be confirmed (Q-5). The trend itself is clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Signals absent outside the superconducting regime, "establishing zero-field superconducting nonreciprocity"

**Claim (verbatim).** "In our results, both signals remained below the experimental resolution outside the superconducting regime (Figs. 1(d) and 1(e)), establishing zero-field superconducting nonreciprocity in capping-free Sm0.95−xCa0.05EuxNiO2." (Sec. II.A, p. 4)

**Internal evidence.** Fig. 1(d) (0 T) and Fig. 1(e) support that both signals appear only within or below the superconducting transition; this is the control that the effect is absent in the normal state (P-7), and it is shown. The experimental resolution is not stated (P-21). "Zero field" means zero applied field: the residual field of the magnet is not given, although the same runs included sweeps to 12 T (Fig. 1d) and 8 T (Methods B), after which superconducting magnets commonly retain a remanent field; field-reversal or field-offset data around zero are not shown in the main text.

**Literature.** Hou et al. [C-003] show diode effects in plain Nb and V films "employing external magnetic fields as small as 1 Oe", from asymmetric edge barriers and Meissner screening, and a non-volatile diode effect from the fringing field of a magnetic layer. The present compound is reported to carry net magnetization ([50] [C-012], not opened). So the "zero-field" label needs the residual field and its effect to be quantified.

**Alternatives.** (i) Remanent field plus edge asymmetry [C-003]; (ii) trapped flux after field sweeps; (iii) an intrinsic magnetization of the film; (iv) heating-related second harmonic. The paper says Sec. S5 addresses trapped flux and heating; that section was not available.

**Standard practice.** For zero-field diode claims: the residual field measured or compensated, data at small fields of both signs showing the zero-field value, and a field-training or demagnetisation protocol (P-45).

**Strongest reading.** At nominally zero applied field, a rectified voltage and a second-harmonic voltage appear only within the superconducting regime of these devices. That the effect persists at true zero field, and so is a zero-field effect in the sense used for intrinsic time-reversal breaking, rests on material not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 1(e); Methods B; C-003
- **Would settle it:** Vd.c. and V2ω versus small perpendicular field of both signs around zero, with the residual field of the magnet measured (or after demagnetising the magnet), showing a finite, field-symmetric offset at B = 0.

### B-07: Figs. 1(d) and 1(e) are views of the same nonreciprocal regime

**Claim (verbatim).** "Figs. 1(d) and 1(e) thus provide temperature- and current-dependent views of the same superconducting nonreciprocal regime." (Sec. II.A, p. 4)

**Internal evidence.** Both signals lie in the superconducting regime. But Eq. (1) predicts |V2ω| = |Vd.c.|, and the magnitudes differ by about two orders: Fig. 1(d) gives |V2ω| ≈ 0.07 mV at 250 μA and 14 K, while Fig. 1(e) gives |Vd.c.| ≈ 5 mV inside the windows. Ratio ≈ 5/0.07 ≈ 70. At 14 K, 250 μA may or may not fall inside the window (the 14 K trace appears to span about 230–400 μA, subject to the legend ambiguity in B-05). The measurements also use different frequencies (17.777 Hz versus 10 kHz), and whether the lock-in value is rms or amplitude is not stated (P-36). The paper says rectification and second harmonic "were compared at matched temperatures and a peak current of 250 μA" (Methods B) and points to Fig. S17, which was not available.

**Literature.** None needed.

**Alternatives.** The two readouts may sample different parts of the response (weak nonlinearity versus switching), in which case they are related but not "the same" in the quantitative sense of Eq. (1).

**Standard practice.** A direct comparison of V2ω and Vd.c. at the same current, temperature and frequency, with the rms/amplitude convention stated.

**Strongest reading.** Both readouts detect nonreciprocity confined to the superconducting regime; their quantitative equivalence, which Eq. (1) implies, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); Figs. 1(d), 1(e); Methods B
- **Would settle it:** V2ω and Vd.c. measured at the same current, temperature and frequency, plotted together against current.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06 (E-01), B-01 (B-07)
- Registry changes made in this phase: none
