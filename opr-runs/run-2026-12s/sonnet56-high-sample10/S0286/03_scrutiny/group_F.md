# Group F: Impedance spectroscopy

### F-01: Shape of the Nyquist plots

**Check.** Fig. 8 shows curves with no high-frequency semicircle and a nearly straight low-frequency part. The sentence describes what is plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Matches Fig. 8.

### F-02: Coupled ion-electron transport

**Check.** Charge storage in hexacyanometallates by electron transfer compensated by cation insertion is long established (the paper's [3, 4], recalled here, not re-read). The impedance shape itself does not prove it; no measurement here depends on it being new.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, Sec. 3.5
- **Summary:** Textbook behaviour of this material class.

### F-03: Impedance rises over tenfold from Fe to Ni

**Claim (verbatim).** "with the impedance increasing by more than one order of magnitude from FeHCF to NiHCF" (Abstract; Sec. 3.5; Table 5)

**Internal evidence.** The last (lowest-frequency) points in Fig. 8a are about (267, 600) ohm for FeHCF and (4010, 9380) for NiHCF, |Z| of 0.66 and 10 kohm, a factor of about 15 (reading ±50 ohm). One film per metal.

**Literature.** No source needed.

**Alternatives.** The factor may come from active amount or cracking (E-11); that bears on its cause, not on the measured values.

**Standard practice.** Replicates (P-12).

**Strongest reading.** On the three films measured, the low-frequency impedance differs by about 15-fold from FeHCF to NiHCF.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Summary:** The plotted spectra show the stated factor for these films.

### F-04: Fit errors below 10 %

**Claim (verbatim).** "The fitted spectra reproduce the experimental response with relative fitting errors below 10%" (Sec. 3.5)

**Internal evidence.** Evaluating Table 6 in the stated circuit at 0.1 Hz: the CPE impedance 1/(Q(2πf)^n) is 0.97, 9.3 and 2.6 kohm for Fe, Co, Ni. In parallel with R = 8.9 kohm this gives |Z| of only about 2.2 kohm for NiHCF, against about 10 kohm plotted. Four readings of the circuit and of the W unit were tried; none exceeds about 3.5 kohm for NiHCF (6 to 7 kohm even if values were per cm2 of a 0.5 cm2 electrode), and none reproduces the CoHCF point (3.6, 5.8 kohm). Only FeHCF comes close, with W as an admittance inside the parallel branch. Visibly, the drawn NiHCF and CoHCF fit lines also miss data by about 20 to 25 % in Fig. 8a.

**Literature.** Standard circuit algebra. [C-013] writes the semi-infinite Warburg with a coefficient σ; the admittance reading is the reviewer's own alternative.

**Alternatives.** A mistyped table, or a circuit or unit different from the one stated.

**Standard practice.** Report parameter errors, residuals and the units of each element (P-18).

**Strongest reading.** Some curve was fitted; the tabulated parameters do not describe the plotted data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 6, Fig. 8a; C-013
- **Would settle it:** Fit files with data points, model values and element definitions.
- **Summary:** The tabulated parameters cannot produce the plotted NiHCF and CoHCF impedances.

### F-05: Constant solution resistance

**Claim (verbatim).** "The fitted solution resistance remains nearly constant (𝑅𝑠 ≈ 18–20 Ω), confirming that the electrolyte contribution is essentially identical" (Sec. 3.5)

**Internal evidence.** Table 6 gives 18.0, 20.0, 18.1 ohm. Extrapolating Fig. 8b by eye gives about 12, 18 and 25 to 30 ohm (±4) for Fe, Ni, Co.

**Literature.** None needed.

**Alternatives.** The same electrolyte and cell should give the same value, so differences would point to cell geometry or fitting.

**Standard practice.** Errors on fitted Rs (P-18).

**Strongest reading.** The tabulated values are alike; the plotted intercepts agree less well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 8b, Table 6
- **Would settle it:** High-frequency data and fit errors.
- **Summary:** Plotted intercepts differ more than the tabulated values.

### F-06: Transport resistance rises almost a hundredfold

**Claim (verbatim).** "the transport resistance increases by almost two orders of magnitude from FeHCF to NiHCF" (Sec. 3.5)

**Internal evidence.** R in Table 6: 130 and 8900 ohm, a factor of 68. These parameters do not reproduce the spectra (F-04), and R describes an interfacial parallel branch in this circuit, not a transport resistance as such.

**Literature.** Semicircle resistance is usually read as charge transfer [C-013].

**Alternatives.** R and CPE parameters strongly correlate when no arc is resolved.

**Standard practice.** Fit errors and a model justified by the data (P-10, P-18).

**Strongest reading.** The raw spectra differ by about 15-fold at 0.1 Hz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-04
- **Basis:** paper: Table 6, Fig. 8a; C-013
- **Would settle it:** A reproducible fit with uncertainties.
- **Summary:** The factor comes from fit parameters that do not reproduce the data.

### F-07: CPE exponent falls from 0.80 to 0.60

**Claim (verbatim).** "The constant phase element exponent decreases systematically from 𝑛 = 0.80 for FeHCF to 𝑛 = 0.60 for NiHCF" (Sec. 3.5; Table 6)

**Internal evidence.** Table 6 gives 0.80, 0.72, 0.60, but F-04 applies. The raw curves do not show this order: the slope of the lowest-frequency points, as an angle, is about 67, 62 and 73 degrees for Fe, Co, Ni (rough reading; not the same quantity as n).

**Literature.** CPE behaviour has several physical origins [61, 62] [C-007, C-008], which the paper acknowledges.

**Alternatives.** n trades off against R, Q and W in a fit without a resolved arc.

**Standard practice.** Uncertainties on n and residuals (P-2, P-18, P-19).

**Strongest reading.** The fitted n values are reported, without a demonstrated fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Table 6, Fig. 8a; C-007; C-008
- **Would settle it:** Refit with errors; a phase-angle or Bode plot.
- **Summary:** n comes from a fit that does not reproduce the data.

### F-08: Warburg element shows diffusion limitation

**Claim (verbatim).** "the fitted Warburg element indicates diffusion-related transport limitations" (Sec. 3.5)

**Internal evidence.** Table 6 gives W in ohm s^-1/2 with values of 5e-4 to 1e-3. Read as a Warburg coefficient in that unit, |Z_W| at 0.1 Hz is about 2 milliohm (calculation: √2 σ/√ω), invisible beside kilohms. Read as an admittance (S s^1/2) it would be of order 1 to 3 kohm.

**Literature.** [C-013] writes the element with a coefficient σ. That some codes report it as an admittance is the reviewer's knowledge, not checked in this run.

**Alternatives.** The unit label is wrong and the element is an admittance; then it matters but is still poorly constrained.

**Standard practice.** State units and fit errors, compare with and without W (P-18).

**Strongest reading.** Not determinable from the table as given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 6; C-013
- **Would settle it:** The element definition used by the fitting software.
- **Summary:** As tabulated, the Warburg term is negligible, so it indicates nothing.

### F-09: No 45 degree region, so not semi-infinite diffusion

**Claim (verbatim).** "the absence of an ideal 45◦ region shows that transport cannot be described by classical semi-infinite Fickian diffusion" (Sec. 3.5)

**Internal evidence.** Fig. 8 shows no extended 45 degree part; the low-frequency slope is steeper. The dashed 45 degree guide in Fig. 8b has a slope of about 3.5 (74 degrees on equal axes), not 1; it looks near 45 degrees only because the axes are scaled differently. The legend calls it 'Fit (FeHCF)'.

**Literature.** A semi-infinite Warburg is a 45 degree line [C-013].

**Alternatives.** For a thin film, finite-length diffusion turning capacitive is the ordinary Fickian expectation and needs no heterogeneity.

**Standard practice.** Correct the guide line (P-18).

**Strongest reading.** Semi-infinite diffusion does not dominate in the measured window.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; C-013
- **Summary:** No 45 degree region is visible.

### F-10: Low-frequency real impedance 260 and 9000 ohm

**Claim (verbatim).** "The low-frequency real impedance increases from approximately 2.6 × 102 Ω for FeHCF to nearly 9.0 × 103 Ω for NiHCF" (Sec. 3.5; Table 5)

**Internal evidence.** Fig. 8a, captioned as the full frequency range, ends at Z' of about 267 ohm for FeHCF and 4.0 kohm for NiHCF; 9.4 kohm is the NiHCF value of -Z'', not Z'. CoHCF (3.6 kohm) agrees with Table 5. A lower-frequency NiHCF point could lie above the 10 kohm axis limit, which the caption's 'full range' excludes.

**Literature.** No source needed.

**Alternatives.** Z'' and Z' interchanged for NiHCF, or a clipped plot.

**Standard practice.** Tables and figures must agree (P-9, P-10).

**Strongest reading.** Z' at the lowest plotted frequency rises from about 0.27 to 4.0 kohm, about 15-fold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a, Table 5
- **Would settle it:** The tabulated spectrum down to 0.1 Hz.
- **Summary:** Fig. 8a shows 4.0 kohm, not 9.0 kohm, for NiHCF.

## Group F summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-06 and G-13 rest on F-03, F-04 and F-07.
- Registry changes made in this phase: F-10 split from F-03 (the two impedance values).
