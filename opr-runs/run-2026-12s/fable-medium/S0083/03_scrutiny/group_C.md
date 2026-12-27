# Group C: Tests of the transport mechanism

### C-01: Schottky devices show prolonged traces

**Claim (verbatim).** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]." (Results, p. 6)

**Internal evidence.** Fig. 2b shows one WSe2/Au trace that stays between 0.82 and 1.0 of its peak from 10 ps to the end of the 350 ps window. A prolonged response is therefore shown for one device. The window does not reach a nanosecond, so the tail's duration is not measured. That this device has a Schottky barrier, and the MoS2/Au device does not, is not shown (A-01). The WSe2/Au device is absent from the Methods.

**Literature.** [10] was not opened.

**Alternatives.** The two devices differ in semiconductor as well as in the contact; WSe2 and MoS2 differ in carrier lifetime and doping, so a slower response may be a property of the material.

**Standard practice.** P-6: a control should change one thing. The same semiconductor with a different contact metal would do so.

**Strongest reading.** One WSe2/Au device gives a photocurrent that does not decay within 350 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Methods (no WSe2 device described)
- **Would settle it:** a MoS2 device with a known Schottky contact, measured over a window of several nanoseconds.
- **Summary:** One WSe2/Au trace is flat to 350 ps; nanosecond duration, the barrier, and its cause are not shown.

### C-02: Ohmic devices decay as a clean single exponential

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)" (Results, p. 6)

**Internal evidence.** In Fig. 2b the MoS2/Au trace falls to 0.12 ± 0.02 by about 170 ps and then stays between 0.10 and 0.13 to 350 ps. Its level before the pulse is 0.04 to 0.13, so part of this may be an offset. Fig. 2c separates the two: there the 0 µm trace starts from zero before the pulse and stays at 20 to 30 pA, about 10% of its 235 pA peak, from 200 to 400 ps. The MoSe2/Ag trace of Fig. 1b has a tail of 0.10 to 0.18 after its fast decay. So the decay is dominated by one exponential, with a slower component of about 10% that the text says is absent.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-17: text should match figure.

**Strongest reading.** The Ohmic-labelled devices show a dominant fast exponential decay plus a slow component of roughly 10% of the peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 2c (0 µm trace, 200 to 400 ps); Fig. 1b
- **Would settle it:** fits with and without a slow term, with residuals.
- **Summary:** A fast exponential dominates, but Figs. 2b and 2c show a slow level near 10% of the peak persisting beyond 350 ps.

### C-03: Absence of a barrier verifies decoupling from drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]." (Results, p. 6)

**Internal evidence.** The argument compares two traces in Fig. 2b. It needs (a) the MoS2/Au contact to have no barrier, which is not shown (A-01, A-02), and (b) the difference between the traces to come from the contact, while the devices also differ in semiconductor (C-01). The MoS2/Au device also carries a slow component (C-02).

**Literature.** [16] was not opened; it is a review of contacts and cannot verify a property of these devices.

**Alternatives.** A built-in field at the MoS2/Au contact with a short carrier lifetime would also give a fast pulse; nothing shown separates the two.

**Standard practice.** P-6, P-7.

**Strongest reading.** The MoS2/Au device responds much faster than the WSe2/Au device. The cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Results p. 6
- **Would settle it:** MoS2 devices that differ only in contact, each with current-voltage curves.
- **Summary:** The comparison confounds contact type with semiconductor, and the absence of a barrier in the MoS2 device is not measured.

### C-04: Peak photocurrent falls exponentially into the channel

**Claim (verbatim).** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel" (Results, p. 6)

**Internal evidence.** Fig. 2d, MoS2 side, read to ± 5 pA: 235 (0 µm), 225 (+1), 162 (+2), 34 (+3), 12 (+4), 12 (+5), −6 (+6). The current decreases, but not by a constant factor per micrometre: the ratios of successive points are 0.96, 0.72, 0.21, 0.35, 1.0. A flat top followed by a steep fall is not exponential, and six points cannot distinguish forms. Two further observations. First, Fig. 2d shows comparable currents with the pump on the Au electrode (200 at −1 µm, 180 at −2, 98 at −4), which the text does not mention. Second, the 4 µm trace in Fig. 2c peaks at 85 ± 5 pA, while Fig. 2d gives 12 ± 5 pA at +4 µm; the two panels disagree by a factor of about seven at that position (P-15). The text states a scan range of ±4 µm; the panels show ±5 and ±6 µm. The spot size is not given (P-24).

