# Phase 3: Group E, Cited statements

### E-01: Fe-FinFET HDC degraded at 10 K

**Claim (verbatim).** "used for hyperdimensional computing (HDC) at 10 K, showed degradation of computing accuracy at cryogenic temperatures, due to increased memory window (MW)" (p. 2)

**Internal evidence.** The paper states it as a prior result; its own data do not bear on it.

**Literature.** The abstract of [7] says, from device-calibrated modelling, that cryogenic temperatures give the worst performance in Fe-FinFET TCAM [C-003]. It does not name the memory window as the cause; the full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Cite the result as a simulation.

**Strongest reading.** A prior modelling study found degraded cryogenic performance.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The full text of [7].
- **Summary:** Degradation is in the abstract; the stated cause could not be checked.

### E-02: 9.1 s retention for SRAM Cryo-RNN

**Claim (verbatim).** "9.1 s at 4K" (Table I, SRAM Cryo-RNN row)

**Internal evidence.** Table I lists 9.1 s retention at 4 K for 'SRAM, Cryo-RNN' [15, 16].

**Literature.** 9.1 s at 4.2 K is the retention reported for the eDRAM accelerator of [14] [C-004], which Table I lists as 'Volatile'. The abstract of [15] is a modelling study of SRAM and gives no retention time [C-011]. The abstract of [16] is an SRAM accelerator study of ImageNet inference and gives none either [C-012]. A 9.1 s retention is a dynamic-memory figure; powered SRAM needs no refresh.

**Alternatives.** A coincidental 9.1 s in the body of [15] or [16]; unlikely.

**Standard practice.** Move the entry to the eDRAM row.

**Strongest reading.** The number belongs to the eDRAM work.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-011; C-012
- **Would settle it:** The full texts of [15] and [16].
- **Summary:** The value is the eDRAM result of [14].

### E-03: PCM benchmark row

**Claim (verbatim).** "MVM error at 5K: >10%, stable analog computation at 5 K" (Table I, PCM row)

**Internal evidence.** Table I gives this with endurance 10⁸ for PCM.

**Literature.** The preprint [6] reports MVM accuracy from an emulator over one year, without stating a single '>10 %' figure in its text, and no endurance value was found in it [C-002]. Its figure values depend on the maximum conductance chosen.

**Alternatives.** The value may be read from its Fig. 7.

**Standard practice.** Say simulated, and give the source of the endurance.

**Strongest reading.** [6] studies cryogenic PCM and simulates MVM at 5 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The point of [6] Fig. 7 used, and the source of 10⁸.
- **Summary:** Neither number is stated in the source text.

### E-04: Prior improvement of retention and endurance

**Check.** The abstract of [18] reports better retention and endurance of HfO2 tunnel junctions at 77 K [C-009]; [19] was not needed for this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** Source abstract says so.

### E-05: Stack described in ref. 8

**Claim (verbatim).** "Details of device stack and it’s structural and electrical properties are presented in [8]." (p. 4)

**Internal evidence.** Fig. 2 gives TiN/HZO (10 nm)/Al2O3 (1 nm)/Ti/Au annealed at 400 °C.

**Literature.** The submitted version of [8] studies HfO2–ZrO2 superlattice and solid-solution stacks under several anneals [C-006]. It does not say which of them these devices are, and the paper does not either.

**Alternatives.** The devices may be one of the variants in [8].

**Standard practice.** Name the sample variant (P-2).

**Strongest reading.** [8] characterizes related stacks from the same process family.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-006
- **Would settle it:** Which stack and anneal of [8] was used, including whether HZO is a superlattice.
- **Summary:** The specific stack is not identified.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
