# Phase 3: Group B, Magnetotransport and torque

### B-01: AHE loops and ferromagnetism

**Check.** Every RT-400 °C sample in Fig. 4 has a Hall loop of comparable amplitude. Hot-cap loops do not saturate by 10 kOe, which affects derived quantities (B-07) but not the presence of a response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Finite, reproducible Hall signals exist for every sample; saturation is a separate matter (B-07).

### B-02: Large damping-like SOT preserved

**Claim (verbatim).** "while preserving a large effective damping-like SOT response" (Abstract)

**Internal evidence.** The evidence is Fig. 4 (no fit curves) and Fig. 5d (values of -2 to -10). The function fitted, the fit range and the terms included are not given; Fig. 1d shows fitted curves without a formula, in Ω where Fig. 4 is in mΩ. Traces at different currents nearly coincide at high field and peak heights grow less than in proportion to current in some panels (400 °C cold-cap: about 3.4 to 3.7 mΩ for 10.5 to 14.5 mA, ratio near 1.1 against 1.38; RT hot-cap about 1.2), though the RT cold-cap peaks do scale (about 1.35), so linearity in J is not demonstrated (unless the plotted values were divided by current, which the paper does not say).

Calculation (reviewer). With Eq. (2), HDL = θ J (ħ/2e)/(Ms t). For the RT hot-cap film (θ = 9.7, Ms = 763 emu/cc, t = 1.2 nm) and J = 1.5×10¹⁰ A/m² (range of Fig. 1d, 1.3-1.8×10¹⁰; assumed to apply), μ0HDL ≈ 52 mT (HDL ≈ 520 Oe). For an in-plane film the damping-like signal is (RAHE/2) HDL/(H + Hk), and RAHE/Hk equals the slope of the hard-axis loop, about 24 µΩ/Oe for this film (Fig. 4), whether or not the loop saturates. This predicts about 6 mΩ at H → 0 and, with Hk ≈ 10 kOe, about 3 mΩ still at 10 kOe. The antisymmetric part of the measured trace at 10 kOe is about 0.35 mΩ, roughly nine times less. For the RT cold-cap film (θ = 2.5, Ms = 466) the prediction at 10 kOe is about 1.5 mΩ against about 0.4 mΩ (cold-cap slope about 37 µΩ/Oe, RAHE ≈ 0.24 Ω, Hk ≈ 7 kOe). The estimate scales linearly with J; an ordinary Nernst term of opposite sign could hide part of the signal, but none is reported. Even the low-field peak of the RT hot-cap trace (about 1.7 mΩ, which also holds any field-like part) is below the 6 mΩ predicted for the damping-like term alone. A factor of √2 or 2 from amplitude conventions would not close the gap. Agreement through J alone would need about 2×10⁹ A/m², and 10-15 mA in a bar some 20 µm wide (Fig. 1b, estimated) does not point to so small a value.

**Literature.** Avci et al. [C-011] give, for in-plane magnetised bilayers with H along the current, a field-like plus Oersted contribution through the planar Hall effect that is inversely proportional to the external field, and a damping-like term and thermoelectric terms that must be separated from it. Hayashi et al. [C-007], which the paper cites, also show that the planar Hall effect mixes the two torque components. Roschewsky et al. [C-012] report that an ordinary Nernst signal in Bi-Sb/Co can masquerade as damping-like torque and inflate the angle.

**Alternatives.** (1) Field-like and Oersted terms via planar Hall, ∝ 1/H: matches the steep low-field shape; not excluded. (2) Ordinary and anomalous Nernst or spin Seebeck voltages (Bi-containing film): not excluded. (3) Small Hk from a fit that lets it float: would inflate HDL; not testable because no fit is reported. (4) Magnetisation not saturated or multidomain at low field, where the hot-cap RT and 300 °C loops show extra structure: not excluded.

**Standard practice.** P-8, P-9 and P-10 are the core of a harmonic Hall measurement and none is shown. P-3: no reference stack.

**Strongest reading.** A second-harmonic Hall signal odd in Hx, largest at low field, is present in all stacks; its decomposition into torques is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5d; C-011; C-007; C-012
- **Would settle it:** In-plane angle scans (or φ = 45° against 0°) with several currents, fitted with damping-like, field-like/Oersted and Nernst terms, with the fit curves and HDL vs J shown; a Pt or W reference stack on the same tool.
- **Summary:** No fit or term separation is shown, the 1/H-like shape points to field-like/Oersted terms, and the quoted size is not visible at high field.

### B-03: Negative spin Hall angle

**Claim (verbatim).** "The corresponding second-harmonic signals show a negative spin Hall angle under the present sign convention and remain sizable in both process families." (Sec. 3.2, p. 11)

**Internal evidence.** The 'present sign convention' is never defined. No reference film of known sign is shown. The sign of the step in R2ω at H = 0 is the same in every panel of Fig. 4, but that step can be set by the field-like/Oersted term (B-02).

