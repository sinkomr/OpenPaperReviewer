# Group B: Field sensing

### B-01: ±40 mT sensing range

**Claim (verbatim).** "The P_sw(B, V_write) LUT covers a sensing range of ±40 mT" (Sec. 2.1; abstract)

**Internal evidence.** Fig. 2g maps Psw over -40 to +40 mT. The 0.2 contour runs from (-40 mT, 286 mV) to (+40 mT, 220 mV) and the 0.8 contour from (-40, 303) to (+40, 238) (read ±3 mV). So for each field there is some voltage between about 220 and 303 mV at which Psw is in the sensitive band. At one voltage the band is narrow: at 260 mV, Fig. 2f and Fig. 4a give 0.2-0.8 over about -12 to +11 mT and near-saturation by about ±30 mT. Field readout from switching statistics is shown only at 260 mV: at 10 mT (Fig. 3c, 3d) and at -20 to +20 mT (Fig. 4b).

**Alternatives.** Not an alternative-cause question. The open point is operational: an unknown field saturates Psw at a given voltage, so a search over voltages is needed, and none is described or timed.

**Standard practice.** A range figure is normally accompanied by readout of known fields across the range at the settings a user would apply, with held-out data (P-7, P-24). Stability of the map is needed for that: the contour slope gives about 1.2 mT per mV of write voltage (80 mT over 66 mV), so a 1 mV error is a 1.2 mT field error.

**Strongest reading.** As written: the claim is about the map over B and write voltage. The paper states that the window is shifted by write voltage (abstract; Sec. 2.1, p. 7), so it does not present the range as available at one setting. Caveats: single-setting coverage is a few tens of mT, and unknown-field readout is shown only up to ±20 mT with no voltage-selection rule.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 4a; Fig. 4b
- **Summary:** The map spans ±40 mT across write voltages, as the paper says; blind readout across it is not shown.

### B-02: average sensitivity 2.91%/mT

**Claim (verbatim).** "with an average sensitivity = 2.91%/mT within the P_sw = 0.2−0.8 operating region." (Sec. 2.1)

**Internal evidence.** A 0.6 change in Psw at 2.91%/mT corresponds to a 20.6 mT wide band. Reading the 260 mV line of Fig. 2g and Fig. 2f gives about 22-23 mT, or 2.6-2.7%/mT; other voltages can be steeper, so the average is consistent with the figure. The averaging set (which voltages, how the derivative was taken) and an uncertainty are not given (P-3).

**Alternatives.** None material.

**Standard practice.** The quantity is a probability sensitivity, not comparable with resistance or voltage sensitivities of analogue TMR sensors; the listing abstract says "probability sensitivity", the PDF abstract does not.

**Strongest reading.** As written, to about the ±0.3%/mT that the plot allows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 2f
- **Summary:** Consistent with the contour spacing; averaging method and uncertainty are not stated.

### B-03: window shifted by write voltage

**Check.** The parallel, sloping contours of Fig. 2g show the steep region moving from about +40 mT near 230 mV to -40 mT near 295 mV. This follows from spin torque lowering the barrier and needs no further control.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2g shows the shift directly.

### B-04: relieving the sensitivity-range constraint

**Claim (verbatim).** "This tunability alleviates the fixed sensitivity–range constraint of conventional tunneling magnetoresistance sensing" (abstract)

**Internal evidence.** Fig. 2g shows the window can be moved electrically with no added coil or feedback. It does not widen at a given setting: the band stays about 20 mT wide, so covering 80 mT takes several settings in sequence, at the cost of time and of knowing which setting applies. The comparison table is in the unsupplied Table S1.

**Literature.** Range extension by feedback or dual-range magnetics is established [C-009] [C-010]; these also trade hardware or time for range. STT-MTJ field sensors with dynamic range of tens of mT have been reported [C-002] [C-003].

**Alternatives.** Electrical re-biasing is itself a bias-point shift; the difference from magnetic biasing is the absence of an extra field source, which the paper states correctly.

**Standard practice.** A comparison at equal bandwidth and at one setting (P-23, P-24) is missing.

**Strongest reading.** As written. "Alleviates" is met by moving the operating window electrically without extra field-generating structures or feedback, which Fig. 2g shows and Sec. 2.1, p. 7 explains. Caveat: covering the whole range takes sequential settings, a cost in time and control that the paper does not discuss.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Sec. 2.1; C-010
- **Summary:** The window is moved electrically as stated; the time cost of several settings deserves a caveat.

