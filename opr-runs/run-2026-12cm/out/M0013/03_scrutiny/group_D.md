# Group D: Radiofrequency transistors

### D-01: RF device layout

**Check.** Fig. 4A–C show a submicrometre device with probe pads. The spacers' effect on capacitance is not quantified; no control without spacers is shown. The description of the layout itself stands. (P-11)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A–C
- **Summary:** Images and schematic show the described layout.

### D-02: −20 dB/dec roll-off

**Claim (verbatim).** "The current gain (|h21|) exhibits the expected -20 dB dec-1 roll-off" (p. 6, Fig. 4G)

**Internal evidence.** Above ≈100 MHz the data fall at roughly −18 to −20 dB/dec. Below it they are shallower: red from ≈19.5 dB at 28 MHz to 13.5 dB at 100 MHz is about −11 dB/dec. Both traces have outliers near 200 and 700 MHz, and the red trace drops steeply above 700 MHz. The fit range is not stated.

**Literature.** None needed.

**Alternatives.** Calibration or de-embedding error and probe resonances can give the outliers and slope changes; no open/short data are shown.

**Standard practice.** State calibration, fit range and show raw S-parameters. (P-4, P-11)

**Strongest reading.** A roll-off near −20 dB/dec over roughly 100–600 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4G
- **Would settle it:** Raw S-parameters with the calibration and fit window.
- **Summary:** The slope holds only over part of the band.

### D-03: Extrinsic f_T of 536 MHz (best device)

**Check.** Fig. 4G's extrinsic data cross 0 dB between about 500 and 600 MHz. Fig. 4H shows this is at the top of 16 devices (≈290–540 MHz, median ≈450 MHz). As a measured value of one device it stands; no uncertainty is given. The calibration is undescribed. (P-2, P-8)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4G, H
- **Summary:** Consistent with the plotted data for the best device.

### D-04: Intrinsic f_T of 1.2 GHz

**Claim (verbatim).** "The intrinsic cutoff frequency reaches fT,int = 1.2 GHz" (p. 7, Fig. 4G, I)

**Internal evidence.** The value is an extrapolation of one device's de-embedded |h21| (data end near 1 GHz). Fig. 4I shows one device of 16 at 1.2 GHz; the others are ≈0.43–1.0 GHz, median ≈0.7 GHz. The de-embedding method, structures and removed capacitances are not given. An order-of-magnitude check, gm/(2πC_ox·L) = 22 S/m / (2π × 1.9×10⁻³ F/m² × 0.7 µm) ≈ 2.6 GHz, shows 1.2 GHz is physically possible.

**Literature.** None needed.

**Alternatives.** Over-subtraction in de-embedding raises f_T,int.

**Standard practice.** Open and short structures and their S-parameters are needed (P-11). (P-4, P-8, P-11)

**Strongest reading.** One device gives about 1.2 GHz after an undescribed de-embedding; typical devices about 0.7 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4G, I
- **Would settle it:** The de-embedding procedure and structure data.
- **Summary:** Best of 16, extrapolated, with de-embedding not described.

### D-05: First stretchable RF transistors beyond 536 MHz / 1.2 GHz

**Claim (verbatim).** "the first stretchable radiofrequency transistors with extrinsic/intrinsic cutoff frequencies beyond 536 MHz/1.2 GHz" (Abstract; p. 2, p. 7, conclusion)

**Internal evidence.** 'Beyond' is not met: 536 MHz and 1.2 GHz are the highest of 16 devices (Fig. 4H, I), not floors. Stretchability of the RF structure is not shown (D-06).

**Literature.** A search found no earlier intrinsically stretchable transistor with measured f_T; absence cannot be proven. Stretchable diodes at 13.56 MHz exist [C-003] but are not transistors.

**Alternatives.** Not applicable to priority.

**Standard practice.** Report the distribution and strain data. (P-5, P-8, P-13)

**Strongest reading.** CNT transistors built from a soft stack reach f_T,ext up to ≈540 MHz (median ≈450 MHz) unstrained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4H, I; C-003
- **Would settle it:** RF data on strained devices and medians in the abstract.
- **Summary:** Best-device values written as floors, and no strain test.

### D-06: RF transistors are intrinsically stretchable

**Claim (verbatim).** "The first intrinsically stretchable radiofrequency transistors" (p. 6, section title; Fig. 1A, Fig. 4)

**Internal evidence.** No S-parameter, DC or image data show an RF-layout device under strain or after strain. Fig. 2K concerns other devices, at VDS −0.5 V. Fig. 4A, C show large probe pads whose material and stretchability are not stated, nor whether the substrate was on a carrier.

**Literature.** None needed.

**Alternatives.** The stack materials are those of the strained transistors, which makes some stretch tolerance likely; it does not show RF performance under strain, where geometry, overlap capacitance and lead resistance change.

**Standard practice.** A stretchable-RF claim normally shows f_T versus strain. (P-13)

**Strongest reading.** RF performance is shown for unstrained devices made with a stretchable-material stack.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 2K
- **Would settle it:** f_T and f_max of the RF devices at 0–50 % strain and after release.
- **Summary:** RF performance is never measured under or after strain.

### D-07: f_T and f_max scale with channel length

**Check.** All RF data shown are for ≈700 nm devices; no length series appears. (P-1)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 4
- **Would settle it:** f_T and f_max for several channel lengths.
- **Summary:** No channel-length data for RF are shown.

### D-08: f_T agrees with RO frequencies

**Check.** The RO oscillates at no more than 2.6 MHz and its stage-delay frequency is at most ≈26 MHz (Fig. 3M, N), 200 and 20 times below 536 MHz. The ring-oscillator channel length is not stated (the label on the Fig. 3J micrograph is too blurred to tell, for instance, 1.0 from 10 µm), and the loads differ from those of an RF test device, so they need not agree, and the figures show that they do not. (P-6)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3M, Fig. 3N, Fig. 4G
- **Would settle it:** A model linking f_T to stage delay with the RO's geometry and load.
- **Summary:** The numbers differ by more than a factor of 20.

### D-09: Comparable to flexible RF transistors

**Claim (verbatim).** "fT and fmax values for intrinsically stretchable transistors, comparable to previously reported flexible RF transistors (37-46), meeting and even surpassing the requirements for near-field wireless communication and RF signal processing (Fig. 4J)" (p. 7)

**Internal evidence.** Fig. 4J puts this work (≈0.54 GHz) above the IGZO points and below the plotted CNT, InAs, MoS2 and most ITO points (about 1–12 GHz). f_max is not quoted in the text; Fig. 4H shows f_max,ext ≈50–110 MHz, so power gain is lost near 100 MHz. 'Requirements for ... RF signal processing' are not defined.

**Literature.** Flexible aligned-CNT transistors with extrinsic f_T 152 GHz and f_max 102 GHz have been reported [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State f_max with f_T and the requirement being met. (P-5)

**Strongest reading.** f_T within the range of older flexible thin-film RF transistors, at its low end; f_max about 0.1 GHz; above 13.56 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4H, Fig. 4J; C-004
- **Would settle it:** A table of f_T and f_max, including recent flexible devices, and a stated application requirement.
- **Summary:** At the low end of the plotted set, far below recent flexible devices, f_max unquoted.

### D-10: Total resistance 58 kΩ·µm

**Check.** Fig. 4F shows 30 devices from ≈58 to ≈200 kΩ·µm; 58 is the minimum. Even the highest bar is about 8 times below, and the typical one about 15 times below, the plotted prior best (≈1.6×10³). The claim holds, with 58 read as a best value. (P-8)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4F
- **Summary:** The order-of-magnitude gap holds for typical devices.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
