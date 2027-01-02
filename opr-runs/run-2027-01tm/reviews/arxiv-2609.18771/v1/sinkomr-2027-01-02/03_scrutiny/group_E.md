# Phase 3: Group E, Figures of merit and significance

### E-01: Responsivity of about 8.7 mA/W

**Claim (verbatim).** "Room-temperature responsivity and detectivity of the photodetector are ~8.7 mA/W" (Abstract; p. 5; Conclusion)

**Internal evidence.** Calculation: with A = 4.0 × 2.0 mm² (not stated as the area used), R = 41.0 µA/(600 W/m² × 8×10⁻⁶ m²) = 8.5 mA/W; the six net currents of Fig. 2(b) give 8.66, 8.56, 8.69, 8.29, 8.32, 8.54 mA/W, which reproduces Fig. 3 and shows that the 8 mm² face is the area used. The six points of Fig. 3 are 8.66, 8.56, 8.69, 8.33, 8.32, 8.54 (±0.02): mean 8.52, and none exceeds 8.7, although the text calls 8.7 the average they scatter around. The 2 % difference is covered by the "~" of the claim and is smaller than the 1-2 µA spread between repeated cycles (C-03).

**Literature.** None needed.

**Alternatives.** Electrode-covered or shaded area would change A; longer illumination would raise I_ph.

**Standard practice.** Calibrated power, stated area, uncertainty (P-2, P-3). (Checklist: P-2, P-3, P-10, P-12.)

**Strongest reading.** A zero-bias current responsivity of about 8.5 mA/W for this device under these pulse lengths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2(b), p. 2 dimensions
- **Summary:** Fig. 2(b) and the sample face reproduce Fig. 3 (mean 8.5 mA/W, quoted as ~8.7); one device, pulses short of saturation, no stated power calibration or uncertainty.

### E-02: Responsivity nearly independent of intensity

**Claim (verbatim).** "The responsivity is weakly P-dependent and randomly scatters around average value" (p. 5, Fig. 3)

**Internal evidence.** 8.32-8.69 mA/W.

**Literature.** None needed.

**Alternatives.** A slight downward trend is compatible with θ = 0.98.

**Standard practice.** Error bars would show whether the scatter is noise. (Checklist: P-13.)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** R varies by about 4 % over a sixfold intensity range, as expected for a nearly linear response; the average value is judged in E-01.

### E-03: R agrees with other TI detectors

**Claim (verbatim).** "This value is in accordance with the R values of some photodetectors based on TI materials, listed in Refs. [3, 9]" (p. 5)

**Internal evidence.** The paper lists five values without bias or wavelength.

**Literature.** Ref. [9] Table 1 gives 2.45, 16.1 and 20.4 mA/W for Bi2Se3 forms at 532 nm and 0.6 V, and, for other topological-insulator-related entries, values from 3×10⁻⁵ to 2293 A/W, most of them 0.2 A/W or more [C-004]. The Bi2Te3/graphene 2.2 mA/W and Bi2Te2.7Se0.3/Si 1 mA/W values are not in ref. [9]; ref. [3] was not opened [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Like-for-like comparison. (Checklist: P-9.)

**Strongest reading.** Some published devices have responsivities of the same order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Compare only zero-bias devices, stating wavelength and mechanism.
- **Summary:** Some quoted values are in ref. [9], but were measured under 0.6 V bias at 532 nm, and the same table lists most TI-related devices at far higher responsivity.

### E-04: Detectivity of about 10^9 Jones

**Claim (verbatim).** "The detectivity of our photodetector is ~10^9 Jones." (p. 5; abstract; Conclusion)

**Internal evidence.** The formula D = R√(S/2eI_dark) reproduces 1.2×10^9 Jones. At zero bias it omits Johnson noise. Calculation at 300 K: i_J = √(4kT/R_dev); i_shot = √(2eI_dark) = 2.0×10⁻¹² A/√Hz for 13 µA. The two are equal at R_dev = 4.0 kΩ. For R_dev = 0.48 Ω, i_J = 1.9×10⁻¹⁰ A/√Hz and D* = R√S/i_n = 1.3×10^7 Jones. For 10^9 the device would need about 9 kΩ, some 2×10^4 times the flake resistance. The raw trace also shows current noise of order 1 µA (reading of Fig. 2(a)), far above shot noise for any plausible bandwidth.

**Literature.** D* is built on the noise current density; a shot-noise estimate is an assumption that must hold [C-001].

**Alternatives.** Large contact resistance would lower Johnson noise; it is not reported, and it would contradict neither formula nor data but needs showing.

**Standard practice.** Measured noise, or all noise terms (P-15). (Checklist: P-2, P-13, P-15.)

**Strongest reading.** A dark-shot-noise-only number of about 10^9 Jones, which is not the detector's detectivity unless shot noise dominates.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 5 formula, Fig. 2(a), Table S1, sample dimensions; C-001
- **Would settle it:** Measure the dark noise current spectral density at a stated bandwidth, or at least report device resistance and include Johnson noise.
- **Summary:** Noise was not measured; only dark-current shot noise is counted. Johnson noise of a device near the flake's 0.5 Ω would put D* near 10^7 Jones.

### E-05: Range from ref. [1]

**Claim (verbatim).** "This value falls in the 108-1013 Jones range, which corresponds to the detectivities of many the photodetector’s materials [1]." (p. 5)

**Internal evidence.** The range spans five orders of magnitude and so constrains little.

**Literature.** The text of ref. [1], read as arXiv:1304.5693, contains no "detectivity", "Jones", "responsivity" or "photodetector" [C-003].

**Alternatives.** A mis-numbered citation.

**Standard practice.** A source that reports the values. (Checklist: P-9.)

**Strongest reading.** No support from the cited source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Cite a photodetector benchmarking source.
- **Summary:** Ref. [1] is a review of topological-insulator physics and materials with no photodetector detectivity data.

### E-06: D falls, then rises

**Claim (verbatim).** "The D is firstly falling up to P=400 W/m2, and then starts increasing." (p. 5, Fig. 3)

**Internal evidence.** Digitised: 1.21, 1.10, 1.07, 0.99, 1.01, 1.15 ×10^9.

**Literature.** None needed.

**Alternatives.** Dark-baseline drift (see D-04).

**Standard practice.** Error bars. (Checklist: P-6, P-13.)

**Strongest reading.** As a description of the plotted values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The plotted values do fall from 1.21 to 0.99×10^9 and rise to 1.15×10^9; their origin is judged in D-04.

### E-07: Promising for photovoltaics

**Claim (verbatim).** "can be considered as promising material for photovoltaic applications." (Conclusion)

**Internal evidence.** No open-circuit voltage, I-V under light, efficiency or noise measurement is reported. The supplement itself calls the response slow. The estimated emf is microvolts if the flake dominates the resistance (D-02).

**Literature.** None needed.

**Alternatives.** A slow thermal detector could still be of some use; that is not what is claimed.

**Standard practice.** Performance metrics for the application named. (Checklist: P-7, P-14.)

**Strongest reading.** The flake gives a measurable zero-bias light response.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02, E-04
- **Basis:** paper: pp. 3-6, p. 8
- **Would settle it:** Identify the mechanism, then report open-circuit voltage, noise-referred D* and speed against like devices.
- **Summary:** No photovoltaic effect or power conversion is demonstrated, the detectivity is not established and the response takes about 100 s.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