### B-05: comparison with conventional sensors

**Check.** The comparison is in Table S1, which was not supplied. As a separate note, Fig. 3e implies Bmin = 15.6 mT/√N, or about 19-27 µT/√Hz at 1.5 µs per cycle (my conversion, depending on the bandwidth convention), which is of the order of the 21.8 µT/√Hz reported for an earlier STT-MTJ sensor [C-002] and above the 2 µT/√Hz reported later [C-003].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Table S1 with definitions of range and sensitivity for each entry.
- **Summary:** The comparison table was not supplied.

### B-06: convergence with N

**Check.** Fig. 3c shows Psw settling near 0.76 and the extracted field near 9.5-10 mT by N of about 1000. It does not say whether these cycles are independent of those that built the LUT (P-7); convergence itself is expected from counting statistics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3c shows it for one field.

### B-07: no drift up to 1e5 cycles

**Claim (verbatim).** "consistent readout is obtained by using 10^3, 10^4, and 10^5 sensing cycles, without observable drift (Figure 3d)."

**Internal evidence.** Fig. 3d has three points, all at 10 mT. They are block averages of different lengths, not a time series; 1e5 cycles at 1.5 µs is 0.15 s.

**Alternatives.** Slow drift (temperature, voltage, junction ageing) on scales longer than 0.15 s, or drift that averages out within a block, would not appear.

**Standard practice.** A stability statement normally shows readout against elapsed time or an Allan deviation.

**Strongest reading.** Three readouts with different N agree at 10 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Methods p. 13
- **Would settle it:** Psw in successive blocks over hours, with temperature logged.
- **Summary:** Agreement of three short averages does not test drift.

### B-08: resolution against sensing time

**Check.** For independent Bernoulli trials the standard error falls as N^-1/2 (elementary binomial statistics); this is what Eq. 3 encodes when SP is white.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from counting statistics.

### B-09: Bmin against N

**Claim (verbatim).** "Minimum detectable field B_min as a function of the number of sensing cycles N." (Fig. 3e)

**Internal evidence.** All points marked "Exp." satisfy Bmin·√N = 15.6 ± 0.1 mT. That is what Eq. 3 gives with one noise density and one slope at each N, so the match to the N^-1/2 curve is built in rather than an independent test (inference from the numbers; the paper does not say how the points were made). The noise spectrum is in the unsupplied Supplementary Figure 4. The size is compatible with binomial noise: sqrt(p(1-p))/slope is 14-18 mT for slopes of 2.8-3.4%/mT.

**Literature.** The cited Hall-sensor work [C-004] supports the ratio of noise to sensitivity, not the sqrt(fcycle/2N) form. A concurrent study of the same scheme in a different junction measured noise about twice the binomial value [C-006], so the floor should be measured and not assumed.

**Alternatives.** Correlated switching (heating, incomplete reset, temperature or voltage drift) would raise the measured spread above Eq. 3 at large N.

**Standard practice.** Repeated blocks of N cycles at fixed field, their scatter converted to field (P-21).

**Strongest reading.** An Eq. 3 estimate of order 0.35 mT at N = 2000.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; Fig. 3e; C-006
- **Would settle it:** Supplementary Figure 4 and the standard deviation of extracted field over many independent blocks at several N.
- **Summary:** Whether the values are measured spreads or formula estimates cannot be told without the supplement.

### B-10: readout by a pre-charge sense amplifier

**Claim (verbatim).** "In each reset–write–read cycle, the MTJ state is read by a pre-charge sense amplifier (PCSA)" (Sec. 2.2)

**Internal evidence.** Fig. 3a is a schematic. The Methods list a Keithley 4200-SCS with pulse units for the whole cycle and mention no sense amplifier, board or chip.

**Alternatives.** The sentence may describe the intended circuit; the data would then come from the analyzer.

**Strongest reading.** The junction state is read after each write pulse; a PCSA is the proposed reader.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Methods p. 13
- **Would settle it:** A description of the PCSA hardware used, or a statement that it is proposed.
- **Summary:** No measurement with a PCSA is described; the Methods give only the parameter analyzer.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
