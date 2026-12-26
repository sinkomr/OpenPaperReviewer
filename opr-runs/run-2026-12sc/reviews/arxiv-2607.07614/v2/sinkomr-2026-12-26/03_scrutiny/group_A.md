# Group A: power, gain and dynamic range

### A-01: three orders of magnitude less power

**Claim (verbatim).** "the QARC dissipates approximately three orders of magnitude less power than readout chains containing semiconductor amplifiers" (Abstract)

**Internal evidence.** The support is the comparison of about 210 nW per KTWPA (A-03) and "10 µW" of pump heat at 3 K (A-02) with 10-15 mW for a HEMT. A-02 is wrong by about 100 (see there). Fig. 5 also puts 1 kOhm in each bias lead at 4.45 K: with the 0.5 mA of Sec. I this is 2 x 1 kOhm x (0.5 mA)^2 = 0.50 mW per KTWPA. Pump 0.99 mW + bias 0.50 mW = 1.5 mW per KTWPA, about 3.0 mW for the QARC at 4.45 K, against 10-15 mW: a factor 3 to 5 (5 to 8 counting the pump alone). Against a semi-QARC with the same two KTWPAs (3 mW plus the HEMT, 13-18 mW) the factor is about 4 to 6, and against one KTWPA plus HEMT about 4 to 5.5.

**Literature.** Malnou et al. count pump-line heat the same way and get 99 µW at 4 K for a -30 dBm pump behind 10 dB and a 10 dB coupler [C-003].

**Alternatives.** A different build (superconducting bias wiring, no 4 K series resistors, weaker 4 K pump attenuation) would dissipate much less; Sec. I.B mentions superconducting bias as a future improvement. With 10 dB at 4 K instead of 20 dB the pump heat would be 0.1 mW per amplifier. None of this was built or measured.

**Standard practice.** A power budget lists heat at every cold stage (P-19). No heat load was measured.

**Authors' best reply.** Sec. I.B says a superconducting bias tee with superconducting wiring removes the dc dissipation, and on-chip pump injection has been shown. These are improvements not used here (Fig. 5 has series resistors at 4.45 K and a 20 dB attenuator there), and neither removes the pump-attenuator heat by itself.

**Strongest reading.** The KTWPA chips themselves dissipate sub-µW, about four to five orders below a HEMT; the chain as drawn saves a factor of a few at 4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I p. 2; Fig. 5; C-003
- **Would settle it:** A per-stage heat budget for the built chain, or a measurement of the 4 K heat load with pumps and biases on and off.
- **Summary:** Holds on-chip; the drawn pump and bias lines put about 3 mW on 4.45 K.

### A-02: pump heat at the 3 K stage

**Claim (verbatim).** "Requiring -40 dBm of pump power at the KTWPA input places pump dissipation at the 3 K stage at 10 µW." (Sec. I)

**Internal evidence.** The preceding sentence gives about 40 dB of attenuation, 20 dB at 3 K and 20 dB colder; Fig. 5 shows 20 dB at 4.45 K and a -20 dB coupler at 0.05 K. So -40 dBm at the KTWPA means -20 dBm (10 µW) at the coupler input and 0 dBm (1 mW) entering the 3 K attenuator, which absorbs 99 % of it: 0.99 mW. The quoted 10 µW is the power leaving the 3 K attenuator, not the power it dissipates. Cable loss would raise the figure.

**Literature.** The same arithmetic in [C-003] gives 99 µW for -30 dBm with 20 dB total.

**Alternatives.** If -40 dBm were meant at some other plane the number would change; the sentence says the KTWPA input.

**Strongest reading.** 10 µW is passed on to the colder stage.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I p. 2; Fig. 5; C-003
- **Would settle it:** The actual attenuator chain and source power used.
- **Summary:** The paper's own attenuation values give about 1 mW per pump, not 10 µW.

### A-03: on-chip dissipation

**Check.** 0.5 mA squared x 0.5 Ohm = 125 nW; 100 nW of pump with 12 dB of loss at 12 GHz leaves 94 nW absorbed. These are estimates from assumed values, not measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic on the stated assumptions is correct.

### A-04: efficiency ratio

**Claim (verbatim).** "This yields βKTWPA ∼ 0.3, which is more than an order of magnitude higher than HEMTs [26]." (Sec. I)

**Internal evidence.** OP1 = -42 dBm (63 nW) with 200 nW gives 63/(263) = 0.24, about 0.3. The HEMT value, 0.32 mW/15.3 mW = 0.021, follows from the quoted inputs. At the operating points of this paper the output compression is much lower: Fig. 2(c) gives -93 dBm + about 39 dB = -54 dBm (4 nW) for the chain, and -76 + 22 = -54 dBm for KTWPA1. Then beta = 4/(4+420) = 0.009 for the two-KTWPA chain at its own stage, and about 0.02 for KTWPA1 alone, no better than the HEMT. Counting the milliwatts of A-01 it is of order 1e-6.

**Literature.** [C-001] (preprint of [7]) reports gain above 25 dB and IIP1 = -68 dBm for its devices, consistent with OP1 near -42 dBm there. The HEMT datasheet [26] could not be opened.

**Alternatives.** A different pump and bias point may recover -42 dBm; none is shown in this chain.

**Strongest reading.** A KTWPA at the tuning of [7], counting only heat at its own stage, can reach beta of about 0.25.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I p. 3; Fig. 2(c); Fig. 5; C-001
- **Would settle it:** OP1 and total heat per stage measured for the QARC tuning.
- **Summary:** Rests on another tuning's OP1 and excludes warmer-stage heat; this chain's own data give beta near or below HEMT.

### A-05: gain budget arithmetic

**Claim (verbatim).** "This amount of gain takes the QL of 0.5 quanta (0.24 K at 5 GHz) and amplifies it above 300 K." (Sec. I)

**Internal evidence.** hf/kB at 5 GHz is 0.240 K for one quantum, so 0.5 quanta is 0.12 K. 0.12 K x 1e4 = 1200 K, still above 300 K. The break-even gain of 34 dB in Sec. II follows (1250/0.5 = 2500).

**Strongest reading.** The conclusion (40 dB suffices with margin) holds; the temperature is double.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. I p. 2
- **Would settle it:** Correct to 0.12 K.
- **Summary:** 0.24 K is one quantum, not half.

### A-06: input compression point

**Check.** Fig. 2(c) shows the chain gain falling from 40 to 39 dB at -93 dBm, at 6.5 GHz and the maximum-gain tuning. It is one frequency, without an uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 2(c), for 6.5 GHz and the QARC tuning.

### A-07: comparison with Josephson amplifiers

**Check.** Lilja et al. state that TWPA input compression points are mostly -110 to -100 dBm at about 20 dB gain [C-005]; -93 dBm at 40 dB exceeds that. Some newer Josephson TWPAs reach higher (-84 dBm average saturation power, [C-006]), which "many" allows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with published typical values.

### A-08: minimum compression point

**Check.** Compression was measured at one frequency; with 8-10 dB of gain ripple (Fig. 2(b)) other frequencies with higher gain could compress lower. No sweep over frequency or tuning is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c)
- **Would settle it:** IP1 against frequency across the band.
- **Summary:** One frequency cannot establish a minimum.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
