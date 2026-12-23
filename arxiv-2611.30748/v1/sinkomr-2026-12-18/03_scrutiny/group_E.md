# Group E: Temperature

### E-01: With CG > 0, V_BO falls with temperature

**Check.** Fig. 3e (CG = 2 V; about 10 devices per box): V_BO median about 57 V at 21 °C, falling to about 11 V at 160 °C; Fig. 3d: ON-state voltage about 26 V at 20 °C to about 11 V at 160 °C; Fig. 3b: the leakage rises with T. The trend is shown. The room-temperature value at CG = 2 V is about 57 V here but about 27 V in Fig. 2e (CG = 2 V), a factor of about 2 for the same nominal condition, and Fig. 3a shows the RT on-branch at about 19 V against 26 V in Fig. 3d; the sets of devices are not identified. The paper's text says "from 25 °C to 160 °C" while the figures start at 21 °C (cosmetic). The direction of V_BO stands; the absolute values do not agree between figures.

**Added 2026-12-23.** The ON branches of Fig. 3a do not add independent support. Five of the eight coincide with those of Figs. 2a and 2f (D-01). Six of the seven differences between neighbouring temperatures are constant from 0.06 to 0.49 µA: 3.30 V (RT to 40 °C), 3.30 V (60 to 80 °C), 2.00 V (80 to 100 °C), 1.10 V (100 to 120 °C), 1.90 V (120 to 140 °C) and 1.30 V (140 to 160 °C), with a standard deviation of at most 7 mV, about the rounding of the figure's vector coordinates (12 mV). The points of Fig. 3d, captioned as device-to-device statistics, agree within 0.4 V with the Fig. 3a curves read at 0.028 µA, which also accounts for the 19 V against 26 V noted above. The paper does not comment on any of this. The claim judged here is about V_BO, which has its own statistics in Fig. 3e, so the verdict is unchanged; a fall of the ON-state voltage with temperature (p. 9, Fig. 3d) is not independently established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 3e vs Fig. 2e
- **Would settle it:** Identify which devices are in Figs. 2e and 3e and give V_BO at CG = 2 V and room temperature for both.
- **Summary:** V_BO falls with T at CG = 2 V, but the room-temperature value differs by about 2× between Fig. 2e and Fig. 3e.

### E-02: Thermal carriers trigger snapback

**Check.** Using the paper's own numbers, thermally generated carriers should grow by a large factor from 21 to 160 °C: the intrinsic density grows as exp(−Eg/2kT), about 4×10^3 to 1×10^4 for Eg = 1.3–1.5 eV (calculation, assumed gaps), so the explanation is plausible, and Fig. 3b shows the leakage current rising with T. The data do not separate this from higher current gain with T, thermionic injection at contacts or self-heating. The opposite sign at CG = 0 V (C-06) indicates two regimes, which the text explains separately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3e
- **Summary:** Rising leakage with T is shown; thermal-carrier triggering is plausible but not isolated.

### E-03: Stable operation up to 160 °C

**Check.** Fig. 3 shows I–V curves up to 160 °C at CG = 2 V from one temperature series; V_BO falls from about 57 V to about 11 V, an 80 % loss of blocking voltage. No repeated sweeps at 160 °C, no return to room temperature, no cycling or time-dependence are shown. "continues to operate ... up to 160 °C" is supported; "stably", "thermal resilience" and "electrical robustness" are not tested, and the blocking capability itself degrades.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3e
- **Would settle it:** Repeated sweeps at 160 °C and after cooling.
- **Summary:** Switching is seen up to 160 °C; stability is not tested and V_BO drops by about 80 %.

### E-04: V_BO precisely tunable by temperature

**Check.** In Fig. 3e the device-to-device spread at 21 °C (about 45–69 V) is as large as the shift between 21 and 40 °C (about 57 to 45 V), so a given temperature does not set V_BO to better than about ±10 V. "Precisely" is not supported by these data; a trend is.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** V_BO against T on one device with repeat runs.
- **Summary:** The spread at fixed T equals the shift over 20 K, so "precisely" is not shown.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, G-06)
- Registry changes made in this phase: none
