# Phase 3: Group D, Devices

### D-01: 80 nm is the best thickness

**Claim (verbatim).** "Active layer thickness experiments identified 80 nm as the optimal thickness for the TeOx:Se(10 wt%) layer within the explored range" (Results p.11, Table S5)

**Internal evidence.** Table S5: 20, 40 and 120 nm give no device; 60 nm 0.19%, 80 nm 0.52% (traced 0.40%), both at 1.5 h.

**Alternatives.** Thickness optimum may move with annealing.

**Standard practice.** Cross the two variables.

**Strongest reading.** At 1.5 h, 80 nm is better than 60 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S5
- **Would settle it:** Thickness series at 9 h including 100 nm, with several devices each.
- **Summary:** Only 60 and 80 nm worked, and only at 1.5 h.

### D-02: Parameters of the 1.5 h cell

**Claim (verbatim).** "Cells annealed for 1.5 h yielded VOC = 0.26 V, JSC = 5.69 mA cm-2, FF = 0.35, and PCE = 0.52%" (Results p.11, Fig. 3b-c)

**Internal evidence.** Traced curve: Jsc 5.72, Voc 0.259, maximum power 0.401 mW cm-2 at 0.137 V and 2.93 mA cm-2, so FF 0.27 and PCE 0.40%. Voc and Jsc agree; FF and PCE do not.

**Alternatives.** A different device than the plotted one; the legend beside the curve assigns the numbers to it.

**Standard practice.** Table values should follow from the curve (P-7).

**Strongest reading.** Voc 0.26 V, Jsc 5.7 mA cm-2, FF 0.27, PCE 0.40%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3c
- **Would settle it:** Release the J-V data and recompute.
- **Summary:** The plotted curve gives FF 0.27 and PCE 0.40%.

### D-03: Voc and Jsc of the 9 h cell

**Claim (verbatim).** "yielding an open-circuit voltage of 0.50 V, a short-circuit current density of 8.50 mA cm-2" (Abstract)

**Internal evidence.** The traced curve gives 0.504 V and 8.56 mA cm-2. Integrating the traced EQE with the ASTM G173 global spectrum [C-013] gives 8.04 mA cm-2, 6% lower. No device statistics.

**Alternatives.** Spectral mismatch of the simulator; the EQE check bounds it at a few percent.

**Standard practice.** Statistics (P-5) would be expected; values here are for one device.

**Strongest reading.** The plotted cell has Voc 0.50 V and Jsc about 8.0-8.6 mA cm-2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 3d, 3e
- **Summary:** Traced 0.504 V and 8.56 mA cm-2; EQE gives 8.04.

### D-04: Fill factor 0.44 and efficiency 1.87%

**Claim (verbatim).** "a fill factor of 0.44, and a maximum power conversion efficiency of circa 1.87%" (Abstract; Fig. 3c-d, Table S6)

**Internal evidence.** Traced red curve (same in 3c and 3d): Jsc 8.56, Voc 0.504; J = -6.92 at 0.1 V, -5.32 at 0.2 V, -4.47 at 0.25 V, -3.66 at 0.3 V, -2.10 at 0.4 V. Maximum power 0.259 V x 4.33 mA cm-2 = 1.12 mW cm-2, so FF = 1.12/(8.56 x 0.504) = 0.26 and PCE = 1.12% at 100 mW cm-2. A PCE of 1.87% would need about 7.5 mA cm-2 at 0.25 V, where the curve has 4.5. The curve is close to a straight line, for which FF is 0.25.

**Alternatives.** A different scan or device could reach FF 0.44, but none is shown, and the legend attaches 0.44 and 1.87% to this curve.

**Standard practice.** Efficiency must follow from the reported J-V (P-10).

**Strongest reading.** The demonstrated efficiency is about 1.1%.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 3d
- **Would settle it:** Publish the raw J-V sweep(s) of the champion cell, both directions, with device statistics.
- **Summary:** The plotted J-V curve gives FF 0.26 and PCE 1.12%.

### D-05: Fourfold gain over 1.5 h

**Claim (verbatim).** "representing an approximately fourfold improvement over the 1.5 h control cell" (Conclusion)

