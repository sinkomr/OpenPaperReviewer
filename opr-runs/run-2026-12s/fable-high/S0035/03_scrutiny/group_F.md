# Group F: Optical triggering

### F-01: Light lowers the turn-on voltage by about 70%

**Claim (verbatim).** "Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching." (Abstract 7, PDF only; Fig. 4b, 4c)

**Internal evidence.** Fig. 4c gives median breakover voltages of 70, 54, 32 and 17.5 V in the dark and at 0.74, 6.04 and 70 µW, over 6 or 7 points each; the boxes for neighbouring powers do not overlap. The reduction at 70 µW is (70 - 17.5)/70 = 75%; from the single device of Fig. 4b it is (72 - 23)/72 = 68%. At 0.74 µW it is 23% and at 6.04 µW 54%. "Approximately 70%" is therefore right at the highest power, which the abstract does not name. The effect is not laser heating in disguise: at CG = 0 V heating raises the breakover voltage (C-06), while light lowers it. The spot size is given as 0.1 µm in the caption and about 1 µm in the Methods; only the latter is physically possible at 532 nm with the stated objective, and neither says how power at the sample was measured.

**Literature.** None needed for the observation.

**Alternatives.** A drift of the device between sweeps would have to follow the power order by chance; the separation of the boxes makes that unlikely, though the order of the measurements and a repeat of the dark curve are not given.

**Standard practice.** A control with the spot away from J2, and the dark curve repeated at the end, would be good to have (P-6); they are optional for this claim.

**Strongest reading.** The claim as written, at 70 µW.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c
- **Summary:** Median breakover falls from 70 V in the dark to 17.5 V at 70 µW, a 75% reduction, with non-overlapping boxes at each power.

### F-02: Light triggers switching by avalanche photomultiplication

**Claim (verbatim).** "Illumination at the reverse-bias junction (J2) with a 532 nm laser triggers the OFF-to-ON transition via avalanche photomultiplication." (p. 9)

**Internal evidence.** What is shown is that the breakover point of a current sweep moves to lower voltage under steady illumination (F-01). A transition caused by light at fixed bias is not shown. No photocurrent gain is measured. The paper also states the opposite mechanism: light narrows the depletion region so that the index n falls (p. 9), and the conclusion says optical triggering works by "suppressing avalanche strength through photocarrier generation" (p. 11). No curve is shown with the spot placed on another junction or inside a band, so the effect is not shown to be specific to J2.

**Literature.** None cited.

**Alternatives.** Photogenerated carriers add to the current through the blocking junction; if snapback needs a fixed current (D-02), added photocurrent reaches it at lower voltage with no multiplication at all. This simpler account fits Fig. 4 and the gate result alike.

**Standard practice.** A measured gain above unity near breakdown, and a position-dependent control (P-6, P-8).

**Strongest reading.** Steady illumination lowers the breakover voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-10
- **Basis:** paper: Fig. 4, pp. 9 and 11
- **Would settle it:** Photocurrent gain against bias, and breakover voltage against spot position along the channel.
- **Summary:** Light lowers breakover, but no gain is measured, the paper states two opposite mechanisms, and added photocurrent alone would explain the shift.

### F-03: Threefold fall of the ionization coefficient under light

**Check.** No fit or data under illumination are shown in the main text, and the text moves between "impact ionization coefficient" and "impact ionization index n" for the quantity. The dark value it would be compared with is not tied to a device (C-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** The ln(1-1/M) plots in the dark and at 0.74 µW for one device.
- **Summary:** The reduction of n under light is stated without data in the main text.

### F-04: The on-state voltage falls with optical power

**Claim (verbatim).** "The forward ON-state voltage (V) also decreases with increasing optical power due to excess carrier injection and barrier screening (Fig. 4d)." (p. 9; Fig. 4b, 4d)

**Internal evidence.** Fig. 4b has the conducting branch at 32.3, 22.9, 14.9 and 7.6 V for dark, 0.74, 6.04 and 70 µW, a monotonic fall; Fig. 4d shows the same ordering. The two panels differ in value: at 0.1 µA Fig. 4d reads 35.8, 27.2, 19.8 and 9.0 V against 33.0, 23.6, 15.6 and 8.3 V on the curves of Fig. 4b, a difference of up to 4 V that the paper does not explain. The cause given is not tested. A dark on-state of 32 V is itself hard to place in the picture of two forward-biased junctions (C-09).

**Literature.** None cited.

**Alternatives.** If the on-state voltage is a sustaining voltage across a junction still in breakdown, photocarriers would lower it too.

**Standard practice.** One definition of on-state voltage across panels (P-18).

**Strongest reading.** The conducting-branch voltage falls monotonically with optical power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4d
- **Would settle it:** The definition of on-state voltage used in Fig. 4d, and a statement of whether 4b and 4d are the same device.
- **Summary:** The on-state voltage falls with power in both panels; the stated cause is untested and the two panels differ by up to 4 V.

### F-05: Contactless, isolated, fast switching

**Check.** No switching time is measured anywhere: the sweeps take seconds and the pulses are milliseconds long. Electrical isolation of an optical trigger follows from its nature, but a light-triggered transition at fixed bias is not shown (F-02). "Fast" has no evidence behind it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11, Methods p. 12
- **Would settle it:** The turn-on delay after a light pulse at fixed bias.
- **Summary:** No switching-time measurement or light-pulse trigger is reported.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
