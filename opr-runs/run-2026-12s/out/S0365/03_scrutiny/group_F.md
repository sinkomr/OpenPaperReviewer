# Phase 3: Group F, Stability and structure

### F-01: Endurance over 2500 cycles

**Claim (verbatim).** "While the hysteresis magnitude and ON/OFF ratio vary during extended cycling, the devices retain stable and repeatable resistive switching behavior" (2.4, p.13-14, Fig. 6a,b)

**Internal evidence.** Fig. 6b: HRS current at -0.5 V falls from the 1e-4 to 1e-3 A range in early cycles to about 1e-6 to 1e-7 A late (read, +/- half a decade). Neither compliance nor device count is stated.

**Literature.** Endurance should show each state per cycle, for several devices [C-008].

**Alternatives.** Gradual irreversible change (also seen in Fig. 6d).

**Standard practice.** R_HRS, R_LRS at a read voltage versus cycle (P-13).

**Severity note.** The drift is stated in the claim's own sentence (2.4, p.13-14, 'vary during extended cycling'), and continued switching is visible in Fig. 6a,b. The missing device count is rated under B-05.

**Strongest reading.** One device kept switching for about 2540 cycles, with large drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b; C-008
- **Would settle it:** Read-resistance versus cycle for several devices.
- **Summary:** Switching persists, but the high-resistance current drifts over orders of magnitude and no state-versus-cycle plot is given.

### F-02: Retention to 4e4 s

**Claim (verbatim).** "retention tests confirmed stable preservation of both the HRS and LRS for up to 4×104 s, demonstrating excellent nonvolatile memory characteristics" (2.4, p.14, Fig. 6c)

**Internal evidence.** HRS falls from about 5e-5 to 7e-7 A; LRS rises from 36 to about 50 mA. LRS near 50 mA may be at the 50 mA compliance, in which case its flatness says little.

**Literature.** Not needed.

**Alternatives.** Compliance clipping.

**Standard practice.** State read voltage, compliance and devices (P-14).

**Strongest reading.** The two states remain distinct for 4e4 s at room conditions in one test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Would settle it:** Read voltage and compliance for Fig. 6c.
- **Summary:** The states stay well separated, but HRS drifts about 70-fold and read voltage is unstated.

### F-03: Morphology of aged device

**Claim (verbatim).** "the aged device (Figure 6d, bottom) exhibits noticeable swelling of the switching layer, and the regions highlighted by circles suggest local material fragmentation" (2.4, p.14, Fig. 6d)

**Internal evidence.** The aged image shows a thicker, lumpy top region; the fresh image shows only AgBiS2 on ITO, with no PMMA or Ag evident. It is unclear whether the layers compared are the same. One image each, no thickness values.

**Literature.** Not needed.

**Alternatives.** Cleaving damage, the PMMA/Ag layers in the aged image, another spot or device.

**Standard practice.** Matched unswitched and switched electrodes on one substrate (P-4).

**Strongest reading.** The aged specimen looks different from the fresh one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Would settle it:** Several cross-sections of switched and unswitched electrodes on one substrate, with EDS.
- **Summary:** A rougher aged cross-section is visible; swelling and fragmentation are not quantified on a matched sample.

### F-04: Morphology driven by filaments

**Claim (verbatim).** "post-operando structural analysis reveals substantial morphological evolution of the switching layer driven by repeated filament formation and rupture" (Abstract)

**Internal evidence.** Two cross-sections are compared. No unswitched aged control, no composition map, no link to filament locations. The body says 'likely associated', weaker than the abstract's 'driven by'.

**Literature.** Not needed.

**Alternatives.** Ambient ageing over four days, Joule heating, electrode diffusion, cleaving.

**Standard practice.** Unswitched control from the same substrate (P-4).

**Strongest reading.** The cycled specimen shows different morphology from the pristine one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d; 2.4 p.14
- **Would settle it:** An equally aged, unswitched electrode on the same substrate, imaged the same way.
- **Summary:** No aged-but-unswitched control, so switching, ageing, heating and preparation cannot be separated.

### F-05: Cause of variability

**Claim (verbatim).** "continuous structural rearrangements within the switching layer contribute to cycle-to-cycle variations in the device characteristics" (2.4, p.14)

**Internal evidence.** No correlation of switching statistics with structure or with the calculated barrier spread.

**Literature.** None.

**Alternatives.** Stochastic filament formation without structural change.

**Standard practice.** Correlate across devices (P-5).

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; 2.4
- **Would settle it:** Variability against structural change over several devices.
- **Summary:** Variability is not correlated with any structural measure.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