**Literature.** None needed.

**Alternatives.** The profile may be the beam profile convolved with the contact edge; this cannot be judged without the spot size.

**Standard practice.** P-24.

**Strongest reading.** The peak photocurrent is largest near the contact edge and falls to near zero within about 3 to 4 µm on the MoS2 side and 6 µm on the Au side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 2c (4 µm trace)
- **Would settle it:** the spot size, a finer scan, and a correction of the Fig. 2c and 2d disagreement at +4 µm.
- **Summary:** The current falls away from the edge but not exponentially; Figs. 2c and 2d disagree at +4 µm (85 against 12 pA).

### C-05: Lifetime constant across the position scan

**Claim (verbatim).** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile (Fig. 2d)" (Results, p. 6)

**Internal evidence.** The inset of Fig. 2c (the text cites Fig. 2d) shows eleven lifetimes from −5 to +5 µm, read as 38 to 50 ps (± 2 ps), with a dashed line labelled 44.6 ps. The spread is about ± 13% around the line, with the lowest value at the junction. The five traces in Fig. 2c have similar shapes and peak at the same delay. No error bars are given, and at +4 and +5 µm the peak current in Fig. 2d is about 12 pA, close to the noise visible in Fig. 2c, so those two lifetimes must carry large uncertainties (P-3, P-21); the trace-level disagreement at +4 µm is noted under C-04. "Virtually constant" is a fair description of a ± 13% spread with no trend across the junction.

**Literature.** None needed.

**Alternatives.** If the spot or its wings always overlap the contact edge, every position measures the same region and the lifetime is constant trivially; that concerns the interpretation (C-06, D-02), not this observation.

**Standard practice.** Error bars on the inset (P-3); a caveat.

**Strongest reading.** As written, within about ± 13%, for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c and inset
- **Summary:** Eleven fitted lifetimes between 38 and 50 ps show no trend with position; no error bars, one device.

### C-06: Position independence excludes channel transit

**Check.** If the decay were set by carriers crossing from the excitation point to the contact, both the delay of the peak and the decay time would grow with distance. In Fig. 2c the traces at −4 to +4 µm peak at the same delay (10 to 15 ps) and have the same shape, and the fitted lifetimes show no trend (C-05). The inference as worded follows. It has a consequence the paper does not draw: the same data show that no transport over the scanned distance, of any kind, sets the timing (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Traces at all positions peak at the same delay and decay alike, so the decay is not set by transit from the excitation point.

### C-07: Slow component linear in bias and reversing sign

**Check.** Fig. 3f shows the slow-component amplitude linear in bias from −520 pA at −1 V to +450 pA at +1 V, passing near zero at 0 V; Figs. 3a to 3d show its sign reversing between +0.3 V and −0.3 V. This is the behaviour of a photoconductive current. One inconsistency to note: Fig. 3f gives about ±150 pA at ±0.3 V, while the slow component drawn in Figs. 3a and 3c reaches +88 and −82 pA; the paper does not say whether Fig. 3f plots a fit prefactor or a peak value (P-26).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3f is linear through zero over ±1 V and Figs. 3a to 3d show the sign reversal.

### C-08: Fast component polarity and amplitude independent of bias

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, … remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)" (Results, p. 6)

**Internal evidence.** Fig. 3e plots 21 values labelled Ifast, on an axis labelled "PTE Current (pA)", between 150 and 168 pA over −1 V to +1 V, all positive. The fast component is positive in both Fig. 3a (+0.3 V) and Fig. 3c (−0.3 V). The points in Fig. 3e are not random about the flat line: the mean is about 154 pA for negative bias and about 165 pA for positive bias, a step of about 7%. Against a slow component that changes by 970 pA over the same range, a 7% variation is small, and "virtually unchanged" describes it. One internal disagreement: the fast component drawn in Fig. 3c peaks at 127 ± 3 pA and that in Fig. 3a at 160 ± 3 pA, while Fig. 3e gives about 160 and 164 pA at those biases. The fit at −0.3 V also describes the data poorly (C-10). The amplitude is therefore established to perhaps ± 20%, not to the ± 5% that Fig. 3e suggests.

