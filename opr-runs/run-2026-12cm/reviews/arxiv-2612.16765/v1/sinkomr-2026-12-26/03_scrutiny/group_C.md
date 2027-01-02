# Group C: TIC experiments and V_IF

### C-01: Choice of preconditioning time

**Check.** Fig. S2c peaks at 100 ms (0.18 mA/cm^2 at 1 V, one reference device, one point per decade).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2c
- **Summary:** The figure shows the stated selection rule.

### C-02: 100 ms is long enough to equilibrate

**Claim (verbatim).** "Based on the observed TIC timescales this preconditioning duration should be sufficient for complete ion redistribution and field screening." (p. 5; restated p. 12)

**Internal evidence.** Fig. S2c is not a saturation curve: J_initial at 1 V is 0.070 (10 ms), 0.180 (100 ms), 0.069 (1 s) and 0.033 mA/cm^2 (10 s). A maximum between a rise and a fivefold fall fixes neither the end of the rise nor the onset of the fall. The paper states that the fall is unexplained and leaves it to future work, but still treats 100 ms as equilibrium. It was measured for one device, one stack and one voltage. The paper's reply (p. 12) is that the maximum marks equilibration of the fast ions and the later fall is a separate, slower process; the current also decays within about 30 ms (Fig. S2b). With one point per decade, a peak shows neither saturation at 100 ms nor that the decline has not begun.

**Literature.** The BACE analysis of [12] assumes screening at V_pre [C-005].

**Alternatives.** A slower process (second ionic species, contact reaction, trapped charge) may already act at 100 ms; equilibration may be incomplete at 100 ms; either would shift V50% and the quasi-steady-state J-V. Neither is excluded.

**Standard practice.** J_initial(t_pre) on a finer time grid, at several V_pre, for each stack, with V_IF reported at two or three t_pre values (P-23).

**Strongest reading.** 100 ms is the time of largest TIC signal in one reference device at 1 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2c
- **Would settle it:** V_IF and ionic PCE change for each stack at several t_pre around 100 ms.
- **Summary:** A peak between a rise and a fivefold fall does not show equilibration.

### C-03: Hysteresis is small

**Claim (verbatim).** "confirming that hysteresis was small and that preconditioning for 100 ms induced only minor changes in the device." (p. 5)

**Internal evidence.** Fig. S3b, one device: forward and reverse agree below 0.5 V and above 1.2 V, but differ by about 0.053 vs 0.035 mA/cm^2 at 0.8 V and 0.137 vs 0.109 at 1.0 V, a horizontal shift near 0.05 V. The methods (p. 12) say reverse was run first; the Fig. S3 caption says forward was run first.

**Literature.** Not applicable.

**Alternatives.** A small shift could be device drift or history; it is not separated.

**Standard practice.** Stating which sweep was analysed, and V_IF from both.

**Strongest reading.** The knee moves by about 0.05 V between sweep directions in the device shown, which is comparable to the 0.07 V steps between some stacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3b, p. 12
- **Would settle it:** V_IF from both sweep directions for every device, with the true order stated.
- **Summary:** A 0.05 V shift in one device, and the scan order is stated two ways.

### C-04: Change of slope seen in experiment

**Check.** All four panels of Fig. 3 show a low-slope region followed by a steeper one; it is weakest without both layers. The observation is visible in the unsmoothed points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a-d
- **Summary:** Knee is visible in the raw points.

### C-05: Knee assigned to polarity switch

**Claim (verbatim).** "indicative of the ionic accumulation polarity switch." (p. 5)

**Internal evidence.** The evidence is resemblance to the simulated curves. J_initial changes sign near 0 V as expected for ionic drift. A peak and fall of σ_app is expected from the S-shaped simulated curves (Fig. 2b), but renewed rises, repeated peaks and negative σ_app (Fig. S4) are not reproduced there, and Fig. S2 shows an unexplained process. In favour of the assignment, the knee moves down when both layers are omitted (C-10), as contact energetics would suggest.

**Literature.** [10] finds in simulation that above the minimum-charge voltage, discharge of pre-accumulated ions can add considerably to the signal, and that at high forward bias injection can make the transport layers conductive [C-006], which supports a knee near V_IF, but it is not an experimental test.

