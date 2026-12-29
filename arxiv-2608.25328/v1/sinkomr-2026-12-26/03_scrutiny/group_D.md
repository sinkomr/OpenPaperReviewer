# Phase 3: Group D, Gain under in-plane field

### D-01: Gain after exposure

**Claim (verbatim).** "we demonstrate that KTWPAs can provide high gain (>20 dB) over a multi-GHz bandwidth in spite of from multiple exposures to multi-Tesla fields." (Abstract)

**Internal evidence.** Table III: ramps to 2.5 T on Jan. 6 and 7. Fig. 4 top right (Jan. 9 data set) at 0 T exceeds 20 dB from about 6.0 to 8.7 GHz. The gain is the pump on/off ratio (p. 4), not net gain. The perpendicular chip reaches about 20 dB only at its 10 mT setting.

**Literature.** [C-002] defines true gain as on/off gain minus insertion loss.

**Alternatives.** None needed for on/off gain.

**Standard practice.** True gain alongside on/off (P-11); a pre-exposure reference would show whether exposure cost anything (P-13).

**Strongest reading.** As written, for on/off gain of the parallel chip, whose exposure was in plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 top right; Table III
- **Summary:** On/off gain above 20 dB from about 6 to 8.7 GHz at zero field after ramps to 2.5 T.

### D-02: Gain above 1 T

**Claim (verbatim).** "gain values >10 dB are achievable in fields over 1 T when oriented near parallel to the device plane" (Abstract)

**Internal evidence.** At 1.25 T the fixed-setting trace is above 10 dB over parts of 6–8.5 GHz, with spikes to about 17 dB (Fig. 4), and Fig. 5 has cells of 13–14 dB at 1.25 T (14.2 and 14.6 GHz, 350 µA). At 1.5 T the typical value is below 10 dB.

**Literature.** [C-001] reports lower true gain at 0.5–0.6 T in a similar device; true and on/off gain differ by the insertion loss.

**Alternatives.** None for the on/off value; net gain is lower by the unreported insertion loss.

**Standard practice.** Report net gain (P-11) and alignment (P-14).

**Strongest reading.** As written, for on/off gain of one chip.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 top right; Fig. 5
- **Summary:** On/off gain above 10 dB is visible at 1.25 T.

### D-03: Where the gain peaks

**Claim (verbatim).** "with peak gain achieved with an applied 0.25 T to 0.5 T field." (Abstract)

**Internal evidence.** Fixed settings (Fig. 4 top right): peak about 24 dB at both 0 and 0.25 T, about 19.5 dB at 0.5 T. Average over all settings (bottom right): about 20 dB at 0.25 T and about 15.5 dB at 0, 0.5 and 0.75 T. Best cell of Fig. 5 (colour-decoded, about ±0.5–1 dB): 23.4 dB at 0 T, about 26 dB (top of the colour scale) at 0.25 T, 21.6 dB at 0.5 T. The 26 dB cell is at 13.9 GHz, where the 0 T cells at high bias are negative; without that panel the 0.25 T best is 24.6 dB, about 1 dB above 0 T. At 14.6 GHz and intermediate bias, 0.5 T exceeds 0 T.

**Literature.** [C-001] sees a wider bandwidth with similar gain near 0.2–0.3 T, not higher gain.

**Alternatives.** The grid of bias and pump settings may sit closer to the optimum at 0.25 T than at 0 T; field-dependent impedance ripple; trapped flux from earlier ramps in the zero-field data (Fig. 5 has isolated low cells at 0 T, 310 µA).

**Standard practice.** Optimise each field separately on a grid fine and wide enough that optima are interior, and repeat (P-10).

**Strongest reading.** On the settings-average and the best setting, gain is highest at 0.25 T; at the fixed setting 0.25 T equals zero field. A peak at 0.5 T appears only at particular pump frequencies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5
- **Would settle it:** Separately optimised gain at 0, 0.25 and 0.5 T, repeated over several ramps.
- **Summary:** 0.25 T equals or exceeds zero field; 0.5 T does not, except at particular pump settings.

