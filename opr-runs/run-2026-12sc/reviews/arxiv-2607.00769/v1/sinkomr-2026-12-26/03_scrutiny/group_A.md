# Phase 3: Group A, Device and wire characteristics

### A-01: NbTiN keeps the device superconducting in liquid He

**Claim (verbatim).** "The NWs are made of NbTiN, which offers a relatively high critical temperature, ensuring that the device remains fully operational at liquid-helium temperatures [33]." (Sec. 2, p. 2)

**Internal evidence.** V-I and gate sweeps at 4 K show zero-voltage state and switching; Tc about 12 K is three times the bath temperature. The authors' Zenodo sweeps reproduce Isw = 332 uA at Vg = 0 [C-005].

**Literature.** High Tc of NbTiN films is standard; [33] is background for film properties and was not needed for the verdict.

**Alternatives.** None relevant: operation at 4 K is directly observed.

**Standard practice.** Sufficient (P-7).

**Strongest reading.** As written, for the wires measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, SI Table 1, SFig. 2
- **Summary:** Direct transport at 4 K shows superconducting operation and gate switching.

### A-02: Tc about 12 K

**Check.** SI Table 1 gives 11.8-12.4 K (mean 12.1 K) from switching events while moving the sample relative to the He level. No thermometer is named, so the absolute value cannot be checked, but no conclusion depends on its precision (4 K versus 4.2 K in text and SI is immaterial).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 1, Table 1
- **Summary:** Four readings give 12.1 K; thermometry not described, nothing depends on precision.

### A-03: Long, resistive wires give high Rn

**Check.** Rn of 3.7-5.9 kOhm is measured. That long wires of a resistive film have high resistance is elementary; wire lengths and widths are not given, so resistivity cannot be computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Table 2
- **Summary:** Measured kOhm resistances; geometry not stated.

### A-04: NW1 V-I parameters

**Check.** Fig. 2a, SFig. 1b and Table 2 agree; the Zenodo sweep gives 332.5 uA and about 1.96 V at switching [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, SI Table 2; C-005
- **Summary:** Agrees across figure, table and raw data.

### A-05: Hysteresis indicates Joule heating

**Check.** Ir/Isw is about 0.1 and the normal-state power at switching is about 0.6 mW (332 uA squared times 5.86 kOhm); self-heating is the ordinary explanation of such hysteresis in nanowires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, SI Table 2
- **Summary:** Standard self-heating hysteresis, consistent with the measured values.

### A-06: NW2 behaves like NW1

**Check.** NW2 shows the same switching, hysteresis and gate suppression. The onset voltages differ widely (about 10, 30 and 59 V for gates 2A, 1A, 2B), which matters for scaling (E-08) but not for this qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SFig. 1, SFig. 2
- **Summary:** Shown qualitatively in the SI.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
