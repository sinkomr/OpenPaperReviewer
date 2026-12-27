# Group D: Temperature dependence

### D-01: Néel temperature

**Check.** The fit in Fig. 5a follows the data and agrees with 307.5 K from susceptibility. The ±0.15 K is a fit error and excludes thermometry and window dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with the susceptibility value.

### D-02: Critical exponent

**Claim (verbatim).** "an fitted critical exponent β = 0.25732(45) that is numerically close to the mean-field tricritical value β = 0.25 [47, 48] but differs substantially from the previous powder neutron value of 0.317(20)" (Sec. IV C)

**Internal evidence.** One window (250–310 K, reduced temperature up to about 0.19, far from the asymptotic regime), no window test, FCC data taken in 2 T. The five-figure value with ±0.00045 is a fit statistic. Extinction, which the paper raises for this reflection, compresses strong intensities and lowers the fitted exponent.

**Literature.** 0.317(20) is attributed to [C-014]; only its abstract was read, which confirms critical exponents were measured but not the number. A film study described its peaks with a Heisenberg exponent [C-001].

**Alternatives.** Window choice, extinction, thermal lag during cooling.

**Standard practice.** β against fit window with systematic error (P-15).

**Strongest reading.** An effective exponent near 0.26 for this window and dataset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** fits over several windows, on an extinction-checked reflection, at zero field.
- **Summary:** An effective value only; its precision and the difference from 0.317 are not established.

### D-03: Anomaly in 60–88 K

**Claim (verbatim).** "an abnormal behaviour in the temperature dependence of the selected reflections is observed in 60–88 K" (Abstract)

**Internal evidence.** On the FCC branch, I(001) is 4750 at 84 K and 4700 at 73 K, then 4130 at 61 K: the drop lies between about 73 and 61 K (no points between are shown). The ZFC d step is at 61 K. But history dependence is not confined to this window: FCW lies about 15–17 % below FCC at 100 K, 140 K and 240 K for (0,0,1) (Fig. 5a), and also lies below it for (−1,0,−1) up to about 200 K (Fig. 5c). The text does not discuss this.

**Literature.** Anomalies near 81–83 K in susceptibility and magnetization are reported [C-003, C-009].

**Alternatives.** Sample movement in the field, thermal lag, extinction changes (see D-05, D-09).

**Standard practice.** Repeat cycle and a reference reflection (P-3).

**Strongest reading.** An abrupt FCC intensity drop between about 73 and 61 K and an apparent d step near 61 K, within a history dependence that extends to at least 240 K. The flat (1,1,0) intensity (Fig. 5b) argues against a plain beam or scale artefact.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5c
- **Would settle it:** a second FCC/FCW cycle with dense points from 2 K to TN.
- **Summary:** A step exists, but the FCC/FCW difference extends far above 88 K and is not addressed.

### D-04: Not a reversible transition

**Check.** Fig. 5f shows no corresponding step on warming, so the step is not a reversible equilibrium feature. A first-order transition with wide hysteresis is not excluded by one cycle, but the claim is worded cautiously.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The step does not recur on warming.

### D-05: d-spacing step

**Claim (verbatim).** "d(1̄,0,1̄) drops abruptly by ∆d/d = −0.229(75)%, while the integrated intensity and the peak width remain continuous." (Sec. IV C)

**Internal evidence.** Fig. 6b shows a clear step between two flat stretches. The paper derives d from the detector-spot centroid and arm angle; this scattering angle is insensitive, to first order, to a rotation of the crystal, which answers the rocking-shift objection it raises itself. It does not answer a displacement of the sample. In Fig. 6a the rocking centre moves by about 0.06–0.1° between the same scans, several times the 0.018° change of Bragg angle (tanθ × 0.00229, θ = 7.6°), so the crystal also moved or tilted at that temperature. The step rests on one reflection and one cooling run; integrated intensity against temperature for that run is not shown.

**Literature.** Saturated field-induced magnetostriction of MnTe is about 30 ppm [C-005]; this step is about 2300 ppm. Large but continuous spontaneous lattice changes are reported [C-008, C-003].

**Alternatives.** Translation of the crystal or mount, which shifts the detector centroid.

**Standard practice.** Confirm on several reflections, including a reference, and repeat (P-13).