**Literature.** Earlier YPtBi reports from overlapping groups give positive angles: Shirokura et al. [C-001], [C-002]; Kagami et al. [C-003] report switching polarity the same as Pt for YPtBi/Ta/CoFeB. The paper notes the contrast and offers W at the interface as the cause. A sign reversal with a thin spacer is not impossible: [C-003] itself sees one at 0.8 nm Ta.

**Alternatives.** Sign convention or wiring; field-like/Oersted dominance; a negative-SHA β-W contribution (Fig. 2c labels β-W in the RT trace); Nernst voltages; a real interface sign change. None is excluded.

**Standard practice.** A sign calibration is routine when a sign reversal is claimed (P-3).

**Strongest reading.** The second-harmonic step has one sign in all samples.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Sec. 3.2; paper: Fig. 4; C-001; C-002; C-003
- **Would settle it:** Measure a Pt (positive) and a β-W (negative) stack with the identical wiring, field direction and analysis, and SOT switching polarity on a perpendicular variant.
- **Summary:** The sign is opposite to prior YPtBi reports, with no sign reference, and rests on an unseparated signal.

### B-04: Response before crystallisation

**Claim (verbatim).** "the large stack-level response persists before the onset of full crystallization" (Sec. 3.2, p. 11)

**Internal evidence.** The structural half holds (A-01): the signals in Fig. 4 are recorded on disordered films. The 'large response' half depends on B-02.

**Literature.** See B-02.

**Alternatives.** See B-02.

**Standard practice.** See P-8 to P-10.

**Strongest reading.** A second-harmonic signal is present before crystallisation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 4, 5d
- **Would settle it:** Same as B-02.
- **Summary:** The existence and size of the torque response are not established (B-02).

### B-05: No correlation with bulk crystallisation

**Claim (verbatim).** "the response does not correlate with bulk crystallization of YPtBi" (Abstract)

**Internal evidence.** Fig. 5d: at 450 °C the cold-cap values (-5.3, -6.0) are larger in magnitude than the disordered cold-cap values (-2.1 to -3.9), while the hot-cap values (-1.8, -2.7) are the smallest of that family. So crystallisation goes with opposite changes in the two families: there is no common trend, but there is not evidence of independence either. One or two points per condition.

**Literature.** Shirokura and Hai [C-002] report that the angle falls when crystallinity degrades at lower growth temperature, and recovers when Ar pressure is tuned, so a crystallinity dependence is possible in this material.

**Alternatives.** Compensating changes in interface and bulk; scatter between devices.

**Standard practice.** P-2, P-7.

**Strongest reading.** The reported angles show no common monotonic dependence on whether the YPtBi is crystallised.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 5d
- **Would settle it:** Replicate angles with uncertainties at each temperature, plotted against a quantitative crystalline fraction.
- **Summary:** The reported values show no single trend with crystallisation, but they are few, unexplained by uncertainties and rest on B-02.

### B-06: Hot-cap conductivity

**Check.** Fig. 5a: hot-cap R is 187-218 Ω against 208-248 Ω for cold-cap at 300-450 °C; about equal at RT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Hot-cap resistance is lower at 300-450 °C.

### B-07: Hot-cap magnetic retention

**Claim (verbatim).** "the same branch retains larger 𝑀𝑀s and 𝐻𝐻k over a broader portion of the process window" (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 4: every hot-cap loop is a straight line to ±10 kOe (with a low-field feature at RT and 300 °C). Fig. 5c nevertheless gives Hk = 9.3-10.9 kOe, at or beyond the largest applied field, and Fig. 5e gives RH ≈ 0.24 Ω, which equals the value at 10 kOe and is a lower bound. Fig. 5c and 5e have no hot-cap points at 350 °C, though a line is drawn through that temperature. Ms (Fig. 5b) has no stated method. Hk carries the unit Ω. Since the damping-like field scales with (H + Hk), the hot-cap angles, including the largest ones, depend on these values (their standing is judged in B-02). The ordering the claim states survives: hot-cap loops are still linear at 10 kOe while cold-cap loops bend at 5-7 kOe (Fig. 4), and reported Ms is larger at every temperature (Fig. 5b). What is missing is the value and its uncertainty, not the comparison.

**Literature.** Harmonic analysis takes Hk and RAHE as inputs [C-007].

**Alternatives.** Hk could be well above 10 kOe.

**Standard practice.** P-11.

**Strongest reading.** Hot-cap films have larger reported Ms and a harder out-of-plane response (Hk at least about 10 kOe).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 5c
- **Would settle it:** Hall or magnetometry loops to well above saturation (for example 20-30 kOe), and the Ms method with uncertainty.
- **Summary:** The hot-cap ordering holds, but loops never saturate, so the Hk values near 10 kOe and RAHE are not determined by the data shown.

### B-08: No 1/R scaling

**Check.** The values of Fig. 5a and 5d are not monotonically related. This is a statement about the reported angles, whose validity is judged in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 5d
- **Summary:** True of the reported numbers.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
