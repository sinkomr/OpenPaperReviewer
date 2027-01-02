# Phase 3: Group B: Sensing response

### B-01: Both sensors lower resistance in SO2 and recover

**Claim (verbatim).** "At 600 °C in 1 vol% O₂/N₂, both microsensors exhibited n-type resistance responses toward 500-2000 ppm SO₂, although their sensing kinetics differed considerably." (§4, p. 37; Figs. 8a, 11a)

**Assessment.** Both traces show a decrease on each of the 13 exposures and a return to S ≈ 0. 'n-type' here describes the sign of the response (see E-05 for what it implies). Limits: one trace per material, no blank substrate or bare-electrode run, no inert-gas switching control, and S is normalised to each cycle's R0, so long-term baseline drift cannot be judged.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8a, 11a
- **Summary:** Both traces show repeated resistance decreases on SO2 and return toward baseline.

### B-02: Concentration and duration dependence in both

**Claim (verbatim).** "Both materials exhibited concentration- and duration-dependent resistance decreases." (Abstract; Figs. 8a, 11a, 11c)

**Assessment.** MgMoO4 (Fig. 8a, ±0.2 %): 20 min minima −2.4, −4.0, −5.9, −4.0, −2.6 % for 500–2000–500 ppm, 5 min minima smaller, pulses −1.05, −0.5, −0.3 %. This supports both dependences.

NiWO4 (Fig. 11a): 20 min peaks −5.4, −7.0, −7.9, −6.9, −6.3 %; values at the end of exposure −4.9, −6.2, −5.9, −5.2, −4.2 %, so 2000 ppm ends below the preceding 1000 ppm. 5 and 20 min exposures give the same peak (Fig. 11c, which the paper itself states). A 7.5 s pulse (−5.7 %) exceeds the first 20 min exposure at 500 ppm (−5.4 %). A fourfold concentration change moves the peak by about 2.5 percentage points while history moves it by about 1 (500 ppm: −5.4 then −6.3 %).

The NiWO4 peak values nevertheless rise and fall with concentration in both the 20 min sequence and the 5 min sequence (−6.5, −7.3, −8.3, −6.8, −5.7 %), and the pulse peaks fall from 30 to 7.5 s. The claim as written therefore holds. For NiWO4 the duration dependence is confined to the second-long pulses, which the paper states (§4: 5 and 20 min exposures give comparable maxima), and end-of-exposure values are not monotonic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 11a, 11c; §3.3.2
- **Would settle it:** Randomised concentration sequence with replicates on several devices, reported with scatter.
- **Summary:** Peaks follow concentration in both materials; NiWO4 duration dependence saturates, as the paper states.

### B-03: Different transient shapes

**Claim (verbatim).** "MgMoO4 showed progressive response development, whereas NiWO4 exhibited rapid overshoot followed by relaxation during sustained exposure." (Abstract; Figs. 8, 11)

**Assessment.** The plotted traces show a smooth approach for MgMoO4 and, from the second exposure on, a spike and partial relaxation for NiWO4. The first NiWO4 exposure (500 ppm) rises smoothly over about 13 min with no sharp spike, which the text does not mention. The claim is a description of the traces; their cause is judged under E-02 and E-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8, 11
- **Summary:** The plotted traces show these two shapes.

### B-04: Response and recovery times

**Claim (verbatim).** "The 90% response times were approximately 12 min for MgMoO4 and 1 min for NiWO4, with corresponding recovery times of 15 and 12 min, respectively." (§4, p. 37; Figs. 8b, 11b)

**Assessment.** Recomputed from Figs. 8b and 11b, the values agree with the plotted cycles within about 1 min. They come from one cycle on one device each, with no uncertainty. The chamber's gas exchange time is not stated. §2.5 describes one furnace set-up for both sensors, so the 1 min NiWO4 rise bounds the gas-delivery delay well below the MgMoO4 12 min. The exposure widths in Figs. 8 and 11 agree with the protocol; only the first sequence's reference intervals differ (B-08). The NiWO4 figure is referenced to the end value, after an overshoot, so it is not a time to peak. The arrow drawn for 12 min in Fig. 8b spans about 16 min.

