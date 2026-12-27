# Group C: gate dependence

### C-01: δφ0 falls from about 2π to below π/2 as V_BG goes from 10 V to −7 V

**Claim (verbatim).** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V" (p. 2–3, Fig. 3a)

**Internal evidence.** Fig. 3a has eight points; I read 0.5π (−7 V), 0.7π, 1.1π, 1.6π, 1.8π, 2.0π, 2.1π, 2.1π (10 V), each ±0.1π, with error bars of a few hundredths of π that combine the fit uncertainty and the detection threshold. The two end values match the text (about 2.15π against "≈ 2π" at 10 V, about 0.52π against "≲ π/2"). The value at 10 V does not match Fig. 2c, which was taken at the same V_BG = 10 V and V_PG = 5 V: its markers at ±40 mT sit at about +1.25π and −1.2π (red branch) or +1.1π and −1.5π (blue branch), so δφ0 from Fig. 2c is about 2.4π or 2.6π, 0.3–0.5π above Fig. 3a, and the paper does not say which sweep or which correction Fig. 3a uses. That is about the size of the ±0.4π calibration uncertainty the plateau flatness allows (B-03); it does not change the finding that the suppression is large, but the absolute δφ0 at 10 V is uncertain by about 20% even within the paper. The trend is smooth and monotonic and the two insets show the pattern displacement directly. A constant error in the cross-talk correction adds the same amount to every point, so the factor-of-four change cannot come from it (the correction does not depend on gate). If the correction has an angle error of 0.07° (the flatness of the Fig. 2c plateaus bounds it near there, see B-03), the whole curve moves by up to about ±0.4π; the suppression stays large (about 1.7π to 0.1π, or 2.5π to 0.9π).

**Literature.** [19] (Mayer et al.) and [21] report gate-tunable anomalous phase in planar junctions; neither is the same system, and I did not use them to judge this claim.

**Alternatives.** (i) The target-gate compensation (C-03) changes the junction itself along with V_BG, so the plotted dependence is along a path in (V_BG, V_TG), with V_TG not reported. (ii) A loss of transparency at negative V_BG reduces the number of channels and the supercurrent (I_SW up to about 40 nA at 10 V, about 6 nA at −7 V, insets), which could reduce a phase that scales with the channel number. (iii) Non-rigid changes of the current-phase relation with gate (harmonic content, [25, 26]) can move the fundamental-harmonic phase without a change of φ0 (see B-05). The data do not separate these, and the claim does not say which applies.

**Standard practice.** The ratio I_SW^R/I_SW^T and V_TG at each point should be shown (P-26, P-21); the paper states only that the ratio is "approximately" constant.

**Strongest reading.** The measured phase excursion of the interference pattern between ±40 mT falls by a large factor as V_BG goes from 10 V to −7 V on device 1, along a gate path that also involves the target-junction gate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 2c; p. 3
- **Summary:** The large, gate-dependent change in δφ0 is directly shown and does not depend on a constant calibration offset; the gate path includes target-gate compensation.

### C-02: weaker, systematic enhancement of δφ0 on lowering V_PG

**Check.** Fig. 3b has five points on a y-axis truncated to 2π–2.4π: about 2.13π (5 V), 2.15π, 2.24π, 2.30π, 2.34π (−5 V) (read against the 2π and 2.4π ticks, ±0.03π), with error bars about ±0.03–0.04π. The trend is monotonic and the span, about 0.2π, is several times the error bars, so within device 1 it is a measured trend. It is a change of about 9% of the value, against about 75% for V_BG, which the truncated axis visually exaggerates. Device 2 shows the opposite sign (Fig. S2c) from two points, which makes "systematic" a statement about device 1 only (see C-05, C-06). The V_TG compensation (C-03) also applies here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small, monotonic V_PG trend in device 1; the opposite sign in device 2 limits its generality.

### C-03: target-gate compensation holds the switching-current ratio approximately constant

**Claim (verbatim).** "compensating with the target junction gate to maintain an approximately constant switching-current ratio ... and minimize changes in the interference response arising from junction asymmetry" (p. 3)

**Internal evidence.** Stated only. No values of I_SW^R/I_SW^T or of V_TG are given anywhere, and the text says the compensation fails at V_BG below −7 V. The reference junction's phase is held fixed only to the extent I_SW^R ≫ I_SW^T, which is not quantified either; in an asymmetric interferometer the pattern phase depends on the ratio, so a drifting ratio would change the fitted phase.

**Alternatives.** The compensation itself is a gate change on the junction, so it adds a second gate dependence to every point of Figs. 3a,b.

**Standard practice.** A plot of the ratio and V_TG against the swept gate is cheap and is what the claim needs (P-26, P-21).

**Strongest reading.** Compensation was applied; how well the ratio was held is not shown, and the compensating gate is a further variable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 3 caption
- **Would settle it:** a table or plot of I_SW^R/I_SW^T, I_SW^T and V_TG at each gate point of Fig. 3.
- **Summary:** Compensation is stated but not shown, and it is an additional gate variable.

