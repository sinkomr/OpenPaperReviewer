# Group C: Current-voltage characteristics in the closed-cycle refrigerator

Values in this group come from the vector data of Fig. 1 (path coordinates in the PDF, calibrated on the axis ticks), so they are the plotted data points themselves, not estimates from an image. "Switching" below means the jump from zero voltage to the resistive branch; "return" means the drop back to zero voltage.

### C-01: Pronounced current-direction asymmetry and hysteresis in the CCR

**Claim (verbatim).** "Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR)." (Abstract; Sec. 3.1, p. 4; Figs. 1b, 4a)

**Internal evidence.** Fig. 1(b), 4.5 K, points 2 mA apart. Forward sweep (−20 → +20 mA): resistive down to −4 mA (−29.9 mV), zero at −2 mA, zero up to +12 mA, resistive at +14 mA (+103.1 mV). Backward sweep (+20 → −20 mA): resistive down to +4 mA (+29.9 mV), zero at +2 mA, zero down to −12 mA, resistive at −14 mA (−103.8 mV). So:

| | positive current | negative current |
|---|---|---|
| switching (zero → resistive) | between 12 and 14 mA | between 12 and 14 mA |
| return (resistive → zero) | between 4 and 2 mA | between 4 and 2 mA |

The hysteresis is large and real: the film switches at 12 to 14 mA and returns at 2 to 4 mA. It is the same for both polarities. The backward curve is the forward curve rotated by 180° about the origin, V_back(I) = −V_fwd(−I), point for point, to within 1.5 mV. Nothing in the data distinguishes positive from negative current. Fig. 1(c) at 4 K and 1 mA resolution shows the same thing: switching at +17/−17 mA, return at +3/−3 mA at zero field (see C-05). What the figure legends call "I+ (forward)" and "I- (backward)" are the two sweep directions, and the visible difference between those two curves is the hysteresis itself.

**Literature.** Hysteresis between a switching current and a smaller return current is the ordinary behaviour of a current-biased superconducting film or bridge and is attributed to self-heating [C-002, C-003, C-004]. A diode effect is a difference between the critical currents for the two directions [C-001, C-002].

**Alternatives.** Not applicable to the observation; the question is how it is described.

**Standard practice.** P-19, P-20: a current-direction asymmetry is established by comparing like with like, switching current against switching current for opposite polarities, each reached from the superconducting state. That comparison is available in the paper's own figure and gives no difference within the 2 mA step, an asymmetry (I+ − |I−|)/(I+ + |I−|) of 0 with a bound of 2/26 = 0.08.

**Strongest reading.** Pronounced hysteresis between switching and return currents is observed in the CCR, identical for the two current polarities. The "current-direction asymmetry" exists only as a difference between sweep directions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b) and Fig. 1(c), vector data; Fig. 4(a); C-001; C-002
- **Would settle it:** a table of the four currents (switching and return, each polarity) from sweeps that start at zero in each direction, with the asymmetry computed from like pairs.
- **Summary:** Hysteresis: yes (switch at 12-14 mA, return at 2-4 mA). Asymmetry between current directions: none; both polarities give the same values point for point.

### C-02: The switching currents differ between the two polarities

**Claim (verbatim).** "In particular, the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response." (Sec. 3.1, p. 4)

**Internal evidence.** In Fig. 1(b), which this sentence describes, the last zero-voltage points are +12 mA and −12 mA and the first resistive points +14 mA and −14 mA: switching lies between 12 and 14 mA for both polarities. The return currents are equal too, between 4 and 2 mA on each side. What differs is the switching current on one side and the return current on the other within one sweep, which is how Eq. 1 later defines "Ic+" and "Ic−" (C-03). The paper calls both transitions "switching current" (p. 8), so within one sweep the sentence describes something real; but both sweep directions are plotted, each polarity shows the same pair of currents, and the difference belongs to the sweep direction, not to the polarity.

**Literature.** Nonreciprocity means Ic+ ≠ Ic− (A-01) [C-001]. Hou et al. keep the two kinds of current apart: Ic for "the SC to normal state transition", "a much smaller retrapping current Ir", and the diode effect from Ic alone [C-002].

