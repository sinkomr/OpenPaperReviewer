# Group B: Current-voltage characteristics in the CCR

### B-01: Hysteresis in the CCR

**Check.** Fig. 1b: the film leaves zero voltage between 12 and 14 mA and returns between 4 and 2 mA, on both sides of zero. The loop is many current steps wide. Heating hysteresis of this kind is well known in superconducting films [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, p. 4
- **Summary:** Fig. 1b shows switching at 12-14 mA and return at 2-4 mA.

### B-02: Different switching currents for the two polarities

**Claim (verbatim).** "the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response" (Sec. 3.1, p. 4; Fig. 1b, 4a; Abstract ("Pronounced current-direction asymmetry"))

**Internal evidence.** The figures show equal switching currents. In Fig. 1b and 4a the zero-to-resistive jump starts at +12 mA on the forward sweep and at -12 mA on the backward sweep, and ends at +14 and -14 mA. The return is at 2-4 mA in both polarities. In Fig. 1c the 0 T jumps start at +17 and -17 mA. Reading uncertainty is 0.2-0.3 mA, so |Ic+| - |Ic-| is zero within that. The current step (1-2 mA) sets the real limit: an efficiency below about 8% at 4.5 K, or 3% at 4 K, would not be seen, but nothing pronounced is there. Each sweep looks lopsided only because it returns to zero voltage on one side of zero current and leaves it on the other. The backward sweep is the exact mirror image, V(-I) = -V(I).

**Literature.** A diode effect compares the critical currents of the two polarities: the efficiency is "a ratio between" the difference jc+ - |jc-| and the average critical current [C-001]. Comparing a switching current with a return current measures hysteresis, and heating makes the return current lower [C-002, C-003].

**Alternatives.** Ordinary switching and retrapping hysteresis accounts for all of Fig. 1b, 1c, 4a and 4c. The paper describes this process on p. 8, and says the asymmetry is no direct evidence of unequal intrinsic critical currents, but still treats the polarity difference as a separate observation to be explained.

**Standard practice.** The standard test is to start each ramp at zero current in the superconducting state, for each polarity, many times (P-8). It was not done, but the two full sweeps already contain both switching currents.

**Strongest reading.** The film has a hysteretic, reciprocal I-V curve. The paper is right that this is no evidence of an intrinsic diode effect.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b and 1c, p. 4; Fig. 4a, p. 7; C-001
- **Would settle it:** A table of switching currents for repeated ramps from zero in each polarity, with the spread.
- **Summary:** Figs. 1b, 1c and 4a show equal switching currents at both polarities; the lopsided single sweep is ordinary switching and return hysteresis.

### B-03: Asymmetry persisting in field

**Claim (verbatim).** "the polarity asymmetry persisting and evolving with field, indicating a field-dependent nonreciprocal transport response" (Fig. 1 caption, p. 4)

**Internal evidence.** In Fig. 1c the jumps start at ±17, ±15, ±14, ±13 and ±12 mA for 0, 0.1, 0.3, 0.4 and 0.5 T: equal at both polarities for every readable field (± 0.3 mA). What changes with field is the switching current, hence the width of the loop.

**Literature.** In the usual field-driven diode effect the difference between the two critical currents depends on field; the paper itself says it changes sign when the field is reversed (p. 2). No difference is seen here and no negative field is shown.

**Alternatives.** Suppression of the critical current by field, with the same hysteresis, explains the data.

**Standard practice.** Field reversal and the field direction would be needed for a nonreciprocity claim (P-8).

**Strongest reading.** Hysteresis persists to 0.5 T and narrows as the switching current falls.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 1c, p. 4
- **Would settle it:** Switching currents at both polarities for +B and -B.
- **Summary:** Fig. 1c shows equal positive and negative switching currents at each readable field; only the hysteresis width changes.

### B-04: Critical current falls with field

**Check.** The switching current falls from 17 to 12 mA between 0 and 0.5 T (Fig. 1c). The 0.2 T trace is mostly hidden. The symbol J is used for a current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 4
- **Summary:** Fig. 1c shows the switching current falling from 17 to 12 mA up to 0.5 T.

### B-05: Current step

**Check.** Fig. 1b and 4a have straight segments from 12 to 14 mA and from 4 to 2 mA in both sweeps, which is what a 2 mA step gives. Fig. 1c runs to 25 mA with 1 mA segments, and Fig. 4d covers only 4 mA with a fine step. The stated step does not describe all of the figures, and it sets the resolution of eta.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c, 4a, 4d against Sec. 2, p. 3
- **Would settle it:** The current list and dwell time for each figure, or data markers on the curves.
- **Summary:** The stated range and step fit some panels; Figs. 1b and 4a look like 2 mA steps, and other panels use other ranges.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
