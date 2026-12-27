# Group D: Field-free switching and logic

### D-01: Deterministic field-free switching

**Claim (verbatim).** "current pulses drive deterministic field-free switching of the perpendicular magnetization with a clockwise polarity" (p12)

**Internal evidence.** Fig. 4c shows Rxy jumping between about +26 and −26 Ω at zero field. Two features are not explained. The saturated anomalous Hall signal of the gated-device loops is about ±16 Ω (Fig. 3d,e) and ±20 Ω (ED Fig. 10), smaller than the switched levels. At ±2.8 mA, the largest current, Rxy returns to intermediate values (about +6, −6, +12 Ω). The Fig. 4d loop starts from −14 Ω.

**Alternatives.** A different device with a larger Hall signal or an offset; heating-assisted multidomain states at 2.8 mA.

**Standard practice.** The field-swept loop of the same device to give the full Rxy, repeated loops, and imaging or several devices (P-7, P-17).

**Defence pass.** The loops of Fig. 4c,d are sharp and bistable between -2 and +2 mA, the sense is fixed by the gate state, and the logic sequence switches as expected at ±2.8 mA through 16 readings (Fig. 4e; Methods p31). That establishes deterministic zero-field switching, which is what the sentence says; it does not say the reversal is complete. The Hall-amplitude mismatch and the partial states at 2.8 mA are notes: the switching fraction is unknown.

**Strongest reading.** As written, for one device; the fraction of the magnetization switched is not established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-e; p31
- **Would settle it:** Anomalous Hall loop of the Fig. 4 device, repeated pulse loops and switching fraction.
- **Summary:** Zero-field reversal set by current sign and repeated in the logic sequence; switching fraction unknown.

### D-02: Critical current

**Claim (verbatim).** "a critical switching current of approximately 2.8 mA, corresponding to a current density of 2.1×106 A/cm2" (p12)

**Internal evidence.** In Fig. 4c the transitions lie between |I| = 2.0 and 2.4 mA. 2.8 mA is the largest current applied. In the +P loop (Fig. 4d) the transitions lie between 2.4 and 2.8 mA, so the authors can read 2.8 mA as the current at which both loops have switched; the sentence, however, is about the -P loop of Fig. 4c. The density follows from 2.8 mA over the 12 µm (p28) × 11 nm SrRuO3 section (2.1×10⁶ A/cm², recomputed), with all current taken to flow in SrRuO3.

**Strongest reading.** Switching begins between 2.0 and 2.4 mA; 2.8 mA is the operating current.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Finer pulse steps and a stated criterion for Ic.
- **Summary:** The Fig. 4c loop switches at 2.0-2.4 mA, not 2.8 mA.

### D-03: Polarity reverses with the ferroelectric state

**Claim (verbatim).** "After switching BFO to the +𝐏 state (with VG = + 2.8 V), the same current-pulse sequence produces a counterclockwise loop (Fig. 4d)." (p12)

**Internal evidence.** Fig. 4c is clockwise and Fig. 4d counterclockwise. Fig. 4e shows the output following the gate state over two gate cycles. What "+P" means physically is judged in C-01.

**Strongest reading.** As written, as an observation on the gate state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-e
- **Summary:** Loop sense differs between gate states and the logic sequence repeats it.

### D-04: XNOR truth table

**Claim (verbatim).** "Sequential application of all four input combinations reproducibly generated the XNOR truth table" (p13)

**Internal evidence.** Fig. 4e: 16 output points over four gate pulses, all matching Fig. 4f, with Rxy about ±22 Ω. Each input combination occurs four times.

**Literature.** Reconfigurable logic including XNOR with voltage-controlled magnon torque through BiFeO3 was reported earlier [C-002]; the paper cites that work but not for this.

**Standard practice.** One device and a short sequence; endurance is not tested, which is optional for a proof of concept.

**Strongest reading.** As written, for one sequence in one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Summary:** All 16 outputs match the truth table.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
