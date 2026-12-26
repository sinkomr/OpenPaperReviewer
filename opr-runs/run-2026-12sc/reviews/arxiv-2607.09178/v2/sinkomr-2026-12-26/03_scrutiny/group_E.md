# Group E: Headline statements and conclusions

### E-01: positive feedback enhances responsivity

**Claim (verbatim).** "With the tone placed below the resonance frequency, the nonlinear frequency shift results in a positive feedback effect that can significantly enhance the responsivity of the detector, to both optical and microwave power." (Abstract)

**Internal evidence.** Derivation (Eqs. 14-18), calculation (Fig. 4), measured power sweeps that steepen (Fig. 3, microwave power) and LED data (Fig. 8, optical).

**Literature.** Established by Swenson et al., who measured augmented optical response for negative detuning [C-001].

**Alternatives.** Heating feedback [C-003] can add to it; it does not remove the effect.

**Standard practice.** Met for this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8; Eqs. 14-18; C-001
- **Summary:** Shown by model and data, and established earlier.

### E-02: order-of-magnitude enhancement

**Claim (verbatim).** "We report an order of magnitude enhancement in optical response by tuning the readout power and frequency to close to the resonator's bifurcation point." (Abstract)

**Internal evidence.** Two views. Fig. 8: the 37 Hz LED line rises from about 2.4e-16 to 6e-14 /Hz, a factor of about 16 in amplitude, between Qr xr = -0.20 and -0.51 on one detector; 37 Hz lies below the fitted knees. Fig. 7: about 16 for a mean over five detectors (C-02). The reference in Fig. 8 is itself mildly driven (model gain 1.6), so the gain over an undriven state would be larger. How S21 was converted to x is not stated; the response of the LED line relative to the floor does not depend on it, but the absolute ratio does. A driven-sweep calibration would tend to divide the gain out rather than add it, so it is unlikely to create the effect.

**Literature.** Within what a Kerr resonator near its fold allows [C-005].

**Alternatives.** LED drive changing between spectra (the three are described as differing in readout state only); calibration error. Neither is likely to give a factor above 10 together with the matching slowing.

**Standard practice.** Calibration description and repeat on more detectors would strengthen it (P-5, P-12).

**Strongest reading.** As written, "order of magnitude".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Fig. 8
- **Summary:** Two data sets show a gain above ten, though the calibration is not described.

### E-03: bandwidth decreases

**Claim (verbatim).** "A corresponding decrease in the bandwidth of the resonator is observed under these conditions." (Abstract)

**Internal evidence.** Fig. 8 knees move from about 2 kHz to about 100 Hz; Fig. 7 measured panel shows the same trend.

**Literature.** Expected critical slowing [C-005].

**Alternatives.** Longer quasiparticle lifetime at high drive [C-007]; it would not reproduce the parallel gain so directly.

**Standard practice.** A pulse or modulation-frequency measurement would be a direct test (P-12).

**Strongest reading.** As written; the factor is less certain than the direction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8
- **Summary:** Roll-off moves down by more than an order of magnitude in the spectra.

### E-04: easily selected, with a map of states

**Claim (verbatim).** "We show that the strength of the feedback effect can be easily selected by adjusting the excitation, and provide a map of possible operational states." (Abstract)

**Internal evidence.** The map is provided (Figs. 6, 7; measured for five detectors on a coarse grid), and Figs. 3 and 8 show that x0 and Pg set the state. The claim is about choosing the state with the tone settings, and that is shown. Robustness at high gain is a separate matter: from the paper's equations, at fixed Qr x = -0.4 a gain of 16 needs L = 0.94, and a 1 % change in the stored-energy shift changes the gain by about 15 %. No drift or load-step measurement is given. The paper states the limit: stability margin is traded for gain (Sec. IV), and the quoted largest value keeps only cells where "at least 80%" of the five detectors were stable (Fig. 7 caption).

**Literature.** High-gain operation near the fold narrows the usable range in Kerr amplifiers [C-005]; tone-amplitude feedback to hold an operating point has been demonstrated as a separate technique [C-009].

**Alternatives.** Not applicable.

**Standard practice.** Stability against load and time, and yield at each gain (P-21), would be needed for a claim of robust operation, which the paper does not make.

**Strongest reading.** As written, for laboratory selection; robustness under changing conditions is not claimed or tested.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6-8; Fig. 7 caption; Sec. IV; C-005
- **Summary:** States are selected by tone settings and mapped; robustness at high gain is untested, and the paper states the stability cost.

### E-05: could improve sensitivity

**Claim (verbatim).** "Operation of MKIDs in this mode could be used to improve sensitivity when non-intrinsic noise sources are significant." (Abstract)

**Internal evidence.** Feedback raises the response to the detector input while additive noise after the resonator is not fed back, so an amplifier-limited system gains. Fig. 8 shows the response and the floor behaviour. No noise-equivalent power is measured, and the bandwidth and stability cost is stated. The wording "could" matches this.

**Literature.** Swenson et al. measured about a 10-fold better NEP above bifurcation than below, from several mechanisms including higher power [C-001].

**Alternatives.** Not applicable.

**Standard practice.** An NEP against frequency for conventional and feedback bias would be needed for a stronger claim; it is not needed for "could".

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 8; C-001
- **Summary:** A hedged statement that follows from the physics shown.

### E-06: spectra verify the calculation

**Claim (verbatim).** "The resonator's frequency noise spectrum provides a steady-state manifestation of this trade-off, which we use for laboratory verification of our calculation." (Sec. IV)

**Internal evidence.** Fig. 8 shows the trade-off qualitatively. No calculated level or time constant is plotted or quoted against it; the dashed lines are fits, not predictions. Fig. 7 puts model and measurement in separate panels without residuals. The review's own estimate (D-01) finds the middle state's gain ratio agrees (5.0 predicted, 5.2 fitted), so such a test is possible.

**Literature.** Swenson et al. give measured-against-calculated maps with fractional errors, an example of the comparison meant [C-001].

**Alternatives.** Any mechanism giving gain with slowing would match qualitatively.

**Standard practice.** Predicted curves on the data (P-13, P-16).

**Strongest reading.** The spectra agree qualitatively with the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8; Sec. IV
- **Would settle it:** Model spectra from measured f0, Qr, K and tone settings overlaid on Fig. 8.
- **Summary:** Agreement is qualitative; no prediction is compared numerically.

### E-07: earlier improvements beyond bifurcation

**Check.** No reference stands at the sentence; Swenson et al., cited elsewhere, report about a 10-fold NEP improvement in this regime [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** True; the citation belongs at the sentence.

### E-08: tone power saturates TLS noise

**Check.** Gao et al. find phase noise scaling as P^-1/2 and attribute it to TLS saturation [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source says what it is cited for.

## Group E summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
