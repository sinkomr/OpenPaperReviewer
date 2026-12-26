# Phase 3: Group E, Field logs from other magnets

### E-01: The body says both portions of the hold could be determined 

**Claim (verbatim).** "Final-hold data from 17 Siemens magnet sessions confirmed the voltage dependence of effective PCS resistance." (Abstract; §6.2, p.26)

**Internal evidence.** §6.2: 17 of 21 sessions yield R_low. 'In all 11 sessions where both portions can be determined' the higher-voltage resistance is 4.5-10.7 Ω against 2.5-5.7 Ω. A voltage dependence needs two values, so 11 sessions bear on it. No per-session values, voltages or uncertainties are given.

**Literature.** None.

**Alternatives.** The two portions also differ in time since overcurrent removal and in supply settling; thermal relaxation or regulator transients could raise the early estimate (see E-02).

**Standard practice.** A table of the 11 pairs with voltages would be expected (P-10, P-19).

**Strongest reading.** In 11 sessions the effective resistance estimated on the earlier, higher-voltage part of the hold exceeded that of the low-voltage tail.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §6.2
- **Would settle it:** Replace 17 by 11 and tabulate the pairs with their voltage windows.
- **Summary:** The body says both portions of the hold could be determined in only 11 sessions; 17 is the number with a low-voltage estimate.

### E-02: The direction matches self-heating

**Claim (verbatim).** "The effective resistance of the heater-on branch increases with node voltage along a single hold, providing a field manifestation of the same self-heating mechanism." (§9, p.33; §6.2)

**Internal evidence.** §6.2 calls the agreement qualitative. Voltage falls with time along the hold, so the two cannot be separated.

**Literature.** None.

**Alternatives.** Cooling of the switch or its surroundings with time, or bias of the linear balance during regulator settling.

**Standard practice.** A check at equal time and different voltage, or a quantitative comparison, would separate these.

**Strongest reading.** The resistance estimate falls along the hold, consistently with self-heating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6.2, §5.5
- **Would settle it:** Compare holds that reach the same voltage at different times.
- **Summary:** The direction matches self-heating, but time-dependent alternatives are not tested and no voltages are given.

### E-03: This is the L/R relaxation of the stated circuit

