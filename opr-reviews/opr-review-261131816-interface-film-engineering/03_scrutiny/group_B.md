# Group B: Device fabrication and STEM

### B-01: Cap removal and Ti(Ox)/CoFe deposition

**Check.** The process is described step by step (pp. 4–5, Fig. 2), with the Ar+ energy and dose and the air-exposure history not given (P-41). The interlayer is described as "Ti (or TiOx) layer (1-2 nm)" while Table 2 lists Ti(2); which samples had Ti and which TiOx is not stated. The statement of what was done stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Feature sizes down to 100 nm

**Claim (verbatim).** "with feature sizes down to 100 nm" (Abstract)

**Internal evidence.** Feature size is "defined as the width of the TiN channel and of the CoFe electrode" (p. 7). The only SEM image is of a 250 nm device (Fig. 2g) and the STEM lamella is from a 250 nm device (Fig. 3). No image or measured width of a 100 nm device is shown; Fig. 4d and Table 2 label devices by nominal size. The mask (Fig. S9) shows a scale bar of 0.4 µm only.

**Literature.** Not needed.

**Alternatives.** EBL-defined lines often come out wider than drawn after lift-off and etching; the actual width enters the Pt comparison and the scaling statement (C-07, E-02), since the signal scales roughly as 1/w ([38], C-001).

**Standard practice.** SEM of each measured device, or at least a representative 100 nm device, with measured widths (P-5).

**Strongest reading.** Devices were patterned with a nominal 100 nm width; the realised width is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, Fig. 4d, p. 7
- **Would settle it:** SEM images with measured channel and electrode widths of the 100 nm devices in Table 2.

### B-03: No significant cracking under the CoFe

**Check.** Fig. 3b and Fig. S3 show a continuous GeTe layer under CoFe in one 250 nm GeTe1/Ti device, without visible cracks, in contrast to the disorientation the earlier Sb2Te3 work reported under thick CoFe ([31], C-002). One lamella from one device (P-29); 100 nm devices and GeTe2 devices were not imaged. The CoFe thickness of the imaged device is not stated (S3 calls it "a thick CoFe layer").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Yield improved from 5% to 15%

**Claim (verbatim).** "Reducing the CoFe thickness also improved the device yield, from 5% to 15%." (p. 6)

**Internal evidence.** No device counts, no CoFe thicknesses before and after, no definition of a working device. The stacks in Table 2 list CoFe(20); S2's device lists CoFe(10)/Ti(20); S3 says "a thick CoFe layer does not degrade the GeTe crystal quality here", which sits awkwardly with the main text's account of reducing CoFe thickness.

**Literature.** None.

**Alternatives.** Yield also depends on lithography and lift-off runs; with a 15% yield and N = 3–5 measured devices per condition, very few devices were made per condition or many failed.

**Standard practice.** P-19, P-37: numbers fabricated, measured and working.

**Strongest reading.** Asserted only.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Table 2; S2; S3
- **Would settle it:** A table of devices fabricated and working for each CoFe thickness and sample.

### B-05: Good interfaces, no detectable intermixing

**Check.** Fig. 3c–h and Figs. S4–S5 show distinct Ge, Te, Ti, Fe and Co bands with no Co or Fe signal visible inside GeTe at the map's sensitivity. S3 adds that some oxygen is visible within GeTe and that residual Sb remains at the top. No line profiles, quantification or detection limit are given (P-29), and one device was examined. For a statement about the imaged device at EDX-map sensitivity this is adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: The Ti interlayer suppresses intermixing

**Claim (verbatim).** "Neither element is resolved within the GeTe, confirming that the Ti interlayer suppresses intermixing between the ferromagnet and the interconversion layer." (Fig. 3 caption)

**Internal evidence.** Only a Ti-interlayer device was imaged. There is no STEM/EDX of a sample-1 device (CoFe directly on GeTe), so the paper does not show that intermixing occurs without Ti; the absence of intermixing with Ti cannot by itself show that Ti is what prevents it. S5/Fig. S8 also state that at the channel sidewall CoFe contacts GeTe and TiN through a native oxide, not through the Ti layer.

**Literature.** [31] (C-002, full text) reports, for Sb2Te3, that where "the continuity of the TiOx layer has been broken" Fe atoms are present in Sb2Te3, and no signal without a TiOx barrier. This supports Ti(Ox) acting as a barrier in a related telluride, not in GeTe.

**Alternatives.** CoFe/GeTe may intermix little at room-temperature deposition regardless of Ti; this is not tested.

**Standard practice.** P-7, P-26: the control cross-section without Ti.

**Strongest reading.** In the Ti-interlayer device, no Co or Fe is detected in GeTe at EDX-map sensitivity, consistent with Ti acting as a barrier as it did for Sb2Te3.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, 3h; S3; Fig. S8; C-002
- **Would settle it:** STEM-EDX of a sample-1 device (no Ti) under the same conditions, with Co/Fe line profiles and detection limits for both.

### B-07: Ti favours spin injection

**Claim (verbatim).** "…as a layer favoring spin injection [32]." (p. 6)

**Internal evidence.** No measurement of interface resistance, spin polarization or injection efficiency is reported, with or without Ti.

**Literature.** [32] (C-003, full text) concerns CoFe, Co and NiFe on Pt without any Ti layer; it shows that a resistive interface with spin-asymmetric scattering can enhance the inverse spin Hall signal ("increasing the interface resistance should actually lead to higher signals" when γ ≠ 0). It supports a general mechanism, not Ti on GeTe.

**Alternatives.** Ti could change the signal through its own orbital/spin Hall response ([47], C-009: orbital Hall effect in Ti and orbital torque in Ti-based heterostructures), or through changing the current path and AHE contribution; none is examined.

**Standard practice.** P-9: interface resistance-area product measured with and without Ti, as in [32].

**Strongest reading.** A mechanism by which an interlayer could favour injection exists in the literature; it is not shown for this Ti layer.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** Interface resistance-area products and spin signals for a series of Ti thicknesses (including zero).

### B-08: Slightly thicker GeTe indicates Sb2Te3 residue

**Check.** The Sb EDX map (Fig. 3c, S3) shows a thin Sb band at the GeTe top surface, consistent with the statement. Its consequence (a residual Sb2Te3 layer, itself a spin-charge converter per [31], under the CoFe) is not evaluated, which matters for C-10.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07 (for D-01); B-04 (for E-05); B-08 (for C-10 alternatives)
- Registry changes made in this phase: none