**Internal evidence.** 1.87/0.52 = 3.6 from the table; 1.12/0.40 = 2.8 from the curves.

**Alternatives.** Device-to-device variation.

**Standard practice.** Distributions for both conditions.

**Strongest reading.** The 9 h cell is about 2.8 times as efficient as the 1.5 h cell.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Device statistics for both anneal times.
- **Summary:** Plotted curves give 1.12/0.40 = 2.8.

### D-06: Voc, Jsc and FF all improve

**Claim (verbatim).** "The simultaneous increases in VOC, JSC, and FF are consistent with reduced recombination losses and improved carrier collection" (Results p.11)

**Internal evidence.** Traced FF is 0.27 (1.5 h) and 0.26 (9 h).

**Alternatives.** A shunted or field-dependent-collection device keeps FF near 0.25 while Voc rises.

**Standard practice.** Resistance analysis.

**Strongest reading.** Voc and Jsc increase with the longer anneal; FF does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Light J-V with series and shunt resistance analysis on several devices.
- **Summary:** Voc and Jsc rise; FF is essentially unchanged.

### D-07: 10 wt% Se is the best of those tried

**Claim (verbatim).** "10 wt% Se provided the best results" (Results p.11, Fig. 3d)

**Internal evidence.** The ranking 10 > 20 > 3 wt% holds with traced values, one device each; the margin over 20 wt% is smaller than the table states.

**Alternatives.** Device scatter.

**Standard practice.** Statistics.

**Strongest reading.** Among the curves shown, 10 wt% is best.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Plotted curves give 0.22, 1.12, 0.83%.

### D-08: Parameters of the 3 wt% cell

**Claim (verbatim).** "3 6.5 0.20 0.24 0.31" (Table S7, SI-12)

**Internal evidence.** The 3 wt% curve crosses 0 V at 4.33 mA cm-2 and 0 current at 0.200 V; FF 0.25 gives PCE 0.22%, against 6.5 and 0.31% in the table.

**Alternatives.** Wrong curve plotted or wrong table entry.

**Standard practice.** Consistency (P-6).

**Strongest reading.** Jsc 4.3 mA cm-2 and PCE 0.22% for the plotted cell.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Table S7
- **Would settle it:** Correct the table or the curve.
- **Summary:** Plotted Jsc is 4.3, not 6.5 mA cm-2.

### D-09: Se needed for defect suppression

**Claim (verbatim).** "indicating that sufficient Se incorporation is required for defect suppression and carrier transport optimisation" (Results p.11)

**Internal evidence.** No defect or transport measurement is made at 3 or 20 wt% except impedance arcs without a model.

**Alternatives.** Absorption, carrier density or morphology.

**Standard practice.** Measure the named quantities.

**Strongest reading.** Devices depend on Se content.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S7
- **Would settle it:** XPS, mobility or trap density against Se content.
- **Summary:** Device ranking does not measure defects or transport.

### D-10: Photocurrent from 300 to 1000 nm

**Claim (verbatim).** "with broadband photocurrent generation from 300 to 1000 nm" (Abstract)

**Internal evidence.** EQE of the 9 h cell is 33% at 350 nm, 22% at 600, 18% at 800, 14% at 900 and about 5% at 1000 nm.

**Alternatives.** None material.

**Standard practice.** Met.

**Strongest reading.** Photocurrent spans 300-1000 nm with EQE of at most about 33%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** EQE is non-zero over the whole range.

### D-11: EQE integral agrees with Jsc

**Claim (verbatim).** "the integrated current agrees with the JSC extracted from the J–V characteristics under simulated solar irradiation" (Results p.11, Fig. 3e)

**Internal evidence.** Integration of the traced EQE with ASTM G173 gives 8.04 (9 h) and 4.99 mA cm-2 (1.5 h), matching the dashed curves; 6% and 13% below the J-V values.

**Alternatives.** KG-5 referenced calibration for an absorber reaching 1000 nm invites spectral mismatch, which may explain the offset.

**Standard practice.** Report a mismatch factor (P-12).

**Strongest reading.** Agreement within 6-13%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-013
- **Summary:** Recomputed 8.04 vs 8.56 and 4.99 vs 5.72.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
