# Group C: Position and bias dependence

### C-01: Lifetime constant with position

**Check.** The inset of Fig. 2c shows 13 lifetimes from ≈−6 to +6 µm, all between ≈40 and ≈48 ps (reading ±3 ps), near the 44.6 ps dashed line. This is an observation the figure supports, with two caveats: no per-point uncertainty, and the text cites Fig. 2d, which shows peak current, not lifetime. The points include illumination on the Au electrode (negative positions), where the same lifetime is found; this matters for interpretation (D-01), not for this observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2c inset shows ≈44 ps, flat within ±3 ps over −6 to +6 µm, including on the Au side.

### C-02: Peak current "decreases exponentially" into the channel

**Check.** Fig. 2d, peak current (±8 pA): ≈235 pA at 0, 225 at +1 µm, 165 at +2, 35 at +3, 13 at +4 and +5, 0 at +6. It falls by a factor ≈5 between +2 and +3 µm and then plateaus near 13 pA, so it is a shoulder followed by a tail, not shown to be exponential (no fit, no semi-log plot). The profile is also wide on the other side: ≈180 pA at −2 µm and ≈100 pA at −4 µm on the Au electrode (≈40 % of the peak). The full width at half maximum is ≈5 µm (±1; read from the half-maximum crossings at ≈−2.5 and ≈+2.4 µm, re-read in Phase 7), about seven times the focused spot FWHM of ≈0.7 µm computed from λ = 680 nm and NA = 0.5 (diffraction-limited Gaussian, my estimate; the real spot size is not stated). The text mentions only the channel side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the peak current falls into the channel, but not shown exponentially, and a comparable signal exists on the Au side that the text omits.

### C-03: Spatial invariance shows no channel-length-dependent transit

**Claim (verbatim).** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit." (p. 6)

**Internal evidence.** The lifetime is flat (C-01), but the pump positions that carry signal are within ≈2.5 µm of the contact on the channel side and extend into the electrode, where no TMDC is excited by the focused spot. A position-independent lifetime follows equally from a circuit R·C, from the thermal relaxation of a localised junction, and from the heating of the electrode. The cold-carrier transit times for 0.5–2 µm are 1–15 ns at μ = 100 cm²/Vs (calculation in B-04), so a signal of ≈165 pA from a pump 2 µm into the channel, with a 45 ps decay, cannot come from cold-carrier transit; this is the part that stands.

**Literature.** [5] (opened) is cited for transit scaling; it is a calculation of intrinsic mobility (C-001) and says nothing about transients.

**Alternatives.** R·C; PTE; Au heating.

**Standard practice.** P-6, P-8, P-25.

**Strongest reading.** The response time does not depend on pump position over ±4 µm, and the signal from 2 µm into the channel is faster than cold-carrier transit would allow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset, 2d; C-001
- **Would settle it:** the lifetime at fixed position for devices of different channel length and resistance.
- **Summary:** invariance excludes cold-carrier transit, not circuit or thermal origins; the signal reaches into the electrode.

### C-04: Slow component is photoconductive

**Check.** Fig. 3f: the slow-component amplitude is linear in bias through zero (≈−510 pA at −1 V, ≈+450 pA at +1 V, ±15 pA), and Fig. 3a versus 3c shows the plateau reversing sign at ±0.3 V (≈+90 and ≈−80 pA). Linear and odd in bias is the standard photoconductive signature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3f is linear through zero and the slow component reverses sign with bias.

### C-05: Fast component "completely" bias-immune

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)." (p. 6)

**Internal evidence.** Polarity: unchanged (Fig. 3a,c). Amplitude: Fig. 3e shows ≈150–168 pA across ±1 V, a drift of ≈10 %. But the fitted Ifast of Fig. 3c at −0.3 V peaks at ≈127 pA, while the points of Fig. 3e near −0.3 V lie at ≈150–155 pA (reading ±3 pA), a ≈20 % disagreement between two panels of one figure, and Fig. 3a shows ≈160 pA at +0.3 V. Lifetime: no lifetime versus bias is plotted (the caption of 3e calls the quantity "response time", the axis says current). By eye the falling edge of Ifast is ≈30–40 ps at +0.3 V (Fig. 3a) and ≈20 ps at −0.3 V (Fig. 3c), ±8 ps. The fits are not good descriptions in places (Fig. 3a data lie below the fit at 30–60 ps and above it at 100–170 ps by 10–20 pA; Fig. 3c data lie above the fit at 20–60 ps), and a two-component decomposition is not unique.

**Literature.** None.

**Alternatives.** Not applicable to this observation.

**Standard practice.** Lifetimes with fit uncertainty versus bias (P-3, P-21).

**Strongest reading.** The polarity of the fast component is bias-independent and its amplitude varies by ≲10–20 % over ±1 V; its lifetime is not shown to be bias-independent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** fitted Ifast lifetimes with uncertainty at each bias.
- **Summary:** polarity and amplitude (≈10–20 %) are stable; lifetime is not plotted and the ±0.3 V examples differ.

### C-06: "Position-independent and bias-immune ... ruling out conventional drift-limited transport"

**Claim (verbatim).** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport" (Abstract)

**Internal evidence.** Position: the lifetime is flat (C-01), the amplitude is not (C-02). Bias: the fast component is stable in sign and ≈10–20 % in amplitude (C-05), while the slow component is bias-driven (C-04). So a bias-driven photoconductive drift current is excluded as the origin of the fast component at the 0.3–1 V studied. What is not excluded: a zero-bias photovoltaic drift current from residual band bending (itself bias-independent for small bias; the contact is unmeasured, A-03, A-05), a circuit R·C origin (no R·C test), and thermoelectric currents. "Conventional drift-limited transport" in the abstract is stated generally, but the evidence addresses only bias-driven drift.

**Literature.** [10] (C-005): at a MoS2–metal contact PV and PTE contributions coexist and depend on gate voltage; the paper fixes Vgate = 0 V, so the regime in which each dominates is not tested.

**Alternatives.** PV; R·C; metal heating.

**Standard practice.** Gate and pump-power dependence (P-26, P-27).

**Strongest reading.** The zero-bias fast component has a lifetime independent of pump position and an amplitude nearly independent of bias, so a bias-driven photoconductive origin is excluded for it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 2c,d, 3; C-005
- **Would settle it:** gate-voltage dependence of the fast component for the same device, and a same-material Ohmic versus Schottky comparison.
- **Summary:** bias-driven drift is excluded for the fast component; PV drift, circuit and thermal origins are not.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-06
- Registry changes made in this phase: none
