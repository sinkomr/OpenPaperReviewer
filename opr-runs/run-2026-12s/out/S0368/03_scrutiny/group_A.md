# Group A: Samples, circuit and characterisation

### A-01: 2DEG parameters

**Check.** Quoted wafer-sheet value with no Hall data shown. The SI cavity calculation uses 4.3×10^11 cm^-2 and says so. Ordinary for a tier-1 input.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p.6; paper: SI III.A p.18
- **Summary:** Routine wafer value; the SI cavity fit needs 18% more.

### A-02: Effective width

**Check.** 500 nm minus two 100 nm depletion lengths is a rule of thumb at one gate voltage. The gates are then swept from about 11 to 2 conducting channels, which changes the channel width; no electrostatic calculation is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.7; paper: Fig. 3b side panels
- **Would settle it:** Self-consistent electrostatic simulation of width versus gate voltage.
- **Summary:** 300 nm is a nominal estimate; the width must vary with gate voltage.

### A-03: PCS switching

**Check.** Fig. S8: about 2×10^5 MΩ dark, 2-30 MΩ lit, a ratio of 10^4-10^5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** Fig. S8 shows about 200 GΩ dark and MΩ lit.

### A-04: Mode selection

**Check.** Fig. S11b changes with V_D while S11c does not, as reported for a similar circuit [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S11b,c
- **Summary:** Even-mode signal depends on the depletion gate; odd-mode barely does.

### A-05: Pulse broadening in CPW

**Check.** Fig. S10 gives 3.5 ps near the source and 4.8 ps (overlapped with the reflection) near the contact; 4.3 ps is a power-law extrapolation on an identical sample at 300 K (SI II.D). No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, SI II.D
- **Summary:** Extrapolated on a sister sample at 300 K; consistent with the 4.8 ps measured upper bound.

### A-06: Reflection at the contact

**Check.** Read from Fig. 2b, the reflected peak is 0.76 of the incident peak. That is an amplitude ratio at 300 K, not an energy fraction, and the schematic of Fig. 2a labels about 90% reflected and 10% injected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Fig. 2b
- **Would settle it:** State whether the figure is amplitude or power and make Fig. 2a agree.
- **Summary:** Peak-amplitude ratio is 0.76, but Fig. 2a labels about 90% reflected.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
