# Group B: Mo current-voltage behaviour in the closed-cycle refrigerator

Sources used in this group: C-001 (Wu et al., arXiv:2103.15809, full text), C-002 (Nadeem, arXiv:2301.13564, full text).

Reading of Fig. 4a (CCR, Mo, 4.5 K), from the panel at 300 dpi, enlarged. The x axis gives 25.15 px per mA. Forward sweep (green, −20 → +20 mA): V leaves zero at +12.1 mA; V returns to zero at −2.0 mA. Backward sweep (orange, +20 → −20 mA): V leaves zero at −12.0 mA; V returns to zero at +2.1 mA. Reading uncertainty ±0.4 mA (one line width). The loop is point-symmetric: the backward trace is the forward trace turned through 180° about the origin. Fig. 1b and Fig. 2b show the same trace (same −4 mA kink and +12 mA jump); Fig. 1c at T = 4 K gives the same picture at each field.

### B-01: Definition of a superconducting diode effect

**Check.** The statement matches C-002 ("a SDE occurs when Ic+ ≠ Ic−") and C-001 ("For reciprocal transport ... there should be no difference between Ic+ vs. |Ic-| or Ir+ vs. |Ir-|"). It is the definition the paper's own measurements should be held to in B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The definition agrees with the opened review and with the diode paper C-001.

### B-02: Hysteresis in the CCR

**Claim (verbatim).** "Below Tc, the I-V characteristics show pronounced hysteresis" (Sec. 3.1, p. 4)

**Internal evidence.** Fig. 1b, 2b, 4a and 4c show a switching current of about 12 mA and a return current of about 2 mA on every sweep leg: the voltage appears at +12.1 mA going up and disappears at +2.1 mA going down (Fig. 4a), a ratio I_r/I_sw ≈ 0.17. This is a large hysteresis, shown in the paper's own data, and consistent in Fig. 1c at all fields. Fig. 1b, 2b and 4a appear to be the same trace replotted (P-18), so the CCR evidence is one measurement at 4.5 K plus Fig. 1c at 4 K.

**Literature.** Hysteretic I-V curves of superconducting films are an established feature (C-005, abstract: hot-spot formation "is the dominant cause of the hysteresis observed in the I-V characteristics at low temperatures").

**Alternatives.** Not needed for an observation.

**Standard practice.** Shown with the traces overlaid (done).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 1b–c
- **Summary:** Switching near 12 mA and return near 2 mA on every sweep leg, read from Fig. 4a.

### B-03: Polarity dependence of the switching currents

**Claim (verbatim).** "In particular, the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response." (Sec. 3.1, p. 4; Abstract: "Pronounced current-direction asymmetry ... observed")

**Internal evidence.** From Fig. 4a the superconducting-to-resistive switching currents are +12.1 mA (positive polarity, forward leg) and −12.0 mA (negative polarity, backward leg), both ±0.4 mA, so I_c+ − |I_c−| = 0.1 ± 0.6 mA. The nonreciprocity parameter in its standard form is (I_c+ − |I_c−|)/(I_c+ + |I_c−|) = 0.1/24.1 = 0.004 ± 0.023. The return currents are +2.1 mA and −2.0 mA, ratio difference 0.02 ± 0.14. The same holds in Fig. 1c (re-read in Phase 7 from the pixel positions of each trace, ±0.4 mA): at 0 T, +17.0 and −17.0 mA; at 0.5 T, +12.0 and −12.0 mA; the parameter is 0.00 ± 0.02 at both fields (an earlier reading of −13.1 mA at 0.5 T was the 0.4 T trace). The paper's own text (p. 8) says "Since P = I²R is independent of the sign of current, Joule heating alone does not produce a larger power for positive current than for negative current", which anticipates a symmetric response. What differs is the two sweep legs: on the forward leg V is zero from −2 to +12 mA, on the backward leg from −12 to +2 mA. A single leg (Fig. 2b shows only the forward leg) therefore looks one-sided, with a sharp jump at +12 mA and a smooth return at −2 mA. That is hysteresis (B-02), not a difference between polarities; the figure legends name the two traces "forward" and "backward" (Fig. 1b, 4a).

**Literature.** The standard comparison is between I_c+ and |I_c−|, and between I_r+ and |I_r−| (C-001: "For reciprocal transport ... there should be no difference between Ic+ vs. |Ic-| or Ir+ vs. |Ir-|"; C-002: "a SDE occurs when Ic+ ≠ Ic−"). C-001 also describes the protocol of sweeping from zero in each polarity and doing both sweep orders; with the paper's sweep +20 → −20 mA and its reverse, the two switching events are each reached from a superconducting state, so the comparison above is legitimate.