### D-04: Gain at 1 T

**Check.** Fig. 4 shows about 10–15 dB at 1.0 T at fixed settings and about 12 dB averaged over settings. The value is on/off gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 right column
- **Summary:** Fixed-setting and averaged gain at 1 T are both above 10 dB.

### D-05: Units in the conclusion

**Check.** The abstract and Figs. 4 and 5 give 0.25–0.5 T. The conclusion says mT, a factor of 1000 smaller. It is read as a typographical error.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: abstract and Fig. 4
- **Summary:** The units should be tesla; no data exist at 0.25 mT.

### D-06: The title

**Claim (verbatim).** "Operation of Unshielded Kinetic-Inductance Traveling-Wave Parametric Amplifiers in Multi-Tesla Fields" (Title)

**Internal evidence.** The highest field with gain data is 1.5 T (Table II), where fixed-setting gain is mostly about 7 dB and the average over settings about 3 dB. Table III lists ramps to 2.5 T for Ic (Jan. 6) and a parameter investigation (Jan. 7), with no gain data shown above 1.5 T; Table I stops at 1.25 T.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the operating range that the data cover (P-7).

**Strongest reading.** On/off gain was observed in in-plane fields up to 1.5 T, and survived exposure to 2.5 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; Table III; Figs. 4–5
- **Would settle it:** The Jan. 7 data between 1.5 and 2.5 T.
- **Summary:** Gain is reported only to 1.5 T, where it has mostly fallen; multi-tesla fields appear as exposures.

### D-07: Maintained gain

**Claim (verbatim).** "operation of an amplifier in a B-field requires a simple re-tuning of the pump-frequency bias point for optimal gain, and that gain is maintained even in the presence of a substantial magnetic field." (p. 5)

**Internal evidence.** Best cell at each field (Fig. 5, colour-decoded): 23.4 dB (0 T), 24.6 dB excluding one isolated cell (0.25 T), 21.6 dB (0.5 T), 21.4 dB (0.75 T), about 19.6 dB (1.0 T, an isolated 13.9 GHz cell; 18.6 dB without it), about 14 dB (1.25 T), about 10 dB or less (1.5 T). All are on/off values. No insertion loss against in-plane field is shown.

**Literature.** True gain is on/off gain minus insertion loss [C-002]; [C-001] finds insertion loss growing by several dB between 0 and 0.6 T in a similar device.

**Alternatives.** Part of the on/off gain may only offset added loss.

**Standard practice.** Report true gain, or loss at each field (P-11).

**Strongest reading.** On/off gain of about 20 dB can be recovered up to about 0.75 T by choosing bias and pump; it falls above that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5; C-002
- **Would settle it:** Unpumped transmission of the parallel chip against field, relative to a bypass line.
- **Summary:** Re-tuning does not restore gain above 0.75 T, and net gain under field is unknown.

### D-08: Best field per panel

**Claim (verbatim).** "The field that can achieve highest gain in each panel increases as a function of the pump frequency, occurring under 0.25 T at 14.1 GHz and 0.75 T at 14.6 GHz." (p. 7, Fig. 5 caption)

**Internal evidence.** Colour-decoded maxima (about ±0.5–1 dB): 13.9, 14.2 and 14.5 GHz peak at 0.25 T; 14.1 GHz has 21.4 dB at 0 T and 21.1 dB at 0.25 T; 14.6 GHz has 21.4 dB at 0.75 T and 21.1 dB at 0 T.

**Literature.** Not needed.

**Alternatives.** Scatter between cells (there are isolated outliers) can move a maximum between columns.

**Standard practice.** Plot the best gain and its field against pump frequency with uncertainties (P-2).

**Strongest reading.** At intermediate bias and 14.6 GHz, 0.25–0.5 T gives more gain than 0 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** A table of the maxima with repeat-measurement uncertainty.
- **Summary:** Most panels peak at 0.25 T, and the two exceptions are ties within colour resolution.

### D-09: Exclusion rule

**Claim (verbatim).** "that the negative result is excluded as the device is no longer superconducting." (p. 7, Fig. 5 caption)

