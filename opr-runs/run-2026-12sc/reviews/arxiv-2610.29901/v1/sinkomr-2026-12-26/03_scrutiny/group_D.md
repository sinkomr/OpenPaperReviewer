# Phase 3: Group D, Matching mechanism and model-data comparison

### D-01: SNAILs act as matching inductors or amplifiers

**Claim (verbatim).** "The elements act either as small-footprint flux-tunable inductors forming an impedance-matching circuit, or ‘active’ amplifier elements which result in amplifier gain." (Abstract; Sec. II B; Sec. IV)

**Internal evidence.** The evidence is that gain profiles are broad and multi-peaked and resemble a coupled-mode calculation with chosen elements (A-02). Nothing measures the auxiliary mode. Two further points weigh against taking it as given. (1) Topology: the three SNAILs are µm apart in one series path (Fig. 1c). Unless the capacitance at the nodes between them is large, they carry one current and act as one inductance. The paper invokes a 'network capacitance' (Sec. II B) but gives no value for it. The series capacitor CM of Fig. 3a is not identified; the only one described is the interdigitated input capacitor, separated from the array by a length of line (Fig. 1b). (2) Scale: the paper assigns LM = 15 nH to the middle SNAIL, inside the array path (Fig. 3a inset), and calls Cp = 8.9 pF the shunting capacitance of the array. A 5.4 GHz mode on 8.9 pF has a total inductance of about 98 pH, which a 15 nH element in series could not be part of. In Ref. [36] the series LC instead sits between source and amplifier [C-001]. Ic is not reported, so the SNAIL's inductance cannot be checked; this shows that the model circuit and the device are not yet connected, not that matching is impossible. No identical-array control was measured.

**Literature.** Ref. [30] attributes scatter in its data to 'ripples in the impedance of the transmission line', which change κ [C-002]. A frequency-dependent environment of this kind is also what Ref. [36] engineers to obtain flat or double-peaked gain [C-001].

**Alternatives.** (a) Line-impedance ripple: Fig. 4 shows horizontal fringes, fixed in frequency and modulating the resonance, spaced about 100–130 MHz (reviewer's reading, ±20 MHz). Adjacent gain maxima in Fig. 6 are about 55–80 MHz apart and outer maxima up to about 160 MHz: the same order, not a one-to-one match. Nothing excludes it. (b) Large coupling κ: not reported. (c) Pump-off reference absorption shaping the on–off difference: not excluded. (d) Spurious on-chip or package modes: not excluded. The Lorentzian single-SNAIL result would argue against (a) but its data, frequency and κ are not shown (C-04).

**Standard practice.** Required: a like-for-like control with identical SNAILs (same resonator and coupling), measured κ, and a calibrated reference (P-7, P-8, P-16, P-17, P-18).

**Defence.** The authors can point to the Lorentzian single-SNAIL response, to the fitted flux dependence and to widths above published identical arrays. The first is not shown, the second concerns frequency rather than matching, and the third compares different couplings.

**Strongest reading.** Flux-focused unequal SNAIL arrays were measured with bandwidths of about 100–200 MHz near 17 dB and structured profiles; the division of roles among SNAILs is a proposal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3 inset, Fig. 4, Sec. III; C-002
- **Would settle it:** Fabricate and measure an R = 1 array with identical resonator, coupling and packaging, in the same cooldown setup; absence of broadening there, and its presence in the unequal device across a re-cabled line, would support the mechanism.
- **Summary:** No measurement isolates an auxiliary matching mode from simpler causes of broad, structured gain.

### D-02: Concept demonstrated experimentally

**Claim (verbatim).** "We demonstrate this concept experimentally, operating amplifiers in the three-wave mixing regime." (Sec. IV)

**Internal evidence.** 'This concept' is self impedance matching by some SNAILs (preceding sentence of the conclusions). The devices do amplify in three-wave mixing (Fig. 5) and show broad bands (Fig. 6), but the causal step is the one judged in D-01.

**Literature.** As D-01.

**Alternatives.** As D-01.

**Standard practice.** P-7, P-8, P-11.

**Strongest reading.** Three-wave-mixing amplifiers built on unequal SNAIL arrays were operated, with broad bands at selected points.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV, Fig. 6
- **Would settle it:** The control of D-01.
- **Summary:** Operation and broad gain are shown; self-matching as their cause is not.

### D-03: Model reproduces gain-bandwidths

**Claim (verbatim).** "qualitatively reproduces gain-bandwidths giving confidence in our understanding of these systems" (Abstract)

**Internal evidence.** Fig. 6a overlays the Fig. 3 curve (1.2 Zopt). Widths are similar (about 160 MHz calculated, 180 MHz measured), but the measured maxima are at about ±70 MHz from centre against ±50 MHz calculated, and the data have a central maximum of about 24 dB where theory has a 20 dB dip. The elements LM, CM, Cp, Zopt are not derived from the device.

**Literature.** The curve shape is generic to a two-mode system [C-001].

**Alternatives.** Any second mode near the amplifier mode, including a line resonance, gives such a shape.

**Standard practice.** P-18.

**Strongest reading.** A two-mode model with suitably chosen values produces a width of the same order as observed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3, Fig. 6a
- **Would settle it:** Predict the profile from independently determined circuit values, for each operating point.
- **Summary:** A comparable width is obtained with unexplained element values, so it does not test the understanding.

### D-04: Roll-off matches

**Check.** In Fig. 6a the calculated flanks lie about 1–3 dB below the data in places and the pump and ZLC were chosen for the overlay. 'Matches' holds qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** None
- **Summary:** Flanks agree to a few dB; the limitation on detail is stated.

### D-05: Effect robust to implementation

**Claim (verbatim).** "This is further evidence that this effect is relatively robust to the details of implementation" (Sec. III B, p. 8)

**Internal evidence.** One gain curve (red, about 100 MHz) from the (3,1,1) device is shown, with no model curve, NVR, κ or control. That device differs in β (3 against 0.46) and operating point.

**Literature.** No outside source needed.

**Alternatives.** As D-01.

**Standard practice.** P-7, P-13.

**Strongest reading.** A second device also shows about 100 MHz at one bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6c
- **Would settle it:** The same control for the second design.
- **Summary:** One flat ~100 MHz curve without a control does not show the effect in the second device.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