**Alternatives.** Forward electronic injection with slow trap release, an electrochemical contact process above a threshold voltage, or voltage-dependent transport-layer depletion could also give an upturn. None is tested by measurement.

**Standard practice.** An independent V_IF on the same devices (the pulsed J-V slope method, Mott-Schottky, electroabsorption) or a transport-layer thickness series (P-12).

**Strongest reading.** The knee is consistent with an accumulation polarity switch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S2, S4; C-006
- **Would settle it:** An independent determination of the flat-ion voltage on the same devices.
- **Summary:** Consistent with a polarity switch, but no independent measurement tests the assignment on devices.

### C-06: Intersection method agrees on data

**Claim (verbatim).** "The linear intersection 𝑉pre (Fig. S5) yields comparable estimates for 𝑉IF ." (p. 5)

**Internal evidence.** Fig. S5 shows one device per stack; the two estimates agree within about 0.07 V for those four. The paper gives no values for the other devices, and the two without-SAM devices whose V50% depends on the peak choice (C-08) are not shown. Fit windows are chosen but not stated, and both estimators use the same J_initial points.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** All devices tabulated with both estimators.

**Strongest reading.** The two estimators agree for the four devices shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** A table of both estimates for every device.
- **Summary:** Shown for four of the devices only.

### C-07: Reference has the highest V_IF

**Check.** Means (vector): 836, 769, 698, 337 mV. The reference has the highest mean, as V50% with the first-peak rule; single devices overlap. The margin over the no-SAM stack is judged in C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** Highest mean V50% of the four stacks.

### C-08: Removing the SAM lowers V_IF slightly

**Claim (verbatim).** "The device without the SAM shows a slight reduction in 𝑉IF" (p. 5)

**Internal evidence.** Difference of means 67 mV (836 ± 72, n = 6; 769 ± 53, n = 5). Welch standard error 38 mV, t = 1.8; two-sided permutation p = 0.13. This is below the estimator's simulated per-device error of about 0.08 V. It also depends on the peak rule. In two of five no-SAM devices the 'first observed peak' is a small peak or shoulder near 0.9 V and σ_app then rises to 31 and 48 nS/cm. Recomputing V50% from the highest σ_app in the sweep moves them from about 0.72-0.74 V to 1.14 and 1.29 V, and the stack mean from the printed 0.77 V to 0.96 V, above the reference. The authors' rule is stated (p. 15), and the later rise could be a separate process; even under that rule the difference is not resolved (p = 0.13).

**Literature.** None bears on this.

**Alternatives.** Device scatter or the extraction rule can produce the difference. A curve still rising at 1.5 V may have no usable peak at all.

**Standard practice.** Pre-set peak rule, uncertainty on the difference, and result under alternative rules (P-11, P-19).

**Strongest reading.** The data do not resolve the sign of the change in V_IF on removing the SAM.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. S4b
- **Would settle it:** Sweeps extended until σ_app peaks, more devices, and a second estimator of V_IF.
- **Summary:** A 67 ± 38 mV difference whose sign reverses under a global-peak rule.

### C-09: Removing BCP lowers V_IF further

**Claim (verbatim).** "which decreases further for the case without BCP" (p. 5)

**Internal evidence.** Without BCP the mean V50% is 698 ± 43 mV (n = 6): 138 ± 34 mV below the reference (permutation p = 0.006) and 71 ± 29 mV below the no-SAM stack (p = 0.04). The reference comparison is robust to device scatter and to the peak rule (global peak gives 707 mV). The 'further' step from the no-SAM value inherits C-08.

**Literature.** None.

**Alternatives.** A change in band offset at C60/Cu could shift V50% in a direction different from V_IF (B-06).

**Standard practice.** As for C-08.

**Strongest reading.** V50% is about 0.14 V lower without BCP than in the reference; the order relative to the no-SAM stack is not established. No conclusion in the abstract or p. 7 rests on that order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 2b
- **Would settle it:** An independent V_IF estimate for the no-SAM and no-BCP stacks.
- **Summary:** Lower than reference, but the ordering against no-SAM is not established.

### C-10: Removing both layers lowers V_IF strongly

**Claim (verbatim).** "and drops remarkably when both interfacial layers are omitted" (p. 5)

