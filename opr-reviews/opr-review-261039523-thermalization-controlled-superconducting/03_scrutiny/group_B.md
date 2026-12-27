# Group B: Mo transport in the closed-cycle refrigerator

Re-read: §2 (sweep protocol), §3.1, Fig. 1(b,c) and Fig. 4(a) (rendered at 250 dpi), Fig. 2(b), Eq. 1 and its definitions (p. 8).

Values read from the figures (resolution limited by the stated 1 mA step): in Fig. 1(b)/4(a) at 4.5 K, the forward sweep (I+, −20 → +20 mA) returns to zero voltage near −2 mA and switches to the resistive branch near +12.5 mA; the backward sweep (I−, +20 → −20 mA) returns to zero near +2 mA and switches near −12.5 to −13 mA. The resistive branch has slope ≈ 7.5 Ω, matching the normal-state resistance in Fig. 1(a). In Fig. 1(c) at 4 K both sweeps appear: switching at ≈ ±17 mA at 0 T, decreasing symmetrically to ≈ ±13 mA at 0.5 T, with returns near ±3 mA. Fig. 1(b) and Fig. 4(a) appear to be the same measurement, and Fig. 2(b) replots its forward branch; the paper does not say so (P-11).

### B-01: Pronounced hysteresis below Tc

**Check.** Figs. 1(b), 1(c) and 4(a) show large hysteresis: switching near ±12.5 mA (4.5 K) or ±17 mA (4 K) and return near ±2–3 mA. Hysteretic I-V curves of this kind are common in superconducting films and junctions. The observation is plain in the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Pronounced current-direction asymmetry in the CCR

**Claim (verbatim).** "Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR)." (Abstract)

**Internal evidence.** What the figures show is a difference between the two sweep directions, not between the two current polarities. Within one sweep, the current at which the film leaves the zero-voltage state (≈ +12.5 mA on the forward sweep) is much larger than the current at which it re-enters it (≈ −2 mA). Reversing the sweep gives the mirror image (≈ −12.5 to −13 mA and ≈ +2 mA). Taken together, the loop is point-symmetric under I → −I: the switching currents for positive and negative current agree within about one 1 mA step, and so do the return currents. Fig. 1(c) shows the same symmetry at every field. The paper's own measure, η (Eq. 1), compares the switching current with the return current of a single sweep (p. 8), so η = 0.71 measures hysteresis (C-03). Recomputed from the figure with the standard definition, η_SDE = (Ic+ − abs(Ic−))/(Ic+ + abs(Ic−)) ≈ (12.5 − 12.5 to 13)/25 ≈ 0 to −0.02, with an uncertainty of about ±0.04 from the step size.

**Literature.** In the SDE literature, the diode effect is a difference between the critical currents for opposite current directions, Ic+ ≠ Ic− [C-003, C-004]. Return (retrapping) currents measured coming back from the normal state are treated separately, and their low values are "often attributed to self-heating when the film is in the normal state" [C-005]. Heating-induced hysteresis in superconducting film I-V curves is long established [C-006].

**Alternatives.** None needed for the narrower reading: hysteresis is directly visible.

**Standard practice.** Compare switching currents measured from the superconducting state in both polarities, over repeated sweeps and in both field polarities (P-41–P-43). The data to do so are in Figs. 1(b,c) and 4(a), and they show no polarity difference.

**Strongest reading.** The CCR I-V curves are strongly hysteretic. In the standard sense of the term, they show no current-direction (polarity) asymmetry within the 1 mA resolution. The "asymmetry" is the difference between sweep-up and sweep-down branches.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(b), 1(c), 4(a); p. 8 definition of IC+ and IC−; C-004; C-005
- **Would settle it:** Switching currents for +I and −I, each measured by sweeping from zero in the superconducting state, repeated many times, with their distribution.

### B-03: Switching currents differ between current polarities

**Claim (verbatim).** "In particular, the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response." (§3.1, p. 4)

