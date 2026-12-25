# Group B: Logic gates

### B-01: Fourteen functions are shown consistently; the IMP and RIMP traces contradict the device's switching.

**Claim (verbatim).** "We experimentally demonstrate all the 16 logic gate operations in a single programmable device by taking advantage of the asymmetric switching of the Ta/FeCoB device." (p. 2-3)

**Internal evidence.** I worked through every panel against the thresholds of Fig. 1c. The panels of Figs. 2 and 3, and NIMP and RNIMP in Fig. 4, agree with them: +4 mA gives 1 at +600 Oe and 0 at -600 Oe, and -2 and -8 mA give the reverse. The lower (IMP and RIMP) traces of Fig. 4 do not (B-04). The current traces show one value per state (+4, -2, -8 mA), which is the sum A + B; whether two sources were used is not stated.

**Literature.** [31] reported five gates with a reset pulse before each operation [C-002].

**Alternatives.** For the 14 consistent functions, a deterministic polarity-dependent threshold switch explains all the data.

**Standard practice.** No pulse width, cycle count or error rate is given (P-11). Each state is a block of about 25 points from one prior state (P-14).

**Strongest reading.** Fourteen of the sixteen functions are shown quasi-statically with Hall readout; IMP and RIMP are expected from the same thresholds but the plotted traces do not show them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Would settle it:** Corrected Fig. 4 lower traces with the raw time sequence.
- **Summary:** Fourteen functions are shown consistently; the IMP and RIMP traces contradict the device's switching.

### B-02: The 16 functions also need a per-function choice of current encoding set outside the device.

**Claim (verbatim).** "capable of the complete set of 16 Boolean logic operations within a single device with only three inputs" (abstract; p. 4)

**Internal evidence.** The device's response is one function: output = (A current + B current > 0), inverted when H_x = -600 Oe. The 16 functions are obtained by changing which current means "1" for A and for B (Fig. 2a: 2 mA; Fig. 3a: -4 mA; Fig. 4: mixed) and by fixing inputs. That choice is a further programming variable applied by the driver. In XOR and XNOR the second operand is the magnetic field, not a current: two current inputs alone cannot give XOR from a single threshold on their sum.

**Authors' best reply.** The encodings are stated openly (Figs. 2a, 3a, 4) and Hx, A and B are the only physical inputs. That is true, but the conclusions compare "only three inputs" with four-input devices (Fig. 5e) without counting the encoding choice.

**Alternatives.** The same count would follow for any polarity-reversible threshold switch with freely relabelled inputs.

**Strongest reading.** One device, with externally chosen input encodings and a reversible field, realizes the functions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, 4a, 4b
- **Would settle it:** A statement and circuit for how the encoding is selected, counted in the comparison of Fig. 5e.
- **Summary:** The 16 functions also need a per-function choice of current encoding set outside the device.

### B-03: Every input sum lies outside the hysteresis window, so the final state does not depend on the previous one.

**Claim (verbatim).** "These results represent the demonstration of the initialization-free complete 16 Boolean logic gate operations" (p. 4; abstract)

**Internal evidence.** Sums of +4, -2 and -8 mA all lie outside the window from -1.2 to +3.1 mA of Fig. 1c, so each write sets the state whatever it was before. This judges the initialization-free property only; which functions are shown is B-01. The -2 mA case is close to the edge at -600 Oe, where switching completes near -2.0 mA (A-02).

**Alternatives.** A state left over from the previous block could mimic a correct output where no switching occurred; the loops of Fig. 1c exclude this quasi-statically.

**Standard practice.** Alternating the prior state for each input and giving error rates would be good to have (P-14).

**Strongest reading.** Quasi-static, initialization-free writing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Every input sum lies outside the hysteresis window, so the final state does not depend on the previous one.

### B-04: The IMP trace gives 0 for -8 mA at -600 Oe, where every other panel and Fig. 1c give 1.

