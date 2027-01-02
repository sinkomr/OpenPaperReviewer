# Phase 3, Group B: Measurements and comparison with the model

### B-01: experimental suppression of crosstalk

**Claim (verbatim).** "We experimentally demonstrate suppression of crosstalk" (Abstract)

**Internal evidence.** Fig. 3(b): XY1 cross-Rabi rate falls from about 4.1 MHz to a minimum of about 1.5 MHz (factor 2.7, about 8 dB; Fig. 4 from about −14 to −22 dB). Fig. 3(d): XY2 falls from about 3.6 to 0.29 MHz (factor 12, about 25 dB relative to the low-frequency value; Fig. 4 from about −15 to −40 dB). Source settings are fixed between self and cross measurements (App. A). Fig. 16(c, g) shows the slowed oscillations in raw populations. No error bars (P-3); one device, one cooldown stated (P-8).

**Literature.** Not needed for the observation.

**Alternatives.** Loss of drive power or a resonance shift at the bias point: the self-Rabi rate on the same coupler bias varies smoothly (Fig. 3a, c), and qubits are driven at their measured frequency. Interference with a path outside the model changes the explanation, not the observation.

**Standard practice.** The self-Rabi rate serves as the control where no dip is expected (P-5). The effect is many times the point scatter.

**Strongest reading.** As written, for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear minima in both directions, far larger than the scatter, with self-Rabi rates smooth.

### B-02: not from effective-coupling cancellation alone

**Claim (verbatim).** "the observed suppression of the cross-Rabi frequency cannot be attributed to the cancellation of the effective qubit-qubit coupling alone." (Sec. III)

**Internal evidence.** Jeff = 0 is at 3.665 GHz (A-05); the measured minima are near 3.91 (XY1) and 4.02 GHz (XY2), 0.24 to 0.36 GHz higher, with point spacing about 0.1 GHz near the dips.

**Literature.** Coupling-mediated cross-driving is known [C-006]; it is included in the model.

**Alternatives.** An error in Jeff(ωc) from the Schrieffer-Wolff form or from the coupling scaling. Independent ZZ and spectroscopy data fix the couplings (Figs. 12-14), and a two-direction split of 0.11 GHz between XY1 and XY2 minima cannot come from one value of Jeff.

**Standard practice.** An independent estimate of the cancellation point is given (P-6). No uncertainty on 3.665 GHz.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two dips differ from each other and from the Jeff = 0 frequency.

### B-03: interference between other coupling paths

**Claim (verbatim).** "but also is a result of interference between other coupling paths." (Abstract)

**Internal evidence.** A model with several drive amplitudes reproduces the XY2 dip; a target-only model does not (Fig. 10). The data fix two ratios of effective amplitudes per line, not which physical capacitance produces them (C-01, C-04). XY1's measured dip is shallower than the model null (B-06), so something else contributes there.

**Literature.** Cross-driving through coupling and stray paths is established [C-001, C-006].

**Alternatives.** Parasitic routes outside the circuit (package modes, chip-level coupling) [C-002, C-003] can also interfere with the Jeff route; nothing excludes them. A frequency-independent complex term added to XY1 brings its cross residual from 0.42 to 0.012 (checks/ section 5).

**Standard practice.** A device with a changed capacitance, or a drive-capacitance simulation (electromagnetic extraction) agreeing with the fit, would separate paths (P-6, P-12).

**Strongest reading.** As written. The claim names no particular path: with Jeff not zero at the minima (B-02) and a target-only drive unable to produce them (Fig. 10, C-03), a further amplitude must oppose the coupling-mediated one, and every fit that reproduces the data, including those without a direct coupler capacitance, does so by such interference. Which physical paths supply the amplitude is not determined; that is rated under C-01, C-04 and D-02. The attribution rests on the circuit model; package paths [C-002, C-003] would also be "other coupling paths".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Figs. 3, 10; checks/
- **Summary:** Interference beyond the coupling-mediated route is required by the data; the physical paths are not identified (see C-01).

### B-04: agreement with the measured Rabi frequencies

**Claim (verbatim).** "Including both the parasitic drive-to-coupler and drive-to-victim capacitances yields excellent agreement with the measured self- and cross-Rabi frequencies, except for the data in Fig. 3(b)" (Sec. III)

**Internal evidence.** XY2: the Table I parameters fit the digitised data well (rms log residual 0.04 self, 0.09 cross; checks/ section 1). XY1: self 0.04, cross 0.54, concentrated near the dip, and the model is about 9 % high at low coupler frequency. The deposited plotting code (notebook cell 54) multiplies the Q2 curves by 0.96 (S_Q2_XY1 = 1.911*0.96, S_Q2_XY2 = 0.96), which the paper does not mention [C-007] (P-7).

