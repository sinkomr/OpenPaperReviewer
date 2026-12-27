# Group D: Device measurements

### D-01: The trace shows these peaks; the input impedance is not

**Claim (verbatim).** "The HFO-BTO device delivers open-circuit voltage peaks of about +6 V and −8 V" (Abstract)

**Internal evidence.** Fig. 7b shows about +6/−8 V. The input impedance of the probe is not given, so the values are voltages as recorded and may understate true open-circuit values. One device.

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-4, P-13.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** The trace shows these peaks; the input impedance is not stated.

### D-02: 14 V is peak-to-peak; the peaks are +6 and −8

**Claim (verbatim).** "the device delivers open-circuit voltage peaks of about 14 V" (Conclusions)

**Internal evidence.** 6 + 8 = 14. No 14 V peak appears in Fig. 7b. Table 2 repeats 14 V beside literature values. Not marked headline: the abstract gives the correct numbers.

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-10.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; paper: Fig. 7b
- **Would settle it:** 
- **Summary:** 14 V is peak-to-peak; the peaks are +6 and −8 V.

### D-03: Arithmetic is consistent, but it is one device at one load with no

**Claim (verbatim).** "a power density of 24.31 µW cm⁻³ at a 4.7 MΩ load" (Abstract)

**Internal evidence.** P = V²/(R V_d) gives V = √(24.31e-6 W/cm3 × 0.28 cm3 × 4.7e6 Ω) = 5.66 V, 1.20 µA, 1.70 µW/cm2, matching the text. No V_L trace is shown; no load sweep, although the text says the matched load must be found from one. For C = ε0 εr A/d ≈ 15 pF, RC ≈ 71 µs, so V_L/V_OC ≈ 0.8 needs impact pulses of order RC or a source model not given. No short-circuit current is shown although one is said to have been recorded. Four significant figures without uncertainty.

**Literature.** No outside source needed.

**Alternatives.** Contact resistance, gap and alignment differences between devices.

**Standard practice.** P-3, P-4, P-13.

**Strongest reading.** One device gave about 24 µW/cm3 peak at 4.7 MΩ by the authors' reduction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; paper: Experimental, devices
- **Would settle it:** V_L traces and a load sweep on several devices, with probe impedance.
- **Summary:** Arithmetic is consistent, but it is one device at one load with no load-voltage data or uncertainty.

### D-04: Ratios are arithmetic on single devices at an unoptimized

**Claim (verbatim).** "This is 2.4 times the value for an identically fabricated BaTiO3 device (10.00 µW cm⁻³) and 8.7 times that of the HoFeO3 device (2.78 µW cm⁻³)." (Abstract)

**Internal evidence.** 24.31/10.00 = 2.43 and 24.31/2.78 = 8.74. Voltage ratio squared: (7/4.6)² ≈ 2.3. No replicate devices, so device-to-device spread is unknown. Power at one load can rank devices differently if their impedances differ. 'Identically fabricated' is weakened by different fibre diameters and morphologies.

**Literature.** No outside source needed.

**Alternatives.** Dispersion, thickness, contact and surface differences; triboelectric output is sensitive to all.

**Standard practice.** P-3, P-5, P-13.

**Strongest reading.** In one comparison at 4.7 MΩ the HFO-BTO device gave the highest output.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b, 7c
- **Would settle it:** At least three devices per material, each load-optimized, with thickness measured.
- **Summary:** Ratios are arithmetic on single devices at an unoptimized load.

### D-05: Peaks are steady over each 5 s

**Check.** Fig. 7b shows peak scatter of roughly ±0.3 V over 5 s per device. This says nothing about endurance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Summary:** Peaks are steady over each 5 s segment.

### D-06: Fibres stirred into uncured PDMS for 30 minutes cannot keep a layered

**Claim (verbatim).** "showing alternating HFO/BTO nanofiber layers embedded in PDMS between ITO-coated PET electrodes" (Figure 7a caption)

**Internal evidence.** Fabrication states that 5 wt% nanofibres or nanopowders were dispersed uniformly by vigorous mechanical stirring, then cast. The schematic shows intact alternating layers and copper contacts (text: silver paste). The SEM inset has no scale or caption detail. 'Nanofibers or nanopowders' leaves the filler form of each device unclear.

**Literature.** No outside source needed.

**Weight.** The Experimental section states the procedure; no conclusion rests on a layered architecture, so correcting the caption and schematic leaves them standing.

**Alternatives.** A different, unreported fabrication route for the device actually tested.

**Standard practice.** P-10.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Experimental, device fabrication; paper: Fig. 7a
- **Would settle it:** State the real architecture and filler form; show a cross-section of a tested film.
- **Summary:** Fibres stirred into uncured PDMS for 30 minutes cannot keep a layered mat.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
