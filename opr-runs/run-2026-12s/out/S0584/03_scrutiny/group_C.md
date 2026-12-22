# Group C: Transport at 10, 75 and 300 K (Figs. 3, 4)

### C-01: Ohmic contacts

**Check.** The insets of Fig. 3(b) and 3(e) show linear V-I for both contact pairs. The two- or four-probe definition of R is not stated (P-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b inset
- **Summary:** V-I curves are linear to 0.16 mA.

### C-02: Field shift from transport

**Claim (verbatim).** "The field shift indicated by the blue curve corresponds to the exchange bias field determined from transport measurements" (Sec. II, p. 8, Fig. 3(b))

**Internal evidence.** The R(H) peaks sit at about -160 and +130 Oe, a midpoint of -15 ± 15 Oe (read from Fig. 3(b)); the dashed line is near -55 Oe and magnetometry gives 63 Oe (Fig. 2). No number is printed.

**Literature.** Ref. [22] is not needed to read the figure.

**Alternatives.** Sweep-step or remanence offsets.

**Standard practice.** A stated value and method (P-2).

**Strongest reading.** The R(H) curves are slightly asymmetric about zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 2a
- **Would settle it:** Peak positions with uncertainty and field-reversed cooling.
- **Summary:** The two resistance peaks are centred near -15 Oe, not at the marked line near -55 Oe.

### C-03: Uniform field dependence at 10 K

**Check.** Above a few kOe the three curves in Fig. 3(c) are smooth at the plotted scale (about 1 pixel per 0.04 Ω). This says nothing about ripples smaller than that (see C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The high-field curves are smooth at the plotted resolution.

### C-04: No oscillation at 10 K

**Claim (verbatim).** "At 10 K, the exchange coupling is sufficiently strong that no self-oscillation effects are observed." (Sec. II, p. 9)

**Internal evidence.** The Py ripple of Fig. 6 has amplitude about 0.04 Ω (digitized). Fig. 3(c) spans 8 Ω, so the ripple is only about 2-3 pixels peak to peak in the embedded image, well below the marker size. No zoom or residual is given. The text points to 'the inset of Fig. 2(b)' for maximum current; that inset is dM/dH.

**Literature.** No outside source needed.

**Alternatives.** Ripple present but invisible; different sample or field step; exchange coupling as cause is one option among several.

**Standard practice.** P-11: residuals after background subtraction, at the same field step as Fig. 6.

**Strongest reading.** No ripple larger than about 0.1 Ω is visible at 10 K and 0.1 mA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 3e, 6a
- **Would settle it:** Residual plots of the 10 K sweeps on the scale of Fig. 6.
- **Summary:** Fig. 3 cannot resolve a ripple of the size shown in Fig. 6, and the cause of any absence is not tested.

### C-05: Smooth angular AMR at 10 K

**Check.** Fig. 3(d) shows a clean cos² angular dependence, 374 to 380.5 Ω, as expected for Permalloy AMR.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** A clean two-fold angular dependence of 6.6 Ω is shown.

### C-06: AMR amplitudes of the two bilayers

**Check.** Fig. 3(d) (Py) spans about 6.6 Ω and Fig. 3(f) (Pt) about 0.004 Ω, so the labels are swapped; the sentence as printed is also self-contradictory. The ratio 6.59/0.0039 = 1.69e3 (1.69e5 %) is arithmetically right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 3f
- **Summary:** The two values are interchanged.

### C-07: Origin of the Pt angular signal

**Claim (verbatim).** "the AMR observed in Fig. 3(e) originates from the rotation of antiferromagnetic spins at the surface of IrMn3" (Sec. II, p. 10, Fig. 3(e))

**Internal evidence.** Fig. 3(e) shows a field sweep identical for three in-plane directions; the angular signal (about 1.2e-5 of R) is in Fig. 3(f). Nothing tracks the orientation of AFM spins.

**Literature.** Ref. [42] is, by its title, a review of antiferromagnetic spintronics (not opened).

**Alternatives.** Spin Hall magnetoresistance in Pt, proximity-induced moments in Pt, ordinary magnetoresistance from a small out-of-plane misalignment, temperature drift during rotation; none is excluded.

**Standard practice.** Angular scans in three planes, thickness series, IrMn3-free control (P-3, P-5).

**Strongest reading.** A twofold angular signal of about 4 mΩ exists in IrMn3/Pt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 3f
- **Would settle it:** Three-plane angular scans and a Pt-only control.
- **Summary:** No measurement separates rotating AFM spins from other angular magnetoresistance sources.

### C-08: Pt nearly ferromagnetic

**Claim (verbatim).** "platinum behaves as a nearly ferromagnetic material due to the Stoner criterion [43]" (Sec. II, p. 10)

**Internal evidence.** No measurement of Pt magnetism is made.

**Literature.** Zhou, Liu and Chien report switching by two macroscopic domains in wedged Permalloy/FeMn [C-012]. That Pt has a large Stoner-enhanced susceptibility is textbook knowledge (recalled), not shown to matter here.

**Alternatives.** Not applicable.

**Standard practice.** Cite a relevant source.

**Strongest reading.** Pt is a strongly enhanced paramagnet (general knowledge, not from [43]).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-012
- **Would settle it:** A source on Pt Stoner enhancement or proximity magnetism.
- **Summary:** The cited work is a Permalloy/FeMn domain study and says nothing about Pt in its abstract.

### C-09: NMSHE contributes but does not destabilize

**Claim (verbatim).** "the NMSHE contributes to the AMR signal but does not induce instability at this temperature" (Sec. II, p. 10)

**Internal evidence.** One current and one temperature; no quantity isolates an NMSHE term. On the 0.12 Ω axis of Fig. 3(e) a ripple as large as the largest Pt ripple of Fig. 6 (up to about 10 mΩ peak to peak) would be marginally visible, and none is seen; smaller ripples would be hidden under the overlapping markers. A smooth sweep does not show that the NMSHE contributes.

**Literature.** None.

**Alternatives.** All signals could be ordinary magnetoresistance.

**Standard practice.** P-9, P-11.

**Strongest reading.** No ripple is visible in the Pt sweeps at 10 K at the plotted scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 3f, 6d
- **Would settle it:** Current-odd or thickness-dependent separation of the SHE term; residual plots.
- **Summary:** No spin Hall contribution is isolated; the smooth sweep rules out only a relatively large ripple and says nothing about the NMSHE.

### C-10: Fig. 4(a,b) agree with magnetometry

**Claim (verbatim).** "These results are consistent with the hysteresis-loop measurements shown in Fig. 2(c)." (Sec. II, p. 11, Figs. 4(a), 4(b))

**Internal evidence.** The text says Figs. 4(a),(b) show the temperature dependence of coercivity and exchange bias; they show R(H) at two temperatures with a peak at H ≈ 0 on a ±1 kOe axis. No H_C or H_EB is extracted.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Extracted values with uncertainties (P-2).

**Strongest reading.** Both sweeps show a low-field AMR peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b
- **Would settle it:** Fitted peak positions versus temperature.
- **Summary:** No coercivity or exchange bias value can be read from panels showing a single peak at zero field.

### C-11: Weak non-linearity signals a threshold

**Claim (verbatim).** "suggesting that the MSHE is approaching the threshold required to induce oscillations in the AMR" (Sec. II, p. 11, Fig. 4(e))

**Internal evidence.** One [001] curve bends at low field. The paper gives no current series, so no threshold exists in the data.

**Literature.** Current-driven oscillation is identified by microwave-frequency signals above a current threshold [C-001, C-002].

**Alternatives.** Ordinary AMR saturation, magnetization rotation, or field misalignment.

**Standard practice.** P-8.

**Strongest reading.** The 300 K [001] curve is slightly non-linear below about 30 kOe.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** A current series with spectra.
- **Summary:** A curvature in one curve has many ordinary causes and no threshold is measured.

### C-12: Angular curves shift with field at 300 K

**Check.** Fig. 4(f) shows vertical offsets between the 30, 70 and 85 kOe curves; the angular amplitude is nearly unchanged, so 'shifts in the resistance level' is the accurate reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Summary:** The 30, 70 and 85 kOe curves are offset from one another.

### C-13: Shifts are evidence of an oscillatory regime

**Claim (verbatim).** "This behavior provides further evidence that the AMR approaches an intrinsec oscillatory regime at high temperatures or DC current." (Sec. II, p. 11)

**Internal evidence.** Fig. 4(e) falls by about 0.055 Ω/kOe. That predicts 40 × 0.055 = 2.2 Ω from 30 to 70 kOe and 0.8 Ω from 70 to 85 kOe; Fig. 4(f) shows about 2.2 and 0.7 Ω. One DC current is used in Fig. 4, so no current dependence is tested.

**Literature.** None needed.

**Alternatives.** Ordinary field-linear negative magnetoresistance fully accounts for the offsets.

**Standard practice.** P-5, P-8.

**Strongest reading.** Resistance at 300 K decreases linearly with field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4e, 4f
- **Would settle it:** Show any residual after removing the linear magnetoresistance.
- **Summary:** The offsets equal the linear field slope already seen in Fig. 4(e).

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
