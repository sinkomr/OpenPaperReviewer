# Group F: Logic

### F-01: XNOR operation

**Claim (verbatim).** "by employing the active-field dependence of the SDE, a two-input exclusive-NOR (XNOR) logic gate operation is demonstrated" (Abstract; Fig. 5c)

**Internal evidence.** Fig. 5c shows all four input combinations over three field periods, with R ≈ 0 or 30 mΩ matching the truth table. It follows from a diode odd in B (Fig. 3c). Input A is an external magnet field switched every 40 s, input B a ±230 µA current 5–10 µA below the onset Ic of about 0.235–0.240 mA, and the output is V/I computed from a µV signal.

**Literature.** Ref. [16] implements XOR with a junction diode [C-006].

**Alternatives.** None needed for the truth table itself.

**Standard practice.** Error rate, operating margin and repetition count (P-14).

**Strongest reading.** A proof-of-principle truth table with field and current inputs at 1.7 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** The truth table is realized as a proof of principle.

### F-02: logic level definition

**Check.** Text (p. 7) says 50 mT and −50 mT are '0' and '1' respectively; Fig. 5c and the input–output description use +50 mT = '1'. Taken literally the text gives XOR. The text also points to Fig. 5a for the field trace, which is in Fig. 5c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Correct the sentence.
- **Summary:** The text swaps the levels relative to the figure.

### F-03: field period

**Check.** Fig. 5c and its trace show +50 mT for 0–40 s and −50 mT for 40–80 s: period 80 s, half-period 40 s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Correct text and caption.
- **Summary:** The period is 80 s.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
