# Phase 3: Group D: Microprocessor

### D-01: Quasi-reversible microprocessor demonstrated

**Claim (verbatim).** "We demonstrate ... a 1-bit quasi-reversible microprocessor using the adiabatic quantum-flux-parametron" (Abstract; pp. 7-8; Conclusions)

**Internal evidence.** The adder part of the same abstract sentence is C-01. p. 8 and the Fig. 4 caption state that instruction memory and NIA buffers were emulated by a pattern generator that supplied AddrA and AddrB 'in a predetermined order'. So NIA[0] was observed but never chose an instruction, and the NIA buffers drawn on the chip (Fig. 4b) were not verified. The abstract and Conclusions do not mention this.

**Literature.** An earlier AQFP microprocessor (MANA, not cited) reported register access, ALU execution, stalling and program branching at 100 kHz, with a breakout chip to 2.5 GHz (abstract) [C-010].

**Alternatives.** With a fixed address stream, a correct output does not show that the processor can sequence a program.

**Standard practice.** A processor demonstration normally says which functions close the loop on chip (P-15); the paper does so in the Results only.

**Strongest reading.** The register file and ALU of a 1-bit SUBNEG processor executed, open loop, the operand-address sequence of one sorting run at 100 kHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 4 caption; C-010
- **Would settle it:** A run in which the chip's NIA buffers and NIA[0] output select the next instruction, on several input data sets.
- **Summary:** Register file and ALU ran open loop; instruction memory and next-address path were emulated.

### D-02: Supplied instruction sequence executed correctly

**Claim (verbatim).** "The microprocessor correctly executed the supplied instruction sequence with reasonably wide operating margins of 6.9 dB and 6.4 dB for Ix1 and Ix2" (p. 8, Fig. 4c; Extended Data Table 1)

**Internal evidence.** Pulse positions extracted from the embedded Fig. 4c image: VB 23 pulses, VA 11, VNIA[0] 14, on a single 120 us grid, at exactly the rows of Extended Data Table 1 with B = 1, A = 1 and not-A.B = 1, with none missing or extra. Table 1 is self-consistent from zeroed registers and is reproduced by executing the memory of Table 2.

**Literature.** No outside source needed.

**Alternatives.** Peripheral artefacts would not follow an 88-step data-dependent pattern.

**Standard practice.** One run, one data set, one chip; the margin values are stated without data (P-10).

**Strongest reading.** As written, for the supplied (predetermined) sequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Extended Data Tables 1, 2
- **Summary:** Every pulse in the three output traces falls where the table predicts.

### D-03: Sorting program result

**Check.** The VA trace in stage X shows one pulse followed by two zeros, matching rows 86-88 of Extended Data Table 1. The order of operations was fixed by the pattern generator (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Extended Data Table 1
- **Summary:** Stage X reads 1, 0, 0 as predicted.

### D-04: Erased bits and ideal minimum of the processor

**Claim (verbatim).** "The microprocessor erases 90 bits of garbage data per excitation cycle, resulting in the ideal minimum energy dissipation of 90kBTln2 ≈ 3.6 × 10−21 J per cycle at 4.2 K in the quasi-static limit." (p. 8)

**Internal evidence.** 90 x kB x 4.2 K x ln2 = 3.6e-21 J, correct arithmetic. No netlist or per-block count supports 90. Per p. 5 the weak-coupling dissipation is neglected in 'ideal' figures, so the fabricated circuit's floor is higher. No energy simulation of the processor is reported.

**Literature.** Parameter spread also raises dissipation above the ideal [C-002].

**Alternatives.** Not applicable to a design count.

**Standard practice.** A count table would suffice.

**Strongest reading.** An ideal figure that follows if 90 bits are erased.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** A block-by-block count of erased outputs, and a quasi-static simulation of the fabricated netlist.
- **Summary:** The count of 90 cannot be checked, and omitted buffers leave extra dissipation.

### D-05: Instruction-set architecture

**Check.** The 1-bit SUBNEG semantics (difference A xor B, borrow not-A.B) are applied consistently in Extended Data Tables 1 and 2. 'Turing-complete' refers to the instruction, with finite memory as usual.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7; Extended Data Tables 1, 2
- **Summary:** Table and memory layout implement SUBNEG consistently.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