**Internal evidence.** 337 ± 39 mV (n = 6) against 836 ± 72 mV: a 0.50 V drop, far larger than device scatter and the simulated estimator error. The σ_app curves here are weak and noisy with several peaks (Fig. S4d), so the value itself is less certain than the scatter suggests, but the J_initial upturn is visibly at much lower voltage.

**Literature.** Consistent in direction with work-function arguments [C-008].

**Alternatives.** A degraded or shunted stack could also move the knee; the four-fold lower J_initial is not discussed. This affects interpretation, not the observation.

**Standard practice.** Adequate for the direction and approximate size.

**Strongest reading.** The knee moves down by roughly half a volt when both layers are omitted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S4d
- **Summary:** Drop of about 0.5 V, well beyond scatter.

### C-11: Drop indicates lower built-in voltage

**Claim (verbatim).** "indicating a strongly reduced 𝑉BI ." (p. 5)

**Internal evidence.** The paper's own simulations show V_IF depends on the band offset at fixed V_BI (0.98 to 0.66 V, Fig. 2b) and hardly on V_BI above about 1.1 V (0.95 to 0.96 V, Fig. 2c). V_BI was not measured. A 0.5 V drop exceeds the offset-only range simulated (0.32 V), and below V_BI = 1.0 V the simulated V_IF follows V_BI closely (0.80 V at 0.8 V, Fig. 2c), so a lower V_BI is plausible.

**Literature.** [18] relates the potential drop to transport-layer Fermi levels [C-008].

**Alternatives.** Changed offsets, interface dipoles or a damaged contact can lower V_IF without a matching change in V_BI.

**Standard practice.** A V_BI measurement, or a fit of V_BI and offsets to the data.

**Strongest reading.** V_IF falls strongly; a lower V_BI is a likely contributor of unmeasured size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c
- **Would settle it:** Independent V_BI or work-function measurement for the four stacks.
- **Summary:** V_IF mixes offsets and V_BI, so the V_BI change is not quantified.

### C-12: Bare contacts have little work-function difference

**Claim (verbatim).** "This suggests that the unmodified metal contacts alone provide only a small WF difference, while the interfacial surface modifiers play a key role in establishing more favourable contact energetics" (p. 5)

**Internal evidence.** The no-SAM, no-BCP stack keeps C60 on the Cu side, so it is ITO/PSK/C60/Cu rather than bare metal contacts to a perovskite. No work function was measured. The second half of the sentence (modifiers matter) is carried by C-10.

**Literature.** [18] states that ITO and Ag work functions differ by about 0.2 eV [C-008], consistent in direction with a small difference, though the top metal here is Cu.

**Alternatives.** Interface states, Cu penetration into C60 without BCP, or a changed perovskite film without co-deposited SAM could all lower V_IF.

**Standard practice.** Kelvin probe or UPS on the contacts.

**Strongest reading.** The modifiers together raise the V_IF knee; the work-function difference of the electrodes is not determined. The sentence is hedged ('suggests') and not used in the abstract or p. 7; the V_BI inference there is charged to C-11 and E-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 12; C-008
- **Would settle it:** Work-function measurements of ITO and Cu as used.
- **Summary:** Modifiers matter for the knee; electrode work functions were not measured.

### C-13: Potential drop can exceed electrode difference

**Check.** Angus et al. report a drop of 0.6-1 V across the perovskite, above an electrode work-function difference of about 0.2 eV, and ascribe it to the Fermi levels of the adjacent transport layers [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The source states this for its device series.

### C-14: Explains both n-i-p and p-i-n on ITO

**Claim (verbatim).** "The small 𝑉BI provided by the bare metal contacts may also explain why efficient PSCs can be fabricated in both n-i-p and p-i-n architectures with the same electrode ordering on ITO glass substrates." (p. 5)

**Internal evidence.** No n-i-p device was made and no V_BI or work function was measured; the statement rests on C-11 and C-12.

**Literature.** [18] supports that transport layers, not electrodes, set the built-in potential in its devices [C-008].

**Alternatives.** Not applicable.

**Standard practice.** A speculation of this kind is normally labelled as outlook.

**Strongest reading.** A reasonable hypothesis, not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Electrode work functions and matched n-i-p and p-i-n devices.
- **Summary:** A hedged explanation with no test in this paper.

## Group C summary

- Verdicts: 5 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-05, C-07, C-08, C-09, C-10, C-11, C-12
- Registry changes made in this phase: none
