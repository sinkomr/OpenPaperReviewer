# Group A: Integration, CMOS compatibility and priority

### A-01: Weights built on XP018 dies

**Claim (verbatim).** "we integrated ferroelectric synaptic weights based on a W/TiN/WOx/HZO-ML/Mo stack directly on as-delivered, commercial XFAB XP018 CMOS dies" (Sec. IV; Sec. I)

**Internal evidence.** Sec. II lists every post-processing step on the as-delivered die and Fig. 1 shows the cross-section. Devices of 2000-5000 µm² switch (Figs. 3-6). No micrograph or cross-section image is shown.

**Literature.** Ref. [9] (abstract) already reports BEOL co-integration and 1T-1R operation [C-001]; that bears on priority (A-02), not on this.

**Alternatives.** Devices might sit on test areas without electrical connection to circuitry; the text says they are "test structures" for direct characterisation, and 1T-1R is future work.

**Standard practice.** A micrograph or FIB cross-section would be good to have, not required (P-10).

**Strongest reading.** Ferroelectric-stack resistive devices were fabricated above XP018 dies and measured as stand-alone two-terminal devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Fig. 1
- **Summary:** Process flow and working two-terminal devices on the dies are reported; no 1T-1R connection is measured.

### A-02: Priority claim

**Claim (verbatim).** "we demonstrate for the first time the integration of 2-terminal ferroelectric synaptic weights in the BEOL of as-delivered commercial 180 nm CMOS dies" (Abstract)

**Internal evidence.** The only comparison offered is with [9], said to use dedicated foundry runs.

**Literature.** [9]'s abstract reports co-integration "to CMOS in the BEOL" with 1T-1R operation [C-001]. Nair et al. (2025) report two-terminal metal-ferroelectric-dielectric-metal FTJs in the BEOL of a 180 nm CMOS chip, with a 1T1C connection to a front-end nMOS [C-003]. Its abstract does not say whether the chip was an as-delivered commercial die. Two keyword searches found no other match on the as-delivered qualifier; that is not an exhaustive search.

**Alternatives.** Earlier work may meet the same description; only the full text of [C-003] and a wider search could tell.

**Standard practice.** A "first" claim is normally set against the nearest prior work.

**Strongest reading.** A demonstration on as-delivered XP018 dies; whether it is the first cannot be established from what was read.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-003
- **Would settle it:** Read Nair et al. in full and state how this work differs; cite it.
- **Summary:** Priority rests on the as-delivered qualifier; an uncited 180 nm CMOS BEOL FTJ demonstration (abstract only) is close.

### A-03: NMOS survive the process

**Claim (verbatim).** "The transistors are fully functional after final processing of the samples" (Sec. III-A; Abstract)

**Internal evidence.** Fig. 2 shows on/off behaviour over about seven decades for three sizes on one reference and two processed dies; Table I shifts are Id,sat within 6.3 % and Vth up to +59 mV.

**Literature.** None needed.

**Alternatives.** Die-to-die spread could mimic or hide shifts; the paper says it was not measured. It does not affect "functional".

**Standard practice.** A reference die is the right control (P-5). Two processed dies, one reference (P-11).

**Strongest reading.** The tested NMOS devices work after processing. PMOS devices and reliability were not tested; "tested" in the abstract covers this.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Table I
- **Summary:** Transfer curves of two processed dies overlay the reference within small shifts, including after 500 °C.

### A-04: Current and threshold shifts

**Check.** Recomputed: 107.9/115.2 = 0.937, 112.5/115.2 = 0.977, 187.9/198.0 = 0.949, 188.6/198.0 = 0.953; Vth shifts 27, 59, 24, 9 mV. "6 %" is the largest value rather than the typical one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Table I gives −2.3 to −6.3 % in Id,sat and up to +59 mV in Vth for the short devices.

### A-05: Subthreshold swing variation

**Claim (verbatim).** "The NMOS transistors maintain a stable subthreshold swing and saturation current, varying by at most 6 %" (Sec. IV)

**Internal evidence.** Table I, SS in mV/dec (Ref., P1, P2): 0.22/0.18: 83, 89, 86; 0.5/0.18: 89, 86, 92; 2/2: 97, 84, 83. Changes: +7.2, +3.6 %; −3.4, +3.4 %; −13.4, −14.4 %. Sec. III-A also calls SS "consistent across all transistors".

**Literature.** Not needed.

**Alternatives.** The reference die's 2/2 swing may be high for die-to-die or measurement reasons (its off-current floor is near 1e-10 A, above the processed dies); one reference die cannot tell.

**Standard practice.** Several reference dies (P-11).

**Strongest reading.** Id,sat varies by at most 6.3 %; SS shows no degradation above +7 % but differs by up to 14 % from the reference. The conclusion that the transistors are not damaged stands, so this is Minor. It is not a headline claim: the abstract's claim is functionality (A-03).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Correct the sentence; measure several reference dies.
- **Summary:** Table I swing of the 2/2 device goes from 97 to 84 and 83 mV/dec, a 13-14 % change.

### A-06: Off-state current level

**Claim (verbatim).** "the measured drain current of the processed devices is at or below the 20 pA measurement floor, with no increase resolved relative to the reference devices" (Sec. III-A, Fig. 2)

**Internal evidence.** Read from Fig. 2 rendered at 350 dpi (log axis, about ±30 %): processed 1 at Vg = 0 is 3e-11 to 4e-11 A in all three panels; processed 2 about 2e-11 A; the reference about 1e-10 A in all three.

**Literature.** Not needed.

**Alternatives.** The floor may differ between runs; the reference flat at 1e-10 A, five times the quoted floor, suggests the reference was limited by a different floor, which the paper does not say.

**Standard practice.** State the floor per measurement (P-4).

**Strongest reading.** Processed off-currents are no higher than the reference; they are not all at or below 20 pA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** State the instrument range and floor used for each die.
- **Summary:** Processed die 1 sits near 30-40 pA at Vg = 0 in Fig. 2, above the stated 20 pA floor; no increase over reference holds.

### A-07: BEOL compatibility

**Claim (verbatim).** "demonstrating the BEOL compatibility of the processing steps" (Sec. III-A)

**Internal evidence.** NMOS characteristics, measured through the opened pads, survive the 500 °C step. The paper states that 500 °C exceeds the usual BEOL budget.

**Literature.** [9] reports crystallisation of HfO2-ZrO2 nanolaminates below 400 °C [C-001]; the present paper shows no anneal below 450 °C.

**Alternatives.** Not applicable.

**Standard practice.** PMOS, contact and line resistance, and reliability are normally checked (P-10). Ron within 6 % is indirect evidence that the contacted paths survived.

**Strongest reading.** The NMOS front end tolerates the process.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-A; paper: Fig. 2
- **Would settle it:** Test PMOS, via chains and line resistance before and after anneal.
- **Summary:** Shown for NMOS on two dies; PMOS, interconnect and reliability were not tested, and 500 °C exceeds the usual budget.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