**Internal evidence.** As read above, the superconducting-to-resistive switching occurs at ≈ +12.5 mA (forward sweep) and ≈ −12.5 to −13 mA (backward sweep) in Fig. 1(b)/4(a). At 4 K (Fig. 1(c)), it occurs at ≈ ±17 mA at 0 T and stays symmetric as the field rises to 0.5 T. The switching currents for the two polarities therefore agree within the step resolution. What differs is the switching current versus the return current, which belong to different sweep directions (one branch starts from the superconducting state, the other from the resistive state).

**Literature.** "Nonreciprocal" in the SDE sense needs Ic+ ≠ Ic− [C-004]; a polarity-symmetric hysteresis loop is not nonreciprocal [C-005].

**Alternatives.** If "polarity" is read as "sweep direction", the statement describes hysteresis (B-01), and "nonreciprocal" is then a mislabel.

**Standard practice.** P-41, P-42.

**Strongest reading.** The switching current differs from the return current; it does not differ between the two current polarities.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Fig. 1(c), Fig. 4(a); p. 8 definitions; C-004
- **Would settle it:** A table of Ic+ and abs(Ic−) from repeated zero-start sweeps at each temperature and field.

### B-04: Jc decreases with field

**Check.** In Fig. 1(c) the switching current falls from ≈ 17 mA at 0 T to ≈ 13 mA at 0.5 T, monotonically, for both polarities. "Critical current JC" is a current (in A); no current density can be formed because the sample width is not given (P-17). The voltage criterion and field orientation are unstated (P-21). The trend itself is plain and expected.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Field-dependent nonreciprocal response

**Claim (verbatim).** "The I+ and I- branches remain distinct over the measured magnetic-field range, with the polarity asymmetry persisting and evolving with field, indicating a field-dependent nonreciprocal transport response." (Fig. 1(c) caption, p. 4)

**Internal evidence.** Fig. 1(c) shows both sweeps at each field. At every field, the switching currents on the positive and negative sides are equal in magnitude within the plot resolution (≈ ±17 mA at 0 T to ≈ ±13 mA at 0.5 T), and the return currents are near ±3 mA. The branches are distinct because of hysteresis, and the hysteresis narrows as the field lowers the switching current. No polarity asymmetry is visible. Only positive fields were applied, so the B-odd test that defines a field-induced diode effect [C-003] was not made (P-43).

**Literature.** C-003, C-004 (diode efficiency reverses sign with field polarity in the field-induced SDE).

**Alternatives.** Not applicable.

**Standard practice.** Both field polarities, with switching currents compared at ±B (P-43).

**Strongest reading.** Hysteresis persists up to 0.5 T and narrows with field; the response is polarity-symmetric at each field.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Ic+ and abs(Ic−) at +B and −B.

### B-06: Hysteresis and asymmetry indicate weak or inhomogeneous regions

**Claim (verbatim).** "The simultaneous observation of hysteresis and current-direction asymmetry indicates that the superconducting transport is nonlinear and may involve weakly coupled or spatially inhomogeneous superconducting regions." (§3.1, p. 4)

**Internal evidence.** Nonlinear transport is trivially true of a switching I-V. The inference to weak links rests on the "asymmetry", which is hysteresis (B-03). Hysteresis alone does not point to weak links: a uniform film with a heating-maintained normal region gives the same switching/retrapping hysteresis [C-006]. The paper itself later attributes the effect to heating (p. 8). The resistive branch in the CCR follows the full normal-state resistance (≈ 7.5 Ω) right after switching, with no intermediate steps that would suggest a network of distinct weak links.

**Alternatives.** Hotspot (self-heating) hysteresis in a homogeneous film [C-006]; not excluded.

**Standard practice.** To argue weak links one would look for Fraunhofer-like field dependence, Shapiro steps or multiple voltage steps; none shown.

**Strongest reading.** The transport is hysteretic and nonlinear; the "may involve" weak-link statement is untested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1(b); p. 8; C-006
- **Would settle it:** Microwave (Shapiro-step) response or low-field critical-current modulation to test for Josephson coupling.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (E-04, F-02), B-03 (B-06, D-02)
- Registry changes made in this phase: none