**Internal evidence.** A point is dropped when one of three pump powers gives negative average gain and the others positive. No DC voltage or transmission record is used to show loss of superconductivity. The number of excluded points is not given.

**Literature.** Not needed.

**Alternatives.** Parametric oscillation, pump heating or an unstable operating point can also give negative on/off gain.

**Standard practice.** An exclusion rule based on an independent indicator, with the count excluded (P-6).

**Strongest reading.** Some settings gave anomalous negative gain and were left out of the average.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption
- **Would settle it:** The DC voltage at the excluded settings, and Fig. 5 without the exclusion.
- **Summary:** No independent sign of the normal state is shown, and the rule selects on the outcome.

### D-10: Shift of the optimum

**Claim (verbatim).** "As the field is increased, the optimal bias point moves to higher pump frequencies." (p. 4)

**Internal evidence.** Leaving aside the erratic 13.9 GHz panel, the best cell is at 14.2 GHz at 0, 0.25 and 0.5 T and at 14.6 GHz at 0.75, 1.0 and 1.25 T (colour-decoded). Isolated 13.9 GHz cells tie it at 0.75 T (21.4 dB) and exceed it at 1.0 T (19.6 against 18.6 dB). At 300 µA, 14.6 GHz overtakes 14.2 GHz already at 0.5 T.

**Literature.** Not needed.

**Alternatives.** See D-12 for the cause.

**Standard practice.** A finer frequency grid; 14.6 GHz is the edge of the range, so optima there may lie higher.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Apart from isolated 13.9 GHz cells, the best settings move from 14.2 to 14.6 GHz as field rises.

### D-11: Size of the re-tuning

**Claim (verbatim).** "In our operation, a 0.5T field requires a ∼ 400 MHz adjustment in tuning frequency." (p. 5)

**Internal evidence.** At 300 µA and 0.5 T, 14.6 GHz gives 19.8 dB and 14.2 GHz 15.8 dB. The best cell at 0.5 T is 21.6 dB at 14.2 GHz, 350 µA, against 20.3 dB at 14.6 GHz (colour-decoded).

**Literature.** Not needed.

**Alternatives.** Raising the bias substitutes for moving the pump.

**Standard practice.** State the bias at which the shift is quoted (P-6).

**Strongest reading.** At fixed intermediate bias, moving the pump from 14.2 to 14.6 GHz raises the 0.5 T gain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Optimum pump frequency against field at stated bias and power.
- **Summary:** The shift holds at bias near 300 µA but not for the best setting overall.

### D-12: Why the optimum pump moves

**Claim (verbatim).** "This behavior is consistent with a field-induced increase in the kinetic inductance of the amplifier. Consequently, the dispersion curve steepens and moves the signal-pump phase-matching condition to higher frequencies." (p. 4–5)

**Internal evidence.** No calculation is shown. The phase matching is set by a stopband made with stubs [C-002, C-003]. For a line of inductance L and capacitance C per cell, every such feature scales as (LC)^(-1/2), so δf/f = −δL/(2L). An 8% rise in L (the paper's perpendicular bound) gives −4%, or about −0.57 GHz at 14.2 GHz. The observed shift is +0.4 GHz.

**Literature.** [C-002] states that increasing bias raises L and the electrical length; [C-003] describes the stopband as a feature of the loading.

**Alternatives.** Added loss changing the pump level and the optimum (C-002 reports that a positive pump detuning compensates insertion loss in true gain); a change of effective I* and hence of the nonlinear phase term; impedance ripple. None is tested.

**Standard practice.** A coupled-mode calculation with the field-changed L_k; the paper already uses such a solver for L_k (P-5).

**Strongest reading.** The optimum pump frequency rises with in-plane field; its cause is open. The conclusion (p. 5) uses the observed shift, not this explanation, so correcting it leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3; C-002; C-003
- **Would settle it:** TWPASolver gain against pump frequency with L_k raised, and measured stopband position against in-plane field.
- **Summary:** A larger L_k would lower the line's dispersion features in frequency, the opposite of the observed shift.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