**Strongest reading.** The apparent d value of this reflection steps at about 61 K in this run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C; Fig. 6a, 6b
- **Would settle it:** d-spacings of several non-parallel reflections through 61 K with the orientation matrix re-determined on each side.
- **Summary:** One reflection and one run; the crystal moved at the same temperature, and sample displacement is not excluded.

### D-06: Piezomagnetic explanation

**Claim (verbatim).** "The step seen from (1̄, 0, 1̄) at ∼ 61 K could be understood as the elastic fingerprint of a piezomagnetically coupled domain repopulation rather than of a bulk structural transition" (Sec. IV C)

**Internal evidence.** The data with the step were taken during zero-field cooling. The paper argues that the piezomagnetic tensor reverses between time-reversal domains, "so that the equilibrium lattice spacings depend on the domain configuration".

**Literature.** Piezomagnetism is a coupling F = Q_ijk H_i σ_jk, linear in field and stress [C-004]. The strain it gives is ∂F/∂σ = QH, which is zero at H = 0, so time-reversed domains have the same spontaneous lattice. The three 120° orientations can differ through magnetoelastic (quadratic in Néel vector) coupling, but the measured saturated magnetostriction is about 30 ppm [C-005], about 75 times smaller than 0.229 %.

**Alternatives.** Sample movement (D-05); a structural or local-structure effect.

**Standard practice.** A mechanism of the right symmetry and size (P-14).

**Strongest reading.** The origin is open; a magnetoelastic contribution is not excluded. A piezomagnetic origin at zero field does not follow.

The mechanism is offered as a possibility. The abstract and Sec. IV C leave the origin open and Sec. V draws nothing from it, so removing it leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV C; C-004; C-005
- **Would settle it:** a symmetry-resolved estimate of the zero-field strain, tested against several reflections.
- **Summary:** Piezomagnetism gives no strain at zero field, and repopulation strain is far too small.

### D-07: c-axis field component and extinction

**Claim (verbatim).** "there exists a possibility that some time-reversal domains may start to be detwinned in this temperature regime due to this c-axis component of the field, so this abruptly intensity drop is seen" (Sec. IV C)

**Internal evidence.** No measurement. A 1–2° tilt at 2 T gives 35–70 mT along c. Time-reversal selection is reported for millitesla fields applied on cooling through TN [C-010], so in an FCC run it would act near 307 K; no reason is given for onset at 61–88 K. Unpolarized intensity of (0,0,1) does not depend on the time-reversal population except through extinction, which is not measured.

**Literature.** See above.

**Alternatives.** Sample movement; change of mosaic state.

**Standard practice.** A test with the field reversed or tilted (P-4).

**Strongest reading.** A conjecture that has not been tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C; C-010
- **Would settle it:** FCC runs at two sample tilts.
- **Summary:** Offered as a possibility with no data and no reason for the temperature.

### D-08: MnTe2 not the cause

**Check.** A sub-percent phase cannot produce a 12 % drop of (0,0,1), and new ordering would add intensity on cooling, not remove it. The quoted 86.5 K was not verified from the abstract of [C-015].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Size and sign rule out MnTe2.

### D-09: Intrinsic to the sample

**Claim (verbatim).** "The observed anomaly in the temperature dependence of the selected reflections is therefore intrinsic to the measured α-MnTe sample" (Sec. IV C)

**Internal evidence.** The argument given is the exclusion of MnTe2. Other data in the paper help: the weak (1,1,0) reflection, measured in the same FCC/FCW runs, shows no step (Fig. 5b), which argues against a common change of beam or scale; and D23 and D9 both show anomalies between about 73 and 60 K. Neither excludes effects of crystal movement or changing extinction on the strong reflections: a rocking shift is visible (D-05), the dip and peak in the (1,1,0) difference curve (Fig. 5g) are not discussed, and each run was made once.

**Literature.** None needed.

**Alternatives.** Movement under field torque or mount contraction; thermal lag during FCC cooling; mosaic change.

**Standard practice.** Repeat cycle and several reference reflections (P-4, P-13).

**Strongest reading.** The anomaly is not from MnTe2, and is unlikely to be a plain beam-scale artefact.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C; Figs. 5, 6
- **Would settle it:** repeat cycles with several reference reflections.
- **Summary:** Excluding MnTe2 and a flat weak reflection do not exclude crystal movement or extinction changes.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
