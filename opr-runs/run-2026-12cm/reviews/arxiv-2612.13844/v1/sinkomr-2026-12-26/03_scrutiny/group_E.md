# Group E: Transistor and retention

### E-01: Memory operation in a FeFET

**Claim (verbatim).** "demonstrate memory operation in a ferroelectric field-effect transistor" (Abstract; Fig. 4)

**Internal evidence.** P2 shows bottom-gate hysteresis (Fig. 4b) and about 18 write cycles between two resistance states read for about 24 s each (Fig. 4c), at 1.5 K.

**Literature.** Graphene-sensed FeFET read-out is established [C-007, C-004].

**Alternatives.** Charge trapping is unlikely: the peak separation matches KPFM and shifts are abrupt.

**Standard practice.** Retention and endurance are limited; the text reports spontaneous reversal after hours. The abstract does not say the transistor data are at 1.5 K.

**Strongest reading.** Short-term two-state memory operation at 1.5 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** Repeated write and read is shown; temperature and retention limits are in the body.

### E-02: Poling-voltage switching points

**Claim (verbatim).** "When the poling voltage is stepped up, the resistance peak shifts back from right to left at −0.41 V (Fig. 4e). The abrupt changes between the two resistance peaks support the ferroelectric origin" (p. 9; Fig. 4d,e)

**Internal evidence.** Switches appear at -1.11 V stepping down and -0.41 V stepping up. Methods: each step ramps to the poling value and back to 0 V. In the upward series every earlier step (for example -0.6 V) also returned to 0 V and stayed -P. A step to -0.41 V applies no voltage that earlier steps had not, so it cannot itself be a field threshold. A loop shifted by a built-in field does not help, because 0 V lies beyond -0.41 V in the upward direction. Fig. 4e shows -P persisting up to that step. The change is better explained by time- or history-dependent depinning, as in Fig. 4f,g.

**Literature.** Not needed: this follows from the stated protocol.

**Alternatives.** Stochastic depinning toward the preferred +P state explains the upward switch. If the actual sequence differed from Methods, the reading would change.

**Standard practice.** Repeated loops giving a spread of switching voltages (P-9, P-19).

**Strongest reading.** Abrupt two-state switching is shown; -0.41 V is not a measured coercive voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-g; Methods, Transport measurements
- **Would settle it:** Repeat the upward series several times and at different step rates.
- **Summary:** The upward switching voltage cannot be field-set under the stated sequence.

### E-03: Low barrier as cause of spontaneous switching

**Claim (verbatim).** "this behavior may be facilitated by the substantially reduced stacking-energy barrier in superlubric sliding ferroelectrics" (p. 9)

**Internal evidence.** -P reverts after about 3.5 h (Fig. 4f) and 8.5 h (Fig. 4g) in one device at 1.5 K. No MM device was held under the same protocol (P1 retention not shown).

**Literature.** The month-long retention cited is for bilayer BN at room temperature [C-007].

**Alternatives.** A built-in field or asymmetric pinning (imprint), which the text and Supp. Note 6 also propose, would do the same whatever the barrier.

**Standard practice.** Control retention on MM under identical conditions (P-20). The wording is 'may'.

**Strongest reading.** One MBM device does not retain -P; a lower barrier is one possible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,g; Supp. Note 6
- **Would settle it:** Retention of P1 and more MBM devices under the same protocol.
- **Summary:** Possible cause, with no control to distinguish it from imprint.

### E-04: Conventional devices retain polarization

**Claim (verbatim).** "conventional sliding ferroelectrics based on bilayer MoS2 and bilayer hBN have been shown to retain their polarization for at least several hours to a month" (p. 9)

**Internal evidence.** Asserted by citation.

**Literature.** Bilayer BN retains for at least a month at room temperature [C-007]. A search summary reports more than 10^4 s for an MoS2 transistor [C-009, unverified]. The MoS2 fatigue paper's abstract does not mention retention [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Retention of hours to a month is reported for conventional sliding ferroelectrics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** BN month-long retention verified; MoS2 figure only partly checked.

### E-05: Potential for low-energy memory

**Claim (verbatim).** "reduction in the stacking-energy barrier and the switching energy suggests the potential of superlubric sliding ferroelectrics for low-energy memory operation" (p. 10)

**Internal evidence.** Rests on the barrier estimate and switching-energy ratio; the next sentence states the retention limit.

**Literature.** Not needed.

**Alternatives.** The saving per area comes with 3.7 times less signal, and retention fails within hours even at 1.5 K.

**Standard practice.** Energy per write at device level and retention at operating temperature.

**Strongest reading.** A lower barrier and coercive voltage are of interest; a tenfold memory energy advantage is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7, 9-10; C-06
- **Would settle it:** Write energy, read margin and retention measured on one device at room temperature.
- **Summary:** Hedged outlook that inherits the switching-energy caveats.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
