# Group B: RF coupling and power handling

### B-01: favourable coupling in the dipole passband

**Claim (verbatim).** "These modes, located in the frequency range of approximately 1.6–1.8 GHz, offer much more favorable coupling conditions, partially close to matching, when using the HOM couplers." (Introduction, p. 2; Fig. 6)

**Internal evidence.** Fig. 6b and 6c: at port R the four modes reach −8.6 to −21 dB, that is |Γ|² from 14 percent down to 0.8 percent; π and 8π/9 are close to matched.

**Literature.** Independent work on 1.3 GHz 9-cell cavities reports |Γ|² ≈ 0.01 to 0.3 for the first and second dipole passbands through HOM couplers at room temperature, against about 0.99 for the fundamental passband [C-001].

**Alternatives.** A low S11 could come from loss in cables or couplers; the large S21 and the measured cavity heating rule that out as the main cause.

**Standard practice.** P-14: consistent with independent data.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001
- **Summary:** Measured reflections and independent data agree.

### B-02: below beam-pipe cutoff

**Check.** TE11 cutoff of a circular pipe: f = 1.8412 c / (2π a). With a = 39 mm (recalled TESLA end-pipe radius), f = 2.25 GHz, above the measured 1.73 to 1.79 GHz. The fields are evanescent in the pipe. Open port antennas still couple some power out, which the power balance accounts for (P-12). Reference [10] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cutoff recomputed as 2.25 GHz, above the drive frequencies.

### B-03: four modes with strongest coupling

**Check.** Fig. 6a shows these four with the highest transmission in the first passband (about −8 to −10 dB, against −14 dB or lower), and Fig. 6b the deepest reflection dips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows these four modes couple most strongly.

### B-04: right coupler couples more strongly

**Check.** Fig. 6b: at π, 8π/9, 7π/9 and 6π/9 the port R minima are −21, −20, −12.4, −8.6 dB against −15, −14.7, −8, −4.2 dB at port L. In the second passband the port L dips are the deeper ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reflection minima in Fig. 6b show this ordering.

### B-05: almost ideal rf coupling

**Claim (verbatim).** "In the study we found both an almost ideal rf coupling" (Abstract)

**Internal evidence.** The abstract gives no mode or port. |Γ|² from Fig. 6b at port R: π 0.8, 8π/9 1.0, 7π/9 5.8, 6π/9 14 percent; at port L 3 to 38 percent. During the π run Fig. 8 shows about 5 W reflected of 177 W (3 percent), and about 30 W leaving by the other HOM coupler. Power reaching the cavity as dissipation, as a fraction of forward power: π 140/177 = 79, 8π/9 165/190 = 87, 7π/9 154/201.5 = 76, 6π/9 127/193 = 66 percent.

**Literature.** The HOM couplers are designed to extract power [C-002], so loss through the second coupler is expected.

**Alternatives.** 'Coupling' here means input matching; power leaving by the other ports does not count against it. The abstract names no mode, but the paper does: matching is 'partially close' (p. 2) and 'progressively decreasing but still good' beyond π (p. 11).

**Standard practice.** P-12: the paper separates the ports (Fig. 8) but states no transfer efficiency; 13 to 34 percent is not dissipated in the cavity.

**Strongest reading.** Input reflection at HOM (R) is about 1 percent for the π and 8π/9 modes; 66 to 87 percent of forward power is dissipated, depending on mode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Fig. 8, pp. 6–9
- **Would settle it:** Nothing required; naming modes and port in the abstract would help.
- **Summary:** Near-matching is measured for π and 8π/9 at HOM (R); the paper itself says other modes couple less well.

### B-06: power handling above 200 W

**Claim (verbatim).** "a power handling of a standard HOM coupler above 200 W cw" (Abstract)

**Internal evidence.** Forward powers at the coupler: π 177 ± 5 W, 8π/9 190 W, 7π/9 201.5 ± 7.5 W, 6π/9 193 ± 7.5 W. Only one run averages above 200 W, by 1.5 W, well inside its uncertainty (194 to 209 W). The summary lists 190, 201.5 and 193 W with ±5 W, against ±7.5 W on p. 9. Fig. 8 (π) stays below about 195 W at the port.

**Literature.** Aune et al. describe the coupler's cw cooling at 2 K with extraction duty, which is not this load case [C-002].

**Alternatives.** The authors could reply that one run averaged 201.5 W, that the abstract says the tests were in air, and that p. 11 says power handling without convection is unknown. A 1.5 W margin from one 20 min run still does not establish a rating above 200 W. Convective cooling in air may hold the antenna and feedthrough temperatures far below those in vacuum; no coupler temperature is reported.

**Standard practice.** P-2, P-6. The paper says power handling without convective cooling must still be determined (p. 11); the abstract omits this.

**Strongest reading.** One HOM coupler carried 177 to about 200 W forward cw for 20 min per run, in air, with no visible damage and no leak test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6–11, Fig. 8
- **Would settle it:** A longer run clearly above 200 W in vacuum with a thermometer on the feedthrough and a leak check after.
- **Summary:** The data show about 200 W at most, for 20 minutes in air; 'above 200 W' is within the uncertainty of one run.

### B-07: no damage seen

**Check.** A report of what was seen. The text says itself that no leak test was done. One run per mode, in air with convective cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported observation, with its limit stated.

### B-08: 90° shift between iris and equator maxima

**Check.** Fig. 7: at the equator the energy density is higher in the 0° cut, at the irises in the 90° cut, for all four modes. This is the expected pattern for a dipole mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the CST panels of Fig. 7.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-08
- Registry changes made in this phase: none
