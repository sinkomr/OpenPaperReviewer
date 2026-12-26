# Group D: Mechanism

### D-01: Attribution to Joule heating and thermal relaxation

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract; Sec. 3.2.4, p. 8)

**Internal evidence.** Heating is a plausible source of the CCR loop. After switching, P = 0.104 V x 14 mA = 1.5 mW. Through 200 um of tape under a 6 mm x 4 mm chip, with an assumed conductivity of 0.01 W/(m K) near 4 K, the thermal resistance is 2e-4/(0.01 x 2.4e-5) = 830 K/W, so the rise is about 1.2 K, close to Tc - T = 1.3 K. The change between cryostats is another matter. The switching current is three times lower in the 14 T system, which better cooling cannot cause (C-01), and the normal resistance differs (C-04). Just after switching the 14 T film dissipates about 5 mA x 13.5 mV = 0.07 mW, some 20 times less, so less hysteresis is expected there whatever the cooling.

**Literature.** Heating is an established cause of such hysteresis [C-002, C-003].

**Alternatives.** A different film temperature, field or current path between the systems. Hysteresis from weak links without heating. Neither is tested.

**Standard practice.** Dependence on sweep rate, pulsed measurements, or a film thermometer separates heating from the rest (P-9). None is shown.

**Strongest reading.** Joule heating is a plausible cause of the hysteresis in the CCR. That the difference between cryostats comes from cooling is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a and 4b, p. 7; C-002; C-003
- **Would settle it:** Pulsed or rate-dependent I-V in one cryostat with one mounting, varying only the exchange gas.
- **Summary:** Heating plausibly causes the CCR hysteresis, but the change between cryostats also involves a lower switching current and a different resistance.

### D-02: Residual heating lowers the return current

**Claim (verbatim).** "residual heating and finite thermal relaxation reduce the switching current" (Abstract; Sec. 3.2.4, p. 8)

**Internal evidence.** The low return current fits a film warmed by its own dissipation. The paper shows no dependence on time or sweep rate.

**Literature.** In a proximity junction the hysteresis was shown to come from the raised electron temperature after switching [C-003]; hot spots are the main cause in thin-film bridges at low temperature [C-002].

**Alternatives.** Steady heating by the present current is sufficient. Residual heat and a finite relaxation time imply dependence on sweep rate, which is not tested.

**Standard practice.** A sweep-rate series (P-9).

**Strongest reading.** Self-heating in the resistive state plausibly lowers the return current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.4, p. 8, no time dependence shown; C-002; C-003
- **Would settle it:** The return current against sweep rate.
- **Summary:** Self-heating is an established cause of a low return current; a role for relaxation time is not tested.

### D-03: Origin of the polarity asymmetry

**Claim (verbatim).** "the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions" (Abstract; Conclusion, p. 11)

**Internal evidence.** P = I^2 R is even in current, as stated. There is then no polarity asymmetry left to explain, because the data have none (B-02). Sweep history does explain the lopsided look of a single sweep. Reversing the sweep mirrors the curve, which Fig. 4a shows.

**Literature.** Consistent with [C-002, C-003].

**Alternatives.** The paper also names "any polarity-dependent electrical or thermal asymmetry of the measurement circuit" (p. 8). The equal switching currents show none larger than the current step (1-2 mA).

**Standard practice.** Ramps from zero at each polarity (P-8).

**Strongest reading.** The lopsided shape of one sweep is a matter of sweep history in a hysteretic film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 7; Fig. 1c, p. 4
- **Would settle it:** As for B-02.
- **Summary:** Sweep history explains the shape of a single sweep; there is no polarity difference for relaxation or boundary conditions to explain.

### D-04: Not solely an intrinsic mechanism

**Claim (verbatim).** "the observed diode-like response cannot be attributed solely to an intrinsic weak-link or superconducting-diode mechanism" (Conclusion, p. 11)

**Internal evidence.** The part about a diode mechanism holds, and more strongly than argued: the switching currents are equal within the current step, so no diode effect is seen. The paper states this negative conclusion for weak links as well. The part about weak links rests on the comparison between cryostats and on NbN, and both have uncontrolled differences (C-04, C-07). The conclusion therefore has to be narrowed to the diode part.

**Literature.** A diode effect needs unequal critical currents [C-001].

**Alternatives.** Hysteresis from weak links is not excluded by the data.

**Standard practice.** A test for weak links (see A-08).

**Strongest reading.** The data give no evidence of a superconducting diode effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c, p. 4; Fig. 4, p. 7; C-001
- **Would settle it:** Pulsed I-V, to see whether hysteresis remains without heating.
- **Summary:** No diode mechanism is needed, since switching currents are equal; a weak-link contribution to the hysteresis is not excluded.

### D-05: NbN supports the electrothermal reading

**Claim (verbatim).** "together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects" (Abstract; Conclusion, p. 11)

**Internal evidence.** NbN in the CCR shows the same kind of loop as Mo, which supports a common, material-independent cause such as heating. The other half, loss of the loop in the 14 T system, rests on one forward sweep at 12 K over 4 mA against 10 K over 20 mA.

**Literature.** Consistent with heating hysteresis [C-002].

**Alternatives.** A higher reduced temperature removes hysteresis without any change of cooling. NbN's Tc is not reported.

**Standard practice.** The same temperature, range and both sweeps (P-7).

**Strongest reading.** Strong hysteresis is not specific to the Mo film in the CCR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c and 4d, p. 7
- **Would settle it:** As for C-07.
- **Summary:** NbN shows a similar loop in the CCR, but its 14 T curve is at another temperature and range and shows one sweep.

### D-06: CCR cooling capacity

**Claim (verbatim).** "provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K" (Sec. 3.2.4, p. 8)

**Internal evidence.** No source is given. The text argues from this that the CCR has more capacity than the 14 T system (0.2-0.5 W).

**Literature.** A search result for the cold-head maker's page on the RDK-101D gives 0.16/0.2 W at 4.2 K; the page could not be opened, so this is unverified [C-015].

**Alternatives.** The number may belong to a larger cold head.

**Standard practice.** A datasheet reference (P-1).

**Strongest reading.** The capacity of either system is far above the milliwatts dissipated here, so the argument that contact matters more than capacity does not need this number.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.2.4, p. 8, no source; C-015
- **Would settle it:** The manufacturer's capacity map for the installed cold head and compressor.
- **Summary:** No source is given, and an unverified maker figure is several times lower; the argument does not depend on it.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
