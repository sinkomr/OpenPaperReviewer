# Group E: Location and nature of the traps

### E-01: Coupling to island dominates

**Check.** βt is 0.2-0.5 while αt is 10⁻⁴ to 10⁻³, so the island coupling dominates however α is corrected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the measured shift sizes and slopes, given the model.

### E-02: Trap inside the wire

**Claim (verbatim).** "the trap is more likely located within the nanowire rather than in the gate dielectric or tunnel barriers." (Sec. III)

**Internal evidence.** The argument is that coupling to the island greatly exceeds coupling to the gate and that the wire's ε (200) exceeds the oxides'. The gate is 300 nm away while the island and leads are nanometres away, so any trap next to the island, including one in the AlOx barrier, couples far more to it than to the back gate. The model itself tunnel-couples the trap to the source lead and gives Cc ≈ Cts (β = 0.5), which is what a trap between lead and island would give.

**Literature.** [29] gives ε ≈ 200 for BSTS2 [C-004]; it says nothing about trap position.

**Alternatives.** A defect in the AlOx tunnel barrier or on the wire's surface oxide/interface: not excluded by any measurement. A trap far inside a 0.9 µm wire would also need a path to tunnel to the source.

**Standard practice.** Position from bias-spectroscopy capacitances or from two gates (side gate and back gate) (P-6).

**Strongest reading.** The trap is close to the island or a contact. The paper says the location "cannot be determined unambiguously" (Sec. III, first sentence) and neither abstract nor summary claims one, so this is a caveat on one inference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3a, SI S5; C-004
- **Would settle it:** Map the trap's lever arms to side gate, back gate and bias.
- **Summary:** The stated evidence does not separate a trap in the wire from one in a tunnel barrier.

### E-03: Puddle size

**Claim (verbatim).** "a capacitance Ctg = 0.43 aF corresponds to a side length l ≈ 60 nm which is consistent with reported surface charge puddle sizes in BSTS2." (Sec. III)

**Internal evidence.** ε0·3.9·(60 nm)²/300 nm = 0.41 aF, so the arithmetic holds. A parallel plate is not valid for a 60 nm object 300 nm from the plane and screened by the wire and leads; the same formula gives 12 aF for the island against 32 aF measured. Ctg follows from Cts = 100 aF, which was chosen freely, and from trap 2; trap 1 (α = 2.4×10⁻⁴) would give a nine times smaller Ctg and about 20 nm.

**Literature.** [30] reports a surface puddle length scale of 40-50 nm [C-005].

**Alternatives.** The agreement can be coincidental.

**Standard practice.** Error estimate on a size (P-12).

**Strongest reading.** No size is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Table S1; C-005
- **Would settle it:** An electrostatic calculation of the trap's gate capacitance.
- **Summary:** The size follows from an inapplicable capacitor model and a freely chosen Cts.

### E-04: Accessed energy range

**Check.** With αt = 2.4×10⁻⁴ (C-04), 290 mV corresponds to 70 µeV, not 4 µeV. Against the model's own trap energy e²/2(Cts+Ctg+Cc) = 0.40 meV this is a factor of about 6, not two orders of magnitude. The Discussion's conclusion that 'only a limited portion of the addition spectrum is accessed' (Sec. III) still holds, since 70 µeV is well below 0.40 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Sec. III, Table S1
- **Would settle it:** Correct with C-04.
- **Summary:** The swept energy is about 70 µeV, 18 times the printed value.

### E-05: Multiple electrons

**Claim (verbatim).** "The observation of both spin-up and spin-down single particle states, as in Fig. 2, demonstrates that the charge puddles can accommodate multiple electrons." (Sec. III)

**Internal evidence.** The two features have lever arms differing ninefold (with C-04 corrected), and the paper treats them as separate traps, each changing by one electron. Two singly charging objects do not show that either holds more than one. Only the trap-2 sign, if Zeeman (C-07), would point to a second electron.

**Literature.** None needed.

**Alternatives.** Two independent single-electron traps.

**Standard practice.** Successive charging steps of one trap (P-6, P-17).

**Strongest reading.** Two localized states exist; multiple occupancy is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Sec. II B
- **Would settle it:** Observe two charging lines with one lever arm and alternating spin slopes.
- **Summary:** Two different traps do not show that one holds several electrons.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
