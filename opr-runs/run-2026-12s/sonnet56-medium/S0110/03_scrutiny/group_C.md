# Phase 3: Group C

### C-01: More symmetric response in the 14 T system

**Claim (verbatim).** "In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization." (Abstract; Fig. 4a,b)

**Internal evidence.** In Fig. 4b switching is about ±4 mA and retrapping about ∓3 mA, so the two sweeps nearly overlap: hysteresis is much smaller than in Fig. 4a. Polarity symmetry is the same in both (see B-02). The slope V(20 mA)/I is about 2.7 Ω in 4b against 7.3 Ω in 4a (R(T), Fig. 1a: about 7.5 Ω), and switching is three times lower, although 4.5 K is quoted for both.

**Literature.** Not a literature question.

**Alternatives.** A change of device state (contacts, voltage taps, degradation, current path or temperature) would change R_N and Ic. In the zero-voltage state the film dissipates essentially nothing, so better cooling should not lower the switching current; contact heating could, but that is not examined.

**Standard practice.** Same R(T) and R_N checked in both systems; thermometry at the sample (P-17).

**Strongest reading.** In the 14 T measurement the hysteresis loop is much narrower. Neither measurement shows polarity asymmetry, and the two are not shown to be the same device state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 4a, 4b
- **Would settle it:** R(T) and R_N of the film measured in both systems with the same taps, then both sweeps repeated in each.
- **Summary:** Hysteresis is smaller in 4b; "more symmetric" in polarity is not shown, and R_N differs.

### C-02: Same electrical configuration for Mo

**Check.** Normal-state slope is about 7.3 Ω (Fig. 4a) against 2.7 Ω (Fig. 4b). A configuration with the same film and taps should give nearly the same normal resistance at these temperatures. Either the configuration, the film or a plot scale differs; the paper does not say which. §2 names the same instruments and four-probe scheme in both systems; that does not fix tap positions or sample state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 4a, 4b
- **Would settle it:** R(T) from both systems on one graph, with contact layout.
- **Summary:** Fig. 4a and 4b normal-state resistances differ by about 2.7 times.

### C-03: Identical electrical conditions for NbN

**Check.** Fig. 4c spans ±20 mA at 10 K with two sweeps; Fig. 4d spans ±4 mA at 12 K with one sweep (P-11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** NbN loops at the same temperature, range, step and sweep rate in both systems.
- **Summary:** Current range, temperature and number of sweeps differ between 4c and 4d.

### C-04: Mo diode parameter 0.71 and 0.16

**Claim (verbatim).** "For the 128 nm thick Mo film 𝜂 decreases from 0.71 in the CCR to 0.16 in the 14 T cryogenic system." (§3.2.4, Eq. 1)

**Internal evidence.** The paper defines IC+ as superconducting-to-normal and IC− as normal-to-superconducting within one upward sweep. With Fig. 4a, (12 − 2)/(12 + 2) = 0.71: the number is reproduced exactly and is a switching–retrapping contrast. With Fig. 4b, (4 − 3)/(4 + 3) = 0.14 (0.16 within reading error). Using the switching currents of both polarities instead: (12 − 12)/24 = 0 in 4a and (4 − 4)/8 = 0 in 4b, to about ±0.03 and ±0.09 for ±0.5 mA readings.

**Literature.** The accepted diode efficiency uses the critical currents of opposite directions [C-001].

**Alternatives.** Not applicable: the quantity itself is mislabelled.

**Standard practice.** Uncertainty: for a 1 mA step, about ±0.06 (CCR) and ±0.1 (14 T) on the paper's own ratio (P-3, P-14); none given.

**Strongest reading.** The numbers measure how wide the hysteresis loop is relative to the switching current.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §3.2.4, Eq. 1, Figs. 4a, 4b; C-001
- **Would settle it:** Recompute η from |Ic+| and |Ic−|; report the hysteresis ratio under its own name.
- **Summary:** η compares switching with retrapping; the polarity-based value from the same figures is zero.

### C-05: Percentage reduction

**Check.** (0.71 − 0.16)/0.71 = 77.5 %; 0.71/0.16 = 4.4. The arithmetic follows; the meaning is judged in C-04, and 0.16 carries about ±0.1 so the factor is very uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.2.4
- **Summary:** The arithmetic is correct.

### C-06: NbN nonreciprocity in the CCR

**Claim (verbatim).** "At T = 10 K, the NbN film exhibits hysteretic and nonreciprocal I-V characteristics in the CCR" (§3.2.4, Fig. 4c)

**Internal evidence.** Forward sweep: zero from −1.2 to +11.5 mA; backward: +1.2 to −12.1 mA. The traces mirror each other within about 0.6 mA, under one data step. The quoted η = 0.84 is again switching against retrapping: (11.5 − 1)/(11.5 + 1) = 0.84.

**Literature.** As for B-02 [C-001].

**Alternatives.** Hysteresis accounts for it. A 0.6 mA difference in switching magnitude is below the step.

**Standard practice.** Repeated switching statistics for both polarities (P-13, P-15).

**Strongest reading.** Hysteretic, with no resolved polarity asymmetry.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4c, §3.2.4; C-001
- **Would settle it:** |Ic+| and |Ic−| with repeats at a finer step.
- **Summary:** NbN is hysteretic but its two sweeps mirror each other.

### C-07: NbN response vanishes in the 14 T system

**Claim (verbatim).** "the diode-like response vanishes entirely in NbN thin film under the 14 T cryogenic measurement conditions." (§3.2.4, Fig. 4d)

**Internal evidence.** Fig. 4d is one trace at 12 K over ±4 mA, smooth and without a sharp switch. At 4 mA it reaches about 0.06 V (V/I ≈ 15 Ω), well below the ≈ 65 Ω slope of Fig. 4c, so a switch at higher current is not excluded (Fig. 4c switches near 12 mA). No loop and no second sweep are shown, so neither hysteresis nor Eq. 1 can be evaluated. The text gives η = 0.

**Literature.** Not a literature question.

**Alternatives.** At 2 K higher temperature the film may be near or in its resistive transition, where hysteresis disappears regardless of cooling. NbN Tc is not given. Current stays five times lower than in 4c.

**Standard practice.** Same temperature, range and sweeps (P-17).

**Strongest reading.** The 12 K trace looks odd-symmetric over ±4 mA.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** NbN loops at 10 K, ±20 mA, both directions, in the 14 T system.
- **Summary:** The 14 T trace differs in temperature, current range and sweep content, so no suppression is shown.

### C-08: NbN as weak-link-free control

**Check.** No NbN growth, structure, oxide or grain data are given (P-5). Sputtered films can be granular without surface oxide, so absence of weak links is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2, §3.2.4
- **Would settle it:** Structure and R(T) characterization of the NbN film.
- **Summary:** The premise of the control is not characterized.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-07
- Registry changes made in this phase: none
