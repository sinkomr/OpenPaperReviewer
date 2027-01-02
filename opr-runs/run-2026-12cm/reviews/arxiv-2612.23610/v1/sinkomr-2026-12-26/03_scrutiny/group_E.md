# Group E scrutiny

### E-01: PUND separates switching from background

**Claim (verbatim).** "providing a time resolved probe of polarization dynamics that separated switchable polarization from non-switching background currents" (p.9)

**Internal evidence.** Fig. 3d: P* = 116 and P^ = 103 µC/cm², so about 90% of the first pulse is repeated in the second; the difference is 13 (positive) and 6 (negative). No preset pulse, rise time, pulse-height for this diagram or definition of Pr is given.

**Literature.** PUND is a standard method; its subtraction assumes the non-switching current repeats identically. Ref 43 was not read [C-011].

**Alternatives.** History-dependent leakage, ion drift and heating make the two pulses differ without any switching.

**Standard practice.** Preset pulse, delay series, control below coercive field, current transients (P-5, P-19).

**Strongest reading.** A PUND sequence was applied; a clean separation is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Raw current transients of the four pulses with a preset.
- **Summary:** The assumption behind the subtraction is not tested.

### E-02: dP confirms reversible switching

**Claim (verbatim).** "well-defined and symmetric +dP and −dP components confirm that the measured response originates from reversible polarization switching rather than leakage or capacitance" (p.10; conclusion)

**Internal evidence.** The values are not symmetric: Fig. 3d gives +13 and −6 µC/cm², and Fig. 3e at 6 V and 200 µs gives +27 and −18. The +27 is 3 to 5 times 2Ps of the ground state (5 to 8) and above 2Ps of the high-polarization state (about 24). dP at 6 V grows from about 5 µC/cm² at 60 µs to 27 at 200 µs without saturating, as charge from a continuing current would (about 0.16 A/cm²). Fig. 3f plots a quantity called Pr, not dP, and does not define it; its values at the top field (+52, −37) are close to the unsubtracted Pr* of Fig. 3d (+50, −31), so it is probably raw remanent charge and is not used as dP here.

**Literature.** Ps of CIPS: [C-002, C-003].

**Alternatives.** Pulse-to-pulse change of leakage or ionic current (fits the features above). Not excluded. The saturating device the paper mentions (S10) is not supplied.

**Standard practice.** P-10, P-19: switched charge must saturate at about 2Ps and be equal for both polarities.

**Strongest reading.** A pulse-history-dependent charge difference that grows with voltage and pulse width.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 3d,e; C-002; C-003
- **Would settle it:** PUND with saturation in width and amplitude at or below 2Ps, symmetric, with a paraelectric control.
- **Summary:** The dP values are unequal by 1.5 to 2 times, exceed 2Ps and do not saturate.

### E-03: dP rises with pulse width

**Check.** Fig. 3e shows monotonic growth at 5 to 6 V; at 3.5 to 4.5 V the traces are near zero with scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the data for the higher voltages.

### E-04: Pulse-width growth as ferroelectric signature

**Claim (verbatim).** "Such pulse-width-dependent enhancement of the switched polarization is a characteristic signature of ferroelectric materials" (p.10)

**Internal evidence.** Switching kinetics saturate once all domains have reversed. Fig. 3e rises without saturating, to +27 µC/cm², 3 to 5 times 2Ps of the ground state and slightly above that of the high-polarization state. The paper reports saturation only for a device in S10, which is not supplied.

**Literature.** Ps: [C-003].

**Alternatives.** A continuing leakage or ionic current gives the same growth with width.

**Standard practice.** P-19.

**Strongest reading.** The charge difference grows with time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3e; C-003
- **Would settle it:** Saturation at 2Ps.
- **Summary:** Unsaturated growth does not distinguish switching from a continuing current.

### E-05: Saturated dP in another device

**Claim (verbatim).** "A similar device presented in Supplementary figure S10 shows saturated dP values as a function of pulse width" (p.10)

**Internal evidence.** S10 is not supplied; no saturation value is stated.

**Literature.** None.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-19.

**Strongest reading.** Nothing checkable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** Supply S10 with values.
- **Summary:** The only saturation evidence is missing.

### E-06: Pr rises with field and width

**Check.** Fig. 3f shows monotonic increase with field and ordering by pulse width, both polarities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain in the plot.

### E-07: Switching activates toward coercive field

**Claim (verbatim).** "progressive activation of polarization switching as the applied field approaches and exceeds the coercive field" (p.10; Fig. 3f)

**Internal evidence.** Fig. 3f reaches +52 µC/cm², still rising steeply at 158 MV/m, with no inflection or saturation and no stated coercive field. Its Pr is not defined; the top values are close to the unsubtracted Pr* of Fig. 3d (+50, −31), which by p.9's own account still contains leakage and capacitance. If it is switched charge it is far above 2Ps; if it is raw charge it does not isolate switching.

**Literature.** Ps about 4 µC/cm² (11 in the high state) [C-002, C-003].

**Alternatives.** Field-activated conduction rises in the same way.

**Standard practice.** P-10.

**Strongest reading.** An extracted charge rises superlinearly with field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3d, Fig. 3f, p.9; C-002; C-003
- **Would settle it:** Define Pr, subtract the non-switching terms and show saturation at or below 2Ps.
- **Summary:** An undefined, unsaturated charge far above 2Ps cannot show activation of switching.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