**Claim (verbatim).** "the device can achieve the functions of … IMP for Hx fixed at “1”." (p. 3; Fig. 4a)

**Internal evidence.** NIMP agrees with Fig. 1c. For IMP the plotted output is 1,1,0,1 for currents -2, +4, -8, -2 mA at -600 Oe. Fig. 1c, NAND (Fig. 2c) and OR (Fig. 3c) show that at -600 Oe +4 mA gives 0 and -8 mA gives 1. The expected trace is 1,0,1,1, which is what Fig. 4b's lower panel shows.

**Alternatives.** Interchanged lower traces between Fig. 4a and 4b would account for both, but the paper gives no statement of that. The plotted trace does agree with the text's IMP definition (0 only for A = 0, B = 1), which is itself exchanged (B-06), so traces and definitions may share one mix-up. The thresholds still do not allow that output for these inputs.

**Strongest reading.** NIMP is demonstrated; IMP is predicted by the thresholds but not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 2c, 3c, 1c
- **Would settle it:** The IMP sequence replotted from raw data.
- **Summary:** The IMP trace gives 0 for -8 mA at -600 Oe, where every other panel and Fig. 1c give 1.

### B-05: The RIMP trace gives 0 for -8 mA at -600 Oe, opposite to the device's switching elsewhere.

**Claim (verbatim).** "the device can achieve the functions of … RIMP for Hx fixed at “1”." (p. 4; Fig. 4b)

**Internal evidence.** RNIMP agrees with Fig. 1c. For RIMP the plotted output is 1,0,1,1 for currents -2, -8, +4, -2 mA at -600 Oe; Fig. 1c and Figs. 2c, 3c require 1,1,0,1, which is what Fig. 4a's lower panel shows.

**Alternatives.** As for B-04; the trace agrees with the text's RIMP definition (0 only for A = 1, B = 0) and not with the thresholds.

**Strongest reading.** RNIMP is demonstrated; RIMP is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 2c, 3c, 1c
- **Would settle it:** The RIMP sequence replotted from raw data.
- **Summary:** The RIMP trace gives 0 for -8 mA at -600 Oe, opposite to the device's switching elsewhere.

### B-06: Material implication A→B is 0 only for A=1, B=0; the text's IMP and RIMP definitions are exchanged.

**Claim (verbatim).** "IMP returns “0” only if A = “0” and B = “1”" (p. 4)

**Internal evidence.** IMP is normally A implies B, 0 only for A = 1 and B = 0; the paper's own gate symbol (NOT followed by OR) and its NIMP definition (1 only for A = 1, B = 0, the complement of IMP) require the same. The text instead gives that condition to RIMP.

**Strongest reading.** The names and definitions should be exchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Corrected definitions.
- **Summary:** Material implication A→B is 0 only for A=1, B=0; the text's IMP and RIMP definitions are exchanged.

### B-07: All encodings use 2 and -4 mA and ±600 Oe.

**Check.** Every encoding table uses only 2 mA, -4 mA and ±600 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 3a, 4a
- **Summary:** All encodings use 2 and -4 mA and ±600 Oe.

### B-08: A switchable in-plane layer that reverses switching chirality has been reported.

**Claim (verbatim).** "Such devices have the potential for field-free operation because the constant-magnitude in-plane magnetic field can be replaced by an on-chip in-plane nanomagnet switchable by the SOT." (p. 4)

**Internal evidence.** Not demonstrated here; the sentence claims potential only.

**Literature.** An SOT-switchable in-plane layer that reverses the switching chirality has been reported [C-007], in an exchange-coupled stack rather than by a stray field of 600 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** A switchable in-plane layer that reverses switching chirality has been reported.

### B-09: MgO/FeCoB tunnel junction readout is established, though no junction is built here.

**Check.** No junction is made; the statement is of compatibility. Rests on general knowledge of CoFeB/MgO junctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 2
- **Summary:** MgO/FeCoB tunnel junction readout is established, though no junction is built here.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