**Alternatives.** Weighting and hand-chosen data slices in the fit [C-007] may account for offsets.

**Standard practice.** Residuals, and every applied scale factor, should be shown.

**Strongest reading.** Good agreement for XY2; qualitative to about 10 % for XY1 away from the dip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-007
- **Would settle it:** plotted curves generated from Table I alone, with residuals.
- **Summary:** XY2 agrees well; XY1 is offset and the plotted curves carry an unreported 0.96 factor.

### B-05: the factor k and cryostat attenuation

**Claim (verbatim).** "we additionally introduce an amplitude scaling factor, k, to account for variations in attenuation in the cryostat wiring" (Sec. III)

**Internal evidence.** App. A: for each qubit the same source settings are used for self and cross, only the line changes. The line attenuation ratio then enters as kXY1 = V_B/V_A and kXY2 = V_A/V_B, fixed by the recorded source settings, up to frequency ripple over 94 MHz. Table I gives 1.911 and 0.420; their product is 0.80 (−1.9 dB) instead of 1. The settings are not reported; k is fitted (P-4, P-13). Without k the model is off by factors of about 1.9 and 0.42.

**Literature.** Published crosstalk work accounts for the frequency-dependent line transmission explicitly [C-002].

**Alternatives.** k may be absorbing paths missing from the model.

**Standard practice.** Report the source amplitudes that give 20 MHz on each line, and compare them with k.

**Strongest reading.** k is a free normalisation that may include attenuation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A, Table I
- **Would settle it:** the calibrated source amplitudes and a transmission measurement of both lines.
- **Summary:** No measurement shows k is attenuation; the two values do not multiply to one.

### B-06: frequency dependence quantitatively captured

**Claim (verbatim).** "This agreement demonstrates that the frequency dependence of the crosstalk, including its pronounced suppression, can be quantitatively captured by the additional drive pathways included in our model." (Sec. III)

**Internal evidence.** Fig. 4: Λ2,1 follows the model through its dip. Λ1,2 bottoms near −22 dB where the model goes to a null; the caption and the following sentence say so.

**Alternatives.** A missing coupler-independent amplitude (B-07).

**Standard practice.** Quantitative capture needs residuals within uncertainty in both directions (P-9).

**Strongest reading.** Quantitative for XY2; for XY1 only away from the dip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3(b), 4
- **Would settle it:** a model including the missing contribution that fits the XY1 dip.
- **Summary:** True for XY2 only; the stated XY1 exception is dropped from the conclusion.

### B-07: origin of the XY1 discrepancy

**Claim (verbatim).** "The observed discrepancy in Λ1,2 likely arises from additional microwave-crosstalk contributions not included in the present circuit model." (Sec. III)

**Check.** Worded as "likely". Adding a coupler-independent term in quadrature (90 degrees), about 1.5 MHz in size, to the XY1 cross amplitude reduces the rms log residual from 0.42 to 0.011 (checks/ sections 5, 9). A real part trades off against the capacitances and is not determined. This supports the hypothesis without identifying the source (P-6). A decohering or incoherent floor is not excluded by this fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged explanation that a one-term extension of the model bears out.

### B-08: measured against simulated Rabi oscillations

**Claim (verbatim).** "Overall, the simulated and measured Rabi oscillations show excellent agreement." (App. L)

**Internal evidence.** Fig. 16 patterns match by eye. For XY1 to Q2 the numerics of Fig. 15(a) give about 4.85 MHz at 0.6 GHz against about 4.06 MHz measured (about 19 % high). The dip difference is stated.

**Alternatives.** Visual comparison of normalised maps hides rate differences.

**Standard practice.** Overlay extracted rates (P-11).

**Strongest reading.** Qualitative agreement, with rates differing by up to about 20 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 15(a), 16
- **Would settle it:** measured, analytic and numerical rates on one axis.
- **Summary:** Maps look alike; XY1 rates differ by about 19 % at one point.

### B-09: Fig. 4 labels

**Claim (verbatim).** "The quantities Λ2,1 and Λ1,2 correspond to crosstalk from XY1 to Q2 and from XY2 to Q1 , respectively." (Fig. 4 caption)

**Check.** By Eqs. 20-21 and Fig. 3, Λ1,2 is XY1 to Q2 (blue: about 4 MHz over 20 MHz, −14 dB, matching Fig. 3b). The caption has the two swapped.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. 20, 21, Figs. 3, 4
- **Would settle it:** correcting the caption.
- **Summary:** The caption's two labels are exchanged relative to Eq. 20 and Fig. 3.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
