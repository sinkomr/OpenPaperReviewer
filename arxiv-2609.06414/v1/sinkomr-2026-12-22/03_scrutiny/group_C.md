# Group C: DC characteristics

### C-01: Maximum drain current

**Claim (verbatim).** "The devices exhibited a maximum drain current of 54 mA/mm" (Abstract, second sentence)

**Internal evidence.** Top curve reads 54.5 ± 0.3 mA/mm at 10 V, still rising. The value holds for the LGD = 3 µm device; which gate voltage it was taken at is in doubt (C-07).

**Literature.** No outside source is needed beyond those named in the basis.

**Alternatives.** No ordinary alternative changes the reading.

**Standard practice.** Number of devices is not stated; optional for a single-device value. (Checklist P-16.)

**Strongest reading.** One LGD = 3 µm device reached 54 mA/mm at 10 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows 54 mA/mm at VDS = 10 V.

### C-02: On-resistance

**Claim (verbatim).** "an on-resistance of 149 Ω∙mm" (Abstract, second sentence)

**Internal evidence.** The line in Fig. 3a spans VDS ≈ 2.3–4.4 V. Vector readings of the top curve give V/I ≈ 385, 327 and 252 Ω·mm at 0.25, 0.5 and 1 V: the curve is superlinear near the origin. The slope 3–5 V is about 152 Ω·mm, extrapolating to a voltage offset of about 0.5 V.

**Literature.** Differential on-resistance is used in benchmarking [C-004], but the paper does not say which definition it uses and does not mention the knee.

**Alternatives.** A barrier at the regrowth/channel interface or contacts (consistent with B-07; hypothesis).

**Standard practice.** State the definition and bias; show the low-bias region (P-19). (Checklist P-19.)

**Strongest reading.** The differential on-resistance at VDS ≈ 2–4 V and the highest gate bias is 149 Ω·mm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Low-VDS output data and RON defined at a stated current or voltage.
- **Summary:** 149 Ω·mm is the slope above a knee; V/I is 250 Ω·mm at 1 V and higher below.

### C-03: Threshold voltage

**Claim (verbatim).** "The transfer characteristics exhibited a threshold voltage of −0.7 V, using a 1 mA/mm drain current." (Sec. III, p.2)

**Internal evidence.** From the vector path of the black curve: 1 mA/mm at VG = −1.26 ± 0.05 V; at −0.7 V the current is about 3.4 mA/mm.

**Literature.** None needed.

**Alternatives.** A different device or sweep was used for the number.

**Standard practice.** Value and figure should agree. (Checklist P-13, P-14.)

**Strongest reading.** VT ≈ −1.3 V at 1 mA/mm for the plotted sweep.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** State which sweep gave −0.7 V.
- **Summary:** Fig. 3b crosses 1 mA/mm at about −1.26 V.

### C-04: Subthreshold slope

**Claim (verbatim).** "a minimum subthreshold slope of 94 mV/dec" (Abstract, second sentence)

**Internal evidence.** The steepest part of the plotted curve gives about 93–95 mV/dec; the drawn fit line corresponds to about 100 mV/dec.

**Literature.** No outside source is needed beyond those named in the basis.

**Alternatives.** No ordinary alternative changes the reading.

**Standard practice.** Adequate for the claim as written.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Local slopes read from the curve are about 93–100 mV/dec.

### C-05: On/off ratio

**Claim (verbatim).** "an ION/IOFF ratio exceeding 108" (Abstract, second sentence)

**Internal evidence.** 29 mA/mm / 1.5e-7 mA/mm = 1.9e8; the off current is at the instrument floor, so the ratio is a lower bound.

**Literature.** No outside source is needed beyond those named in the basis.

**Alternatives.** No ordinary alternative changes the reading.

**Standard practice.** Adequate for the claim as written.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** 29 mA/mm over a floor of 1.5e-7 mA/mm is about 2e8.

### C-06: Peak transconductance

**Check.** Fig. 3a curve spacing at 10 V: about 5.3 mA/mm per 0.5 V = 10.6 mS/mm; Fig. 3b from 0 to 2 V gives a similar slope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Recomputed from Fig. 3 at about 11 mS/mm.

### C-07: Gate bias of the output curves

**Claim (verbatim).** "VG = 8V to -2V" (Fig. 3a label, p.2)

**Internal evidence.** Same nominal device and VDS = 10 V. Fig. 3b gives 29 mA/mm at VG = +2 V and 8.8 at 0 V. In Fig. 3a, counting 21 curves down from 8 V in 0.5 V steps, the curve labelled +2 V carries 2.8 mA/mm and the one labelled 0 V about 0.2; 29 and 9 mA/mm belong to the curves labelled about +5 V and +3 V. Reading uncertainty (±0.5 mA/mm) cannot close a factor of 10.

**Literature.** None needed.

**Alternatives.** (a) Labels are wrong (for example the sweep was 5 V to −5 V; hypothesis). (b) The threshold moved about 3 V between sweeps through charge trapping. (c) The panels are from different devices. Nothing in the paper separates these.

**Standard practice.** Consistent bias labels, or a stated shift with sweep order. (Checklist P-12, P-14.)

**Strongest reading.** Both panels show transistor action with similar gm; they cannot both be as labelled for one stable device.

**Severity.** Minor (set in Phase 7). The abstract quotes 54 mA/mm, 94 mV/dec and the on/off ratio without a gate bias, each read from a plotted curve, and Sec. IV rests on breakdown and figure of merit, so these stand whichever label is wrong. A real 3 V threshold shift (a hypothesis) would be a stability matter the authors should report.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** Repeat output and transfer sweeps in a stated order on one device; publish the raw files.
- **Summary:** Output labels and transfer curve differ by about 3 V in gate voltage.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