**Alternatives.** A real polarity difference could hide below the 2 mA step (up to 8% in asymmetry); Fig. 1(c) limits it to one 1 mA step in 17.

**Standard practice.** P-19, P-20.

**Strongest reading.** None narrower survives as a statement about polarity: each polarity has the same switching current and the same return current in the data shown. Not headline: this is the body-text premise of headline claim C-01, which survives as hysteresis. Major, because the paper's object of study, a "diode-like, nonreciprocal" response, has to be restated as hysteresis; the thermal conclusion is untouched.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), vector data (±12 mA last zero, ±14 mA first resistive); Fig. 1(c)
- **Would settle it:** the same four-current table as for C-01.
- **Summary:** Fig. 1(b) gives the same switching current, between 12 and 14 mA, for both polarities; only switching and return currents differ.

### C-03: η of Eq. 1 quantifies the diode-like shift

**Claim (verbatim).** "For quantitative analysis the diode-like shift in the I-V characteristic is quantified by the parameter (η) calculated using equation.1 given below." (Sec. 3.2.4, p. 8)

**Internal evidence.** Eq. 1 is η = (|Ic+| − |Ic−|)/(|Ic+| + |Ic−|), and the text defines "IC-" as "the switching current corresponding to the transition from the normal state to the superconducting state" and "IC+" as that "from the superconducting state to the normal state during a negative to positive current sweep". So Ic− is the return current on the negative side and Ic+ the switching current on the positive side of one sweep. The definition is stated clearly and the numbers can be reproduced from it (C-04). But a quantity built from one switching current and one return current is a measure of hysteresis. It is non-zero for any hysteretic conductor that is perfectly symmetric in current direction, and it is zero only when hysteresis is absent.

**Literature.** The diode efficiency in the literature has the same algebraic form but uses the critical currents for the two directions: η ≡ (jc+ − |jc−|)/(jc+ + |jc−|) [C-001, Eq. 7]; return currents form their own pair, Ir+ and Ir− [C-001, Fig. 1 caption; C-002].

**Alternatives.** None.

**Standard practice.** P-8: the processing is described. P-19: the quantity is not the one its name suggests.

**Strongest reading.** Eq. 1 is a well-defined, reproducible hysteresis parameter, (I_switch − I_return)/(I_switch + I_return). It does not quantify a diode-like or nonreciprocal property. Computed in the standard way from Fig. 1(b), the diode efficiency is zero within the step size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1 and its definition, p. 8; Fig. 1(b); C-001
- **Would settle it:** reporting the standard efficiency from like currents next to the hysteresis parameter, under separate names.
- **Summary:** Eq. 1 pairs a switching current with a return current; it measures hysteresis, not nonreciprocity. The standard efficiency [C-001] is zero here.

### C-04: η falls from 0.71 to 0.16 for Mo

**Claim (verbatim).** "For the 128 nm thick Mo film … decreases from 0.71 in the CCR to 0.16 in the 14 T cryogenic system." (Sec. 3.2.4, p. 8)

**Internal evidence.** CCR: with the last zero-voltage point on the positive side, 12 mA, and the first zero-voltage point on the negative side, 2 mA, (12 − 2)/(12 + 2) = 0.714. This reproduces 0.71. The 2 mA step leaves the two currents known only as 12 to 14 mA and 2 to 4 mA, so η by Eq. 1 lies between (12 − 4)/16 = 0.50 and (14 − 2)/16 = 0.75. 14 T system: from Fig. 4(b), switching at 4.0 ± 0.4 mA and return at 3.0 ± 0.4 mA give (4.0 − 3.0)/7.0 = 0.14, range 0.03 to 0.26; 0.16 is consistent. "~ 77.5%" is (0.71 − 0.16)/0.71 = 0.775 and "4.4-fold" is 0.71/0.16 = 4.4; both follow. No uncertainty is quoted for any of these (P-3, P-4), and "77.5%" carries a precision the inputs do not have.

**Literature.** Not needed.

**Alternatives.** None for the arithmetic. What the change means is judged under D-01.

**Standard practice.** P-13 met; P-3 and P-4 not met.