The abstract already calls these estimates for representative cycles. As values read from those cycles the claim stands; spread between devices is unknown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8b, 11b; §2.5
- **Would settle it:** Measured gas exchange time (e.g. O2 sensor or bare Pt reference in the same position) and t90 statistics over devices.
- **Summary:** Values match the plotted 2000 ppm cycles; one cycle per device, with no uncertainty.

### B-05: NiWO4 overshoot magnitude

**Claim (verbatim).** "At 2000 ppm SO₂, NiWO4 reached a maximum resistance change approaching 8%, subsequently relaxing toward approximately 6%." (§4, p. 37; Fig. 11b)

**Assessment.** Read from Fig. 11b: peak −7.8 ± 0.2 %, end −5.9 ± 0.2 %. Figs. 11a and 11c agree. The value is for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11b
- **Summary:** Fig. 11b shows a peak near −7.8 % and an end value near −5.9 %.

### B-06: Signals in seconds-long pulses

**Claim (verbatim).** "Notably for NiWO4, 5 and 20 min exposures produced comparable maximum response magnitudes, while pronounced sensing signals persisted during short SO₂ pulses of 30, 15, and 7.5 s." (§4, p. 37; Fig. 11a, 11c)

**Assessment.** Fig. 11a shows −7.6, −6.6 and −5.7 % for 30, 15 and 7.5 s. As an observation of the plotted trace this stands. The amount of gas is small (7.5 s at 50 sccm is 6 cm³ of mixture), so the concentration at the sensor depends strongly on the undisclosed dead volume; this is taken up under B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 11a, 11c
- **Summary:** The traces show these peaks; how much SO2 reached the sensor in each is not known.

### B-07: Short pulses show rapid activation of reactive sites

**Claim (verbatim).** "The comparable maximum response magnitudes during 5 and 20 min exposures, together with the pronounced signals recorded during 30, 15, and 7.5 s pulses (Figure 11-a and -c), indicate rapid activation of an established network of reactive sites." (§3.3.2, p. 35)

**Assessment.** A peak of 72–97 % of the long-exposure value from pulses of 7.5–30 s could also come from a switching artefact (pressure, flow or temperature step when the valve changes) or from a response that saturates at a concentration far below the set value. The paper shows no blank or inert-gas switch and gives no chamber volume, so none of these is excluded. MgMoO4 in the same protocol gives only −0.3 to −1.05 %, which argues against a pure switching artefact if the two ran together, but the paper does not say they did.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.5; Fig. 11a
- **Would settle it:** Identical pulse sequence with SO2-free gas of the same flow, and the measured concentration profile at the sensor position.
- **Summary:** No control separates surface kinetics from gas delivery or a flow-switching transient.

### B-08: Exposure protocol as described

**Claim (verbatim).** "The measurement protocol comprised a total of 13 individual SO₂ exposures with systematically varied concentration and exposure duration." (§2.5, p. 9; Fig. 1; with the stated 20 min reference intervals)

**Assessment.** All 13 exposures appear. The timing does not match. Fig. 1 gives a 40 min cycle for the first five exposures and 385.9 min (6.43 h) in total. In Fig. 11a the first five onsets are at about 0, 0.83, 1.68, 2.50 and 3.35 h (±0.03 h), a spacing of about 50 min, and the trace ends near 7.27 h; Fig. 8a runs to about 7.5 h with the same spacing. The text also says 'approximately 7 h'. The 5 min sequence (25 min spacing) and the pulses (about 20.5 min) match Fig. 1. So either the reference intervals of the first sequence were about 30 min, or that part of the axes is wrong. The narrower statement that holds: 13 exposures of the listed concentrations in the listed order. The response and recovery times are read within one exposure and its recovery and do not depend on the interval length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1; Figs. 8a, 11a
- **Would settle it:** The logged time stamps of valve switching with the raw resistance.
- **Summary:** Thirteen exposures appear, but the first sequence has about 30 min reference intervals, not the stated 20 min.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
