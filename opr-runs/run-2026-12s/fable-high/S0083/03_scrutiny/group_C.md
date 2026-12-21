# Group C: Schottky comparison, position scan and bias dependence

### C-01: Schottky-type devices show nanosecond tails

**Claim (verbatim).** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]." (Results, p. 6)

**Internal evidence.** Fig. 2b shows one WSe2/Au trace. Digitized, it reaches 0.88 of its maximum by 10 ps and stays between 0.82 and 0.99 out to 345 ps. Its mean falls from 0.93 (20 to 100 ps) to 0.84 (250 to 345 ps), which extrapolates to a decay time of roughly 2.5 ns, so a tail of nanosecond order is consistent with what is plotted, though the window ends at 350 ps. That the device is Schottky-type, and that the tail comes from traps, is not shown: there is no current-voltage curve, and the WSe2 device is absent from the Methods.

**Literature.** [C-019] (the paper's [10]) is a scanning-photocurrent study under steady illumination of multilayer MoS2; its abstract reports which mechanism dominates in which gate regime and contains no time-resolved trace, so it does not document nanosecond tails.

**Alternatives.** A long tail may reflect a long carrier lifetime in that WSe2 flake, whatever its contacts.

**Standard practice.** A comparison device needs the same characterization as the main one (P-6, P-15).

**Strongest reading.** One WSe2/Au device shows a step-like zero-bias response that persists beyond 350 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; p. 6; C-019
- **Would settle it:** the current-voltage curves of the WSe2/Au device and a trace extending to several nanoseconds.
- **Summary:** One WSe2/Au trace persists beyond 350 ps, but its Schottky character and the trap origin of the tail are not shown, and [10] contains no transient data.

### C-02: Ohmic devices decay as a clean single exponential with no slow tail

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails" (Results, p. 6)

**Internal evidence.** Fig. 2b, MoS2/Au trace. A single exponential plus a constant describes it well (τ = 54 ± 5 ps, residual about 0.02 of the peak). The constant is 0.117 ± 0.006 of the peak from 200 to 345 ps and does not decay within the window; the 0 µm trace of Fig. 2c shows the same level in absolute units, about 25 pA of 235 pA. The level before the pulse is the same (mean 0.12), so the constant is either an offset of the measurement or a response that outlasts the 12.5 ns between pulses. The paper does not mention it. "Devices" is plural; one trace is shown.

**Literature.** In the same kind of measurement on MoS2, a constant offset was observed and assigned to a slow thermal response lasting about as long as the pulse period [C-003].

**Alternatives.** Covered above: offset or very slow component.

**Standard practice.** The baseline identified and assigned (P-25).

**Strongest reading.** The MoS2/Au trace is a single exponential on a constant level of about 0.12 of the peak whose origin is not stated; no component with a lifetime between about 0.1 and 1 ns is visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 2c; C-003
- **Would settle it:** the trace with the pump blocked and with the pump on the bare substrate, to separate an instrumental offset from a slow photoresponse.
- **Summary:** The decay is single-exponential only above a constant level of about 0.12 of the peak that is present before and after the pulse and is not explained.

### C-03: Absence of a barrier verifies decoupling from field-driven drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]." (Results, p. 6)

**Internal evidence.** The argument compares two traces in Fig. 2b and attributes their difference to the contact type. The premise is not established (A-04): no measurement shows that the MoS2/Au contact has no barrier or that the WSe2/Au contact has one. The comparison changes the semiconductor as well as the contact, so carrier lifetime, doping type and band gap differ too; a MoS2 device with a deliberately Schottky contact, or a WSe2 device with an Ohmic one, is not shown. The two traces rise equally fast (both reach about 0.8 to 0.9 within 10 ps), so the field-driven device is no slower to respond; the traces differ only in how long the signal lasts.

**Literature.** [C-024] (the paper's [16]) is a review of contacts to two-dimensional semiconductors, read here at abstract level only; the abstract says that device performance "is significantly affected by the electrical contacts" and does not address this inference. Deposited Au on MoS2 is described as a pinned Schottky junction in [C-011].

**Alternatives.** (1) The MoS2/Au contact has a barrier and the fast pulse is a field-driven current that ends when carriers near the contact recombine or are trapped. (2) The WSe2 flake simply has a longer carrier lifetime. Neither is excluded.

**Standard practice.** A control that differs from the test in one respect only, with both contacts characterized (P-6, P-27). The claim needs this.

**Strongest reading.** A MoS2/Au device and a WSe2/Au device give zero-bias transients of very different duration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Fig. 2a-b; p. 6; C-011; C-024
- **Would settle it:** the same semiconductor with two contact types whose barrier heights are measured, on flakes of the same thickness.
- **Summary:** The comparison changes material and contact together, neither contact is characterized, and both devices rise equally fast, so the inference about drift does not follow.

### C-04: Peak photocurrent decreases exponentially into the channel

**Claim (verbatim).** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel" (Results, p. 6)

**Internal evidence.** Fig. 2d, MoS2 side, digitized: 235, 224, 162, 34, 12.5, 13 and -5 pA at 0 to 6 µm (±2 to 3 pA). The ratios of successive points are 0.95, 0.72, 0.21, 0.37 and 1.04; an exponential has a constant ratio. The profile is a plateau followed by a drop between 2 and 3 µm. The two panels also disagree at one position: the +4 µm trace in Fig. 2c peaks at about 82 ± 5 pA, while Fig. 2d has 12.5 ± 2 pA at +4 µm; at -4 µm they give 131 and 98 pA. At 0 and ±2 µm they agree within 5%. The text gives the scan as "±4 μm"; Fig. 2d extends to ±6 µm.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Text that matches the figure, and panels that agree with each other (P-15, P-17).

**Strongest reading.** The peak photocurrent falls by more than a factor of ten within about 4 µm of the junction on the MoS2 side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 2d; p. 6
- **Would settle it:** the peak values and their uncertainties tabulated for every position, with a stated spot size.
- **Summary:** The signal falls with distance, but as a plateau and a drop, not exponentially, and Figs. 2c and 2d differ sixfold at +4 µm.

### C-05: Lifetime constant at about 44.6 ps across the scan

**Claim (verbatim).** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile" (Results, p. 6; Abstract: "position-independent")

**Internal evidence.** The inset of Fig. 2c gives eleven lifetimes from -5 to +5 µm: 50, 48, 44, 42, 44, 38, 42, 42, 44, 44, 46 ps (±2 ps reading). Their mean is 44.0 ps, their standard deviation 3.2 ps and their range 38 to 50 ps. No error bars are given (P-3), and at +4 and +5 µm the peak signal is only about 13 pA (Fig. 2d). As plotted, the lifetimes vary by ±14% while the amplitude varies by a factor of twenty, so the inset supports a decay time that changes little with position.

Two things weaken it. First, the traces in the main panel do not obviously share one time constant: a single exponential plus constant fitted to the digitized traces gives about 68, 62, 55, 55 and 41 ps at -4, -2, 0, +2 and +4 µm. The traces overlap, so this reading carries about ±10 ps, but the trend is monotonic and the 0 µm value disagrees with the inset's 38 ps (see B-02). Second, the +4 µm trace does not match Fig. 2d (C-04).

**Literature.** Not needed for the observation.

**Alternatives.** Whether a constant decay time across positions carries the meaning given to it is judged under C-06.

**Standard practice.** Error bars from the fits, the fits shown, the spot size stated (P-3, P-20, P-28). The mechanism rests on "virtually constant", so the claim needs the error bars.

**Strongest reading.** At eleven positions over ±5 µm the fitted decay times lie between 38 and 50 ps, without uncertainties, while the amplitude changes twentyfold. The response as a whole is strongly position-dependent in amplitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c and inset; Fig. 2d
- **Would settle it:** each trace with its fit and uncertainty, and the onset delay of each trace, for a spot of measured size.
- **Summary:** Inset lifetimes span 38 to 50 ps without error bars; the plotted traces suggest a wider spread, and the amplitude is strongly position-dependent.

### C-06: Spatial invariance shows extraction involves no channel transit
**Claim (verbatim).** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit" (Results, p. 6)

**Internal evidence.** The inference needs the scan to move the place where carriers are created. Fig. 2d suggests it does not. Half the profile lies on the electrode: 200, 180, 68 and 98 pA at 1 to 4 µm onto the metal, with the same decay time and time of peak as at the junction. The electrode is 210 nm of Ni/Au, opaque at 680 nm. The profile is about 4.9 µm wide at half maximum, against about 0.7 µm for a diffraction-limited spot; the spot size is not stated (P-28).

Heat cannot carry the signal that far in time: with the diffusivities measured in a 50 nm gold film, 95 cm²s⁻¹ for the first picoseconds and 1.1 cm²s⁻¹ afterwards [C-016], heat spreads less than 0.5 µm within the 10 ps rise, against the 1 to 4 µm needed (`05_methods.md`, Topic 4).

So either the light reaching the junction is spread over several microns, or the signal couples to the read-out non-locally. Either way the same junction region responds at every position, and a constant decay time follows for any junction-local mechanism.

**Literature.** Under continuous illumination, MoS2 devices give photocurrent "even when the laser spot is placed inside the area of the electrodes", assigned to heating of the junction [C-007]; there heat has time to arrive.

**Alternatives.** A built-in field, a thermoelectric response to heating, and hot-carrier extraction all give this result.

**Standard practice.** A measured spot size; signal on the electrode explained (P-28).

**Strongest reading.** The decay time of the zero-bias pulse is not a channel transit time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d; p. 6; pp. 11-12; C-016; C-007
- **Would settle it:** a measured spot size, a scan with a spot much smaller than the step, and the onset delay against position.
- **Summary:** Half the signal profile lies on the opaque electrode and is about 5 µm wide, so the scan does not localize excitation; invariance then follows for any junction-local mechanism.

### C-07: Two components at finite bias

**Check.** Fig. 3a-d show the transients at +0.3 V and -0.3 V with a two-component fit. The raw points alone carry the decomposition: the early peak is positive at both biases (about +212 and +87 pA) and the late signal changes sign (about +85 and -78 pA at 200 ps). A bias-even part F and a bias-odd part s with F + s = 212 and F - s = 87 give F = 150 pA and s = 62 pA at the peak. The fit function is not stated, and the fitted line misses the data by 15 to 25 pA between 40 and 120 ps at -0.3 V (P-8, P-10); this limits the precision of the fitted amplitudes, not the existence of two components.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The raw traces at ±0.3 V show a positive early peak at both biases and a late signal that changes sign, so two components are present.

### C-08: Slow component linear and odd in bias

**Check.** Fig. 3f shows 21 points from -1 V to +1 V on a straight line through zero (about -520 pA to +450 pA), and Fig. 3b and 3d show the slow part with opposite signs at ±0.3 V and a decay of roughly 0.9 ns. This is what channel photoconduction gives. One inconsistency of scale: Fig. 3f has about +150 and -160 pA at ±0.3 V, while the slow component drawn in Fig. 3a-d peaks at about +88 and -82 pA; the paper does not say what "amplitude" in panel f is (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3f is linear through zero over ±1 V and the slow part reverses sign in the raw traces; the panel f scale differs from panels a-d by about 1.8.

### C-09: Fast component immune to bias in polarity, amplitude and lifetime

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias" (Results, p. 6; Abstract: "bias-immune")

**Internal evidence.** Polarity: shown. The early peak is positive at +0.3 V and at -0.3 V (Fig. 3a, 3c), and every point in Fig. 3e is positive.

Amplitude: shown to within about ±6% over ±1 V. Fig. 3e has 21 values between 150 and 168 pA around a flat line at 157 pA. They are not scatter around a constant: the ten negative-bias points average 154.8 pA and the ten positive-bias points 164.1 pA, a step of 9 pA with a spread of about 3.5 pA in each group (five to six standard errors). The paper does not comment on it. A small bias-odd part could be real or could be cross-talk from the slow component in the fit; the fit quality (C-07) does not allow a choice. The fitted fast component drawn in Fig. 3a and 3c peaks at about 160 pA and 128 pA, while Fig. 3e gives about 164 and 160 pA at the same biases.

Lifetime: not shown. The caption of Fig. 3e reads "Extracted response time of the fast component (Ifast) as a function of the applied bias voltage", but the axis is "PTE Current (pA)" and the values are currents. No panel or number gives the fast lifetime against bias (P-17). The two fits that are drawn do not supply it: between 30 and 50 ps the fast component drawn at +0.3 V falls from 142 to 92 pA (a decay time of about 46 ps) and the one drawn at -0.3 V from 88 to 39 pA (about 25 ps) (Fig. 3a, 3c; curves read in Phase 7).

Range: ±1 V across a channel of unstated length.

**Literature.** Not needed for the observation.

**Alternatives.** What bias immunity implies for the mechanism is judged under D-01.

**Standard practice.** Lifetime against bias plotted with uncertainties; the fit function stated (P-3, P-8, P-20).

**Strongest reading.** For |V| ≤ 1 V the fast component keeps its sign and its amplitude stays within about ±6%, with a small systematic difference between negative and positive bias. Its lifetime against bias is not reported, and the fits drawn at ±0.3 V differ in decay time by almost a factor of two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a-e and caption
- **Would settle it:** the fitted fast lifetime at each bias with its uncertainty, and the fit function.
- **Summary:** Polarity is fixed and amplitude constant to about ±6% over ±1 V, but no lifetime-against-bias data exist: the panel captioned as response time plots current, and the fast components drawn at ±0.3 V decay at different rates.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-06, C-09 (D-01, D-02)
- Registry changes made in this phase: none