**Strongest reading.** By Eq. 1 the hysteresis parameter is about 0.5 to 0.75 in the CCR and about 0.03 to 0.26 in the 14 T system; the quoted values lie inside these ranges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Fig. 4(a), (b); Eq. 1
- **Would settle it:** the currents used, with the step size as their uncertainty, propagated into η.
- **Summary:** 0.71 and 0.16 reproduce from the figures, but with the 2 mA step η is only known as 0.50-0.75 and 0.03-0.26; no uncertainty is given.

### C-05: Polarity asymmetry persists and evolves with field

**Claim (verbatim).** "The I+ and I- branches remain distinct over the measured magnetic-field range, with the polarity asymmetry persisting and evolving with field, indicating a field-dependent nonreciprocal transport response." (Fig. 1 caption, p. 4)

**Internal evidence.** Fig. 1(c), 4 K, 1 mA steps, each curve running 0 → +25 → −25 → 0 mA. Last zero-voltage point before switching:

| Field (T) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
|---|---|---|---|---|---|---|
| positive (mA) | 17 | 15 | 14 | 14 | 13 | 12 |
| negative (mA) | 17 | 15 | 14 | 14 | 13 | 12 |

The switching current is the same for both polarities at every field. The return to zero voltage is also the same on both sides (4 → 3 mA at 0 to 0.2 T; 3 → 2 mA at 0.4 and 0.5 T), with one single-step exception at 0.3 T (+4 → +3 against −3 → −2 mA). What evolves is the switching current, 17 → 12 mA, equally for both signs. A polarity asymmetry is absent at all six fields to within one 1 mA step (efficiency below 1/35 = 0.03 at zero field).

**Literature.** A field-induced diode effect appears as Ic+ ≠ |Ic−| and reverses with field [C-001, C-002]. One field sign was measured; the field direction is not stated.

**Alternatives.** None.

**Standard practice.** P-20: field reversal is the usual test; not done, and not needed here.

**Strongest reading.** Hysteresis persists up to 0.5 T and the switching current falls with field. There is no polarity asymmetry to persist or evolve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), vector data
- **Would settle it:** switching and return currents for each polarity tabulated against field, for both field signs.
- **Summary:** At all six fields the switching current is identical for the two polarities (17, 15, 14, 14, 13, 12 mA); only the hysteresis persists.

### C-06: The critical current falls with field

**Check.** From Fig. 1(c) the last zero-voltage current falls monotonically, 17, 15, 14, 14, 13, 12 mA for 0 to 0.5 T, for both polarities. The observation is as stated. The paper writes "JC" but reports currents only; no film width or current density is given anywhere, and the field direction is not stated. Neither affects the qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Switching current falls from 17 to 12 mA between 0 and 0.5 T in Fig. 1(c); stated as a current, not a density.

### C-07: Sweep from +20 mA to −20 mA in 1 mA steps

**Claim (verbatim).** "The I-V characteristics were measured by sweeping the current from +20 mA to −20 mA with a step size of 1 mA while recording the corresponding voltage." (Sec. 2, p. 3)

**Internal evidence.** The figures show three different protocols. Fig. 1(b) (and 4a): ±20 mA, but the data points are 2 mA apart (vector coordinates), and both sweep directions are plotted. Fig. 1(c): points 1 mA apart, but the range is ±25 mA and each curve starts at zero. Fig. 4(d): ±4 mA, one direction. No dwell time, sweep rate or source mode (DC or pulsed) is given, although the paper's explanation invokes "finite thermal relaxation" and "the fixed sweep history".

**Literature.** Not needed.

**Alternatives.** The 2 mA spacing in Fig. 1(b) could be a plotting decimation of 1 mA data; if so the paper does not say so, and the step limits how well the switching currents are known (C-04).

**Standard practice.** P-12: one protocol, or each one stated where it applies.

**Strongest reading.** The stated range holds for Figs. 1(b) and 4(a-c) and the stated step for Fig. 1(c); no figure shows both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 3; Figs. 1(b), 1(c), 4(d)
- **Would settle it:** the range, step, starting point, dwell time and source mode for each figure.
- **Summary:** Fig. 1(b) has 2 mA steps, Fig. 1(c) runs to ±25 mA from zero, Fig. 4(d) to ±4 mA one way; dwell time is never stated.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01, E-02, F-02), C-03 (C-04, D-05, F-02)
- Registry changes made in this phase: none