**Literature.** None needed.

**Alternatives.** Cross-talk between the two fitted components could hide or create a bias dependence of this size (C-10). A current of fixed sign and roughly fixed size under bias is expected for any contact-localised photocurrent, thermoelectric or built-in-field; that concerns D-01.

**Standard practice.** P-26: uncertainties from the fits on Fig. 3e.

**Strongest reading.** The fast component keeps its sign, and its amplitude changes by less than about 20%, for bias between −1 V and +1 V in one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. 3a, 3c
- **Summary:** Fig. 3e shows a positive fast amplitude of 150 to 168 pA over ±1 V; the fit at −0.3 V suggests a wider uncertainty.

### C-09: Fast component lifetime independent of bias

**Claim (verbatim).** "its polarity, … and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)" (Results, p. 6)

**Internal evidence.** The caption of Fig. 3e reads "Extracted response time of the fast component (Ifast) as a function of the applied bias voltage", but the panel's ordinate is "PTE Current (pA)" with values of 150 to 168. No panel plots a lifetime against bias (P-17). The only information on the fast lifetime under bias is the pair of fitted components drawn in Figs. 3a and 3c, and they differ. Read from the crops: at +0.3 V the fast component is 160 pA at its peak (18 ps), 90 ± 5 pA at 50 ps and 25 ± 4 pA at 100 ps, a decay constant of 50 ps / ln(90/25) = 39 ps. At −0.3 V it is 127 pA at its peak (13 ps), 38 ± 4 pA at 50 ps and 3 ± 3 pA at 100 ps, a decay constant of about 50 ps / ln(38/3) = 20 ps, and no more than 28 ps if the 100 ps value is taken at its upper limit of 6 pA. The two drawn components differ in decay time by a factor of 1.4 to 2.

**Literature.** None needed.

**Alternatives.** The difference may come from the decomposition (C-10); the lifetime under bias is then undetermined.

**Standard practice.** P-17, P-26.

**Strongest reading.** The polarity is unchanged (C-08). The lifetime under bias is not shown, and the two fits displayed give different values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e and its caption; Fig. 3a and 3c (fast components)
- **Would settle it:** the fitted fast lifetime with its uncertainty at every bias, plotted on a lifetime axis.
- **Summary:** No panel shows lifetime against bias (Fig. 3e's axis is current), and the fast components drawn at ±0.3 V decay at about 39 and 20 ps.

### C-10: Two-component decomposition of the biased transients

**Claim (verbatim).** "Bi-exponential fitting deconvolves the transient current into distinct fast (Ifast) and slow (Islow) channels (Fig. 3b)." (Results, p. 6)

**Internal evidence.** Figs. 3a to 3d show data, an overall fit and two components. The fit function is not given; each drawn component has a rise as well as a decay, so the model has at least six parameters, none of which is reported with an uncertainty (P-8, P-26). The fit quality is uneven. At +0.3 V the fit peaks at 222 pA against 210 pA in the data, and the data lie 15 to 20 pA above the fit from 60 to 170 ps. At −0.3 V the data peak at 88 pA and cross zero at 27 ± 2 ps, while the fit crosses at 36 ± 2 ps and lies 20 to 40 pA above the data between 15 and 30 ps. These residuals are as large as the differences the paper draws from the components (C-08, C-09).

**Literature.** None needed.

**Alternatives.** A different split between components, or a fast component that changes with bias, would fit as well or better.

**Standard practice.** P-10: show that the conclusions survive reasonable changes to the model.

**Strongest reading.** The biased transients contain a fast positive part and a slow part that follows the bias. The quantitative split is not well determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c
- **Would settle it:** the fit function, parameters with uncertainties, and residuals for every bias.
- **Summary:** Two components are visible, but the fit function is unstated and the fits miss the data by up to 40 pA at −0.3 V.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-08, C-09 (D-01, D-02)
- Registry changes made in this phase: the bias-immunity sentence was registered as two claims, C-08 (polarity and amplitude) and C-09 (lifetime), because the evidence for the two parts differs