**Check.** For constant I_psu the node equation gives an exponential with τ = L/R. 26.39/2.0 = 13.2 s, and 0.263 exp(-26/13.2) = 0.037 A against 0.041 A observed (Fig. 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §4.3, Fig. 4
- **Summary:** This is the L/R relaxation of the stated circuit; one data point agrees within about 12%.

### E-04: A descriptive median over 17 sessions

**Claim (verbatim).** "the median margin after source settling was 3.6 τ ." (Abstract; §6.2, p.27)

**Internal evidence.** §6.2 gives median 3.6 and minimum 2.4 τ_low. exp(-3.6) = 0.027.

**Literature.** None.

**Alternatives.** R_low error scales τ directly.

**Standard practice.** The definition of 'supply settled' and a table would let a reader recompute it (P-2). This is a missing detail, not a contrary finding.

**Strongest reading.** The median elapsed time before heater-off was 3.6 L/R_low in these 17 sessions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §6.2
- **Summary:** A descriptive median over 17 sessions; the settling criterion and per-session values are not given.

### E-05: The estimate is a few millivolts over an ohmic value with no

**Claim (verbatim).** "the Isw calculated at the command time is a conservative upper bound on the final mismatch of the captured current." (§6.2, p.26; §8; §9)

**Internal evidence.** Median V_node before the command is about 5 mA × 3.5 Ω = 18 mV, after subtracting R_lead I_psu ≈ 1.2 V. §6.1 reports median R_lead of 2.288 mΩ from shorted-node episodes and 2.542 mΩ from persistent-mode tails; 0.25 mΩ at 467 A is 119 mV. The groups are different subsets and the paper takes R_lead per session from the tail, with about 0.2% drift. The 10% gap is not explained. §8 says no complete uncertainty budget exists. §3.5 does estimate the thermal drift of V_l behind R_lead at about 0.2%, or about ±0.5 mA of residual current at 500 A, a tenth of the 5 mA median.

**Literature.** None.

**Alternatives.** A lead resistance that differs between hold and tail (temperature, current history) would shift V_node by more than the signal.

**Standard practice.** An upper bound needs the uncertainty of V_node (P-4). The physical argument that later cooling only transfers more current assumes no sign change.

**Defence.** §3.5 answers most of the lead-resistance objection: R_lead comes from each session's own tail, with about ±0.5 mA from drift, so the difference between medians of different subsets does not apply to a single session. Offsets, the uncertainty of R_low and slow coupled currents remain unquantified. The wording 'upper bound' needs a caveat; the 10.7 ppm figure stands as an estimate.

**Strongest reading.** The estimated residual at the command time has a median of 10.7 ppm, with only the drift term of its uncertainty quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.5, §6.1, §6.2, §8
- **Would settle it:** Propagate the offset and R_low uncertainties with the drift term per session; or measure the field.
- **Summary:** The paper quantifies lead-resistance drift (about ±0.5 mA) but has no complete budget, so 'conservative upper bound' is stronger than shown.

### E-06: The medians differ by 10%

**Claim (verbatim).** "Agreement in order of magnitude supports use of the shorted-node signature at operating current" (§6.1, p.24)

**Internal evidence.** 2.288 against 2.542 mΩ, from different subsets and possibly different magnets.

**Literature.** None.

**Alternatives.** Different magnets, or lead temperature.

**Standard practice.** A comparison within the same sessions would be expected.

**Strongest reading.** Both signatures give lead resistances of a few milliohms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6.1
- **Would settle it:** Compare the two R_lead estimates session by session.
- **Summary:** The medians differ by 10%, about 0.12 V at operating current, which order-of-magnitude agreement does not address.

### E-07: The steps exceed what the slow coil inductance allows by 5-4

**Claim (verbatim).** "18 selected field events on 12 magnets contained a fast component of power-supply current that cannot be explained by coil inductance" (§6.3; §9, p.33; Figs 14, 15)

**Internal evidence.** Margins and residual median (0.711 A) recompute from the Appendix A table; selection and exclusions are disclosed. In Fig. 1c the offset from the coil integral persists for the 25 s shown.

**Literature.** Coupled currents can change a superconducting magnet's apparent inductance in fast transients [C-011]; the paper does not discuss this.

**Alternatives.** Eddy or coupled-coil currents would let the terminal current step, but that part should decay; it does not over 25 s. A parallel resistance of a few ohms matches the step sizes.

**Standard practice.** A check of the residual's decay over longer times would close this (P-26).

**Strongest reading.** A sustained current component, not carried through the coil's inductance, follows the voltage steps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 1c, 15; App. A; C-011
- **Summary:** The steps exceed what the slow coil inductance allows by 5-46 times, and the offset persists at constant voltage.

### E-08: Stated as an assumption

**Check.** §8 states that another unresolved parallel path would be indistinguishable. Residual over voltage step is of the order of the heater-on resistances measured on the Avanto.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §8, Fig. 2
- **Summary:** Stated as an assumption; the size of the residual fits a switch of a few ohms.

### E-09: A negative result that the paper correctly says is not a tes

**Check.** The paper states the search signature and says this does not test the boundary. The per-session search output is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §6.1, §8
- **Summary:** A negative result that the paper correctly says is not a test of the criterion.

### E-10: One magnet listed as Avanto has L = 36.34 H

**Claim (verbatim).** "Inductances were determined in advance from ramps in each magnet’s own logs" (App. A, p.36, table)

**Internal evidence.** M04 (Avanto) has 36.34 H, close to the Espree values of 36.7 H.

**Literature.** None.

**Alternatives.** A different magnet variant or a mislabelled family.

**Standard practice.** A note would be expected.

**Strongest reading.** The method is stated; one entry needs checking. Events B17 and B18 keep margins above 5 even with 26 H.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: App. A table
- **Would settle it:** Check the family label or inductance of M04.
- **Summary:** One magnet listed as Avanto has L = 36.34 H, unlike the other Avantos (25.9-26.3 H), without comment.

## Group E summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