**Alternatives.** The authors may mean by "current-direction asymmetry" the difference between the forward and backward traces (the legends call the traces "I+ (forward)" and "I- (backward)", Eq. 1 on p. 8 is built from one negative-to-positive sweep, and p. 8 speaks of "the observed separation of the positive and negative branches"). That reading is what the data show, and it is hysteresis (B-02); but the claim as written does not say it. The text says the switching currents "differ between the two current polarities", calls the result "nonreciprocal" (p. 4), defines the diode signal in the introduction as "Ic+ ≠ Ic-" (p. 1) and states in the Abstract that SDEs "are characterized by direction-dependent critical currents". The paper itself concedes on p. 8 that the response is not "direct evidence that the intrinsic critical current differs between the two current polarities"; that concession does not rescue the sentence on p. 4, which asserts a difference between polarities. A second caution: in this protocol the polarity of the switching event and the sweep direction are the same variable (positive switching is always reached on the forward leg, negative switching on the backward leg), so equal switching currents mean that a polarity effect and a sweep-direction effect cancel or are both absent; an exact cancellation would need a coincidence, and the Fig. 1c series, where the equality holds at each of the five fields I could separate (0, 0.1, 0.3, 0.4, 0.5 T), makes it unlikely.

**Standard practice.** A polarity-asymmetry claim needs I_c+ and |I_c−| with uncertainties, reproducible under reversed sweep order, and in a field a reversal test (P-23, P-24). Neither is given.

**Strongest reading.** In the CCR the I-V loop is large, hysteretic and symmetric under I → −I with the sweep reversed; the polarity difference of the switching currents is zero within ±0.03 (relative) in Fig. 4a, 4c and Fig. 1c (0 and 0.5 T). No narrower form of "current-direction asymmetry" stands.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 1b, Fig. 1c, p. 8 text on P = I²R; C-001; C-002
- **Would settle it:** the raw I-V data of both sweep legs with I_c+, |I_c−|, I_r+, |I_r−| and uncertainties, and the same from sweeps started at zero in each polarity.
- **Summary:** Fig. 4a gives I_c+ = 12.1 and |I_c−| = 12.0 mA, equal within ±0.6 mA; the asymmetry is between sweep legs.

### B-04: Hysteresis persists in a field

**Check.** Fig. 1c (T = 4 K) shows hysteresis at all fields from 0 to 0.5 T: switching at about 17.0 mA falling to about 12.0 mA, return about 2–3 mA at all fields (±0.5 mA). The statement holds. The field source, orientation and sign are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c shows the loop at each field from 0 to 0.5 T.

### B-05: Field-dependent nonreciprocal response

**Claim (verbatim).** "with the polarity asymmetry persisting and evolving with field, indicating a field-dependent nonreciprocal transport response" (Fig. 1 caption, p. 4)

**Internal evidence.** In Fig. 1c the switching currents of the two polarities at 0 T are +17.0 and −17.0 mA, and at 0.5 T +12.0 and −12.0 mA, each ±0.4 mA (read from the pixel positions of the traces in Phase 7). The parameter (I_c+ − |I_c−|)/(I_c+ + |I_c−|) is 0.00 ± 0.02 at both fields. No change with field is resolved; no plot of an asymmetry against field is given. Only positive fields are shown, and the first-order test for a field-induced diode effect, that the signal changes sign when B → −B, is not made (P-24; C-002, which says η "changes its sign when the polarity of magnetic field (B) is reversed"). The curves of different fields differ chiefly by a common shift of the switching current and have no field-odd component that could be separated.

**Literature.** C-002 for the B-odd criterion.

**Alternatives.** The evolving feature is the field-suppression of I_c (B-06) in both polarities.

**Standard practice.** A field-dependent nonreciprocity is shown by I_c+(B) against |I_c−(B)| and by the reversal B → −B (P-23, P-24).

**Strongest reading.** The suppression of the switching current by field is shown (B-06); a polarity asymmetry and its field dependence are not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1c; C-002
- **Would settle it:** I-V at ±B with I_c+ and |I_c−| plotted against B.
- **Summary:** Fig. 1c shows symmetric switching at 0 T and 0.5 T within ±0.02, and no B → −B test is made.

### B-06: Critical current falls with field

**Check.** Fig. 1c: the switching current falls from about 17.0 mA (0 T) to about 12.0 mA (0.5 T), monotonically through the six curves. The text calls it J_C although the figure shows current and no film geometry is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The switching current falls monotonically with field in Fig. 1c.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-01, B-04), B-03 (C-01, D-04, E-02, F-01)
- Registry changes made in this phase: none
