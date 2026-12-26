# Phase 3: Group D

### D-01: Joule power is even in current

**Check.** I²R has no sign dependence for a given R; correct as written. It does not exclude thermoelectric (Peltier) heating at contacts, which is odd in current, but the claim says "Joule heating alone".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.2.4
- **Summary:** Elementary and correct.

### D-02: Self-heating as origin of hysteresis

**Claim (verbatim).** "This difference between switching and retrapping conditions provides a natural origin for the observed hysteresis." (§3.2.4)

**Internal evidence.** Retrapping near 2 mA with switching near 12 mA in Fig. 4a. No sweep-rate, pulsed or thermometry test.

**Literature.** Electron heating after switching is an established cause of switching/retrapping hysteresis in proximity junctions [C-002]. Refs. [32], [33] were not opened [C-008, C-009].

**Alternatives.** Underdamped-junction dynamics or trapped vortices can also give hysteresis; lateral films have small capacitance, favouring heating.

**Standard practice.** Pulsed I–V or bath-temperature dependence of the retrapping current (P-16).

**Strongest reading.** Self-heating is a plausible and likely origin, offered as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 4a
- **Summary:** Offered as a natural origin, consistent with established work.

### D-03: Environment dependence is electrothermal

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract)

**Internal evidence.** The dependence is between Figs. 4a and 4b. R_N differs by about 2.7 times and the switching current by 3 times (see C-01, C-02). No temperature at the sample, sweep rate or power-dependence data are given. Retrapping current changes only from about 2 to 3 mA; for a fixed thermal conductance a retrapping current scaling as R_N^-1/2 would by itself give 2 × √(7.3/2.7) ≈ 3.3 mA (a rough estimate assuming a uniform hot state), so no better cooling is needed to explain it.

**Literature.** Heating-induced hysteresis is established [C-002]; that does not show that this comparison isolates cooling.

**Alternatives.** Changed device or wiring between measurements; different actual temperature; different sweep timing. None excluded.

**Standard practice.** Controlled variation of one thermal parameter on an unchanged device (P-16, P-17).

**Strongest reading.** Hysteresis in the CCR is plausibly thermal; that cooling caused the difference between systems is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 4a, 4b; C-002
- **Would settle it:** Same mounted device, same R_N, with exchange-gas pressure varied in one cryostat.
- **Summary:** The two measurements differ in more than cooling, so the attribution is not established.

### D-04: Asymmetry from relaxation and sweep history

**Claim (verbatim).** "the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract)

**Internal evidence.** There is no polarity asymmetry to explain (B-02). Within one sweep, the two sides differ because one is switching and the other retrapping, which is sweep history; relaxation time and boundary conditions are not varied or measured.

**Literature.** Hysteresis: [C-002].

**Alternatives.** None needed beyond ordinary hysteresis.

**Standard practice.** Sweep-rate dependence (P-16).

**Strongest reading.** The two sides of a single sweep differ because of sweep history.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 4a; C-002
- **Would settle it:** Sweep-rate and reversed-sweep study with a stated definition of asymmetry.
- **Summary:** Sweep history explains the one-sweep difference; it is hysteresis, not polarity asymmetry.

### D-05: Return always at lower current

**Check.** "Always" is stated as a general rule; underheated or overdamped cases show no hysteresis, where the two currents are equal (Fig. 4d shows no loop). In the CCR data the return current is lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: §3.2.4; C-002
- **Would settle it:** Wording: "can yield".
- **Summary:** Holds when heating or damping produces hysteresis, not always.

### D-06: Diode-like response strongly electrothermal

**Claim (verbatim).** "The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects." (Abstract)

**Internal evidence.** The "asymmetry" suppressed is hysteresis width (C-04). One NbN film, compared under unequal conditions (C-07).

**Literature.** Heating hysteresis is established [C-002].

**Alternatives.** Device change between systems; NbN temperature difference.

**Standard practice.** P-5, P-9.

**Strongest reading.** The apparent diode-like appearance of a single CCR sweep is hysteresis, probably thermal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Figs. 4a–d; C-002
- **Would settle it:** The matched comparison of C-01 and C-07.
- **Summary:** The narrower statement, that the appearance is hysteresis of probably thermal origin, stands.

### D-07: Pronounced asymmetry can emerge from heating

**Claim (verbatim).** "The combined transport measurements on Mo and NbN thin films establish that pronounced current-direction asymmetry can emerge from the interplay between current-induced Joule heating and the thermalization pathway of the measurement environment." (Conclusion)

**Internal evidence.** Neither film shows unequal switching currents for the two polarities in any figure (B-02, C-06).

**Literature.** Diode efficiency definition [C-001].

**Alternatives.** Ordinary hysteresis.

**Standard practice.** P-14, P-15.

**Strongest reading.** Heating-type hysteresis can look like asymmetry if a single sweep is read as two polarities.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 1c, 4a, 4c; C-001
- **Would settle it:** A measurement showing |Ic+| ≠ |Ic−| that changes with cooling.
- **Summary:** No current-direction asymmetry is present in the data to have emerged.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07
- Registry changes made in this phase: none