### C-04: gating reveals sensitivity to the transverse electronic structure

**Claim (verbatim).** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire." (Abstract; p. 3)

**Internal evidence.** The first half is C-01 and C-02. The second half rests on the "contrasting responses to back-gate and plunger-gate tuning" (p. 3): V_BG lowers δφ0 strongly, V_PG weakly raises it. The text argues this means the phase depends "not only on carrier density, but also on the spatial distribution of electronic states within the nanowire", supported by the simulation (E-01 to E-04) and by the End Matter model, whose width dependence concerns nanowire width, which the experiment did not vary. The paper itself says the plunger gates tune "the target-wire leads from the sides and above, whereas a global back gate tunes the nanowires from below, including the junction regions" (p. 1). Two gates acting on different regions give different responses without any transverse effect: the back gate changes the junction and the leads, the plunger gates mainly the leads, and the End Matter model shows that the lead/weak-link chemical-potential mismatch alone changes φ0 from −0.12π to −0.02π (p. 8). That is a longitudinal, not transverse, sensitivity. In device 2 the plunger-gate sign reverses (Fig. S2c), which the paper attributes to shell orientation (C-06) without a calculation.

**Literature.** [27–30] establish that gates redistribute states across the cross-section; they do not bear on this phase.

**Alternatives.** Junction versus lead tuning (above); a change of channel number and transparency (C-01 alternative ii); a combined V_BG and V_TG effect (C-03).

**Standard practice.** To show sensitivity to the transverse distribution, one would vary a quantity that changes it at fixed density and junction transparency, or show the same dependence on devices with different shell orientation by design (P-7, P-33). Neither is done.

**Strongest reading.** Gate voltages change the magnitude of the pattern phase excursion strongly (V_BG) and weakly with a sign that is device-dependent (V_PG); the dependence is not shown to originate in the transverse electronic structure rather than in density and junction/lead mismatch.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1; p. 3; Fig. 3; Fig. S2c; p. 8
- **Would settle it:** the same V_BG and V_PG scans on several devices with differing known shell orientations, or a gate-pair scan at fixed junction transparency and density, together with a calculation of φ0 itself on the simulated cross-section.
- **Summary:** Strong gate dependence is shown; its attribution to the transverse structure is not separated from junction/lead mismatch or density.

### C-05: both devices show electrostatic control

**Check.** Fig. S2a shows the same hysteretic branches in device 2, separated at zero field (φ0 spans about ±0.75π; the zero-field separation is about 0.8π). Fig. S2b,c each hold two points joined by a dashed line that the caption calls "guides to the eye", and no error bars: V_BG −7 to 10 V changes δφ0 from about 0.9π to 1.1π (a 20% change, against 75% for device 1), and V_PG −5 to 5 V changes it from about 0.75π to 1.0π, in the sign opposite to device 1. With the error bars of device 1 (a few hundredths of π) a 0.2π step is probably significant, but this is not shown. The statement that both devices show some control and differ in plunger response is what the data show; "consistent with the back-gate response of device 1" holds for the sign only, not the size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** full gate scans with error bars on device 2.
- **Summary:** Device 2 reproduces the hysteresis; its gate dependence is two points per scan with no uncertainty, weaker than device 1, and opposite for V_PG.

### C-06: shell orientation explains the different plunger-gate responses

**Claim (verbatim).** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates, despite the nominally identical lithographic design." (SM p. 2)

**Internal evidence.** A qualitative argument that decreasing V_BG moves states toward the Al-covered region and decreasing V_PG toward the EuS-covered side, using the orientation of device 2 "independently determined" (Fig. S2a inset). No simulation of device 2 is shown, though the paper has the tool to run one (Fig. 4 is for device 1's orientation). The orientation of each device is inferred from micrographs (SM p. 2). The sign of the plunger-gate response in device 1, simulated with α only, rises with decreasing V_PG; for device 2 the explanation is given in terms of overlap with "the magnetic and superconducting regions", that is, in terms of the exchange field and the gap, not α, so the explanation changes quantity between devices. The main text does not mention the device-2 reversal; its conclusion that the simulation reveals a correspondence (p. 4) is written from device 1 alone.

**Alternatives.** The device-to-device difference could come from doping, charge disorder or junction details that the paper elsewhere notes limit the correspondence (SM p. 5: "Sample-dependent doping, charge disorder, and electrostatic screening further limit a direct correspondence").

**Standard practice.** A model offered as the explanation for a sign should be run on the second device's geometry before the sign is called understood (P-31).

**Strongest reading.** The reversal is compatible with an orientation effect; this has not been tested, and the simulation is not shown to predict the sign for device 2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM p. 2; SM p. 5; p. 4
- **Would settle it:** the Fig. 4 simulation run on device 2's orientation, showing the V_PG and V_BG trends of α (and of h_ex and Δ) next to Fig. S2.
- **Summary:** A post-hoc qualitative argument; the one test of the model's sign prediction (device 2) is not run, and the conclusion omits the reversal.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (E-03), C-05, C-06 (E-03, E-04)
- Registry changes made in this phase: none
