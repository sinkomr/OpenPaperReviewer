# Phase 3: Group C, Operating window

### C-01: bounded temperature window on Sample A

**Check.** Fig. 3b shows zero at four consecutive temperatures and nonzero counts on both sides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows zero at four consecutive temperatures and nonzero counts on both sides.

### C-02: geometry of the Fig. 3 device region

**Claim (verbatim).** "Measurements were performed in the device region with 15-μm-wide drivelines separated by 10 μm with a total clearing approaching ~55 microns." (Fig. 3 caption, p. 20)

**Internal evidence.** Fig. 3 is Sample A (Table S1). The Fig. S1 caption gives 10 µm width and 5 µm spacing, and Fig. S13 is labelled 10 × 5 µm. Four 10 µm lines with three 5 µm gaps span 55 µm; four 15 µm lines with 10 µm gaps would span 90 µm.

**Literature.** Not applicable.

**Alternatives.** A second geometry on the same sample would need to be listed in Table S1; it is not.

**Standard practice.** One geometry per region, stated once (P-16).

**Strongest reading.** Sample A has a ~55 µm clearing distance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; Fig. S1 caption; Fig. S13
- **Would settle it:** A corrected caption.
- **Summary:** Fig. S1 and S13 give Sample A as 10 µm lines with 5 µm spacing, which gives the stated 55 µm.

### C-03: each current has a window where the count is zero or nearly zero

**Claim (verbatim).** "Within these windows, the residual vortex count falls to zero or nearly zero, whereas temperatures outside the window leave a substantial fraction of the initial vortices in the protected region." (Results, p. 9; Figs. 4b, S2c)

**Internal evidence.** Figs. 4b and S2c show a minimum for each current, with filled zeros at 2.71-4.51 mA. At 5.42 and 6.32 mA all zeros are open symbols, from which pinned sites (SQUID-contact scratches, Fig. 4 caption) were excluded. In the image series (Figs. S8, S9) the cleared frames at these currents are empty inside the dashed box apart from one spot at a fixed place on its left edge, so the counts are zero or nearly zero with or without the exclusion. No identification rule or excluded number is stated (note).

**Literature.** Not applicable.

**Alternatives.** The fixed spot could be a vortex held at a defect; at one per frame the count is still nearly zero.

**Standard practice.** A stated exclusion rule and total counts (P-11, P-22); a note here.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption; Figs. S2c, S8, S9
- **Summary:** Each current has a minimum; the image series show the high-current windows empty apart from one fixed site.

### C-04: current and temperature are coupled

**Check.** The window moves monotonically to higher temperature as current falls, in both plotted and image-labelled temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5, S2c
- **Summary:** The window moves monotonically to higher temperature as current falls, in both plotted and image-labelled temperatures.

### C-05: temperatures of the clearing windows

**Claim (verbatim).** "successful clearing occurs below approximately 10 K for the 6.32 mA series but shifts toward approximately 12 K for the 2.71 mA series" (Results, p. 9)

**Internal evidence.** Figs. 4b and S2c put the windows at ~9.4-9.8 K (6.32 mA), 10.3-10.7 (5.42), 10.85-11.25 (4.51), ~11.5 (3.61) and ~11.9 K (2.71). Figs. S5-S9, described as the images for these currents, show the cleared frames near 10.5-10.9 K (2.71), 10.05-10.5 (3.61), 9.4-9.9 (4.51), 8.5-9.4 (5.42) and 8.0-8.4 K (6.32). The temperature ranges differ in the same way: the 4.51 mA sweep is plotted from 9.5 to 12.2 K and imaged from 8.10 to 10.89 K. Each pair differs by 1.2-1.5 K, and each image series has the same number of temperature points as its plotted sweep. No correction or second thermometer is mentioned. Fig. 4a and Fig. S2a use the plotted scale.

**Literature.** Not applicable.

**Alternatives.** A thermometer correction applied to one set and not the other would explain it; the paper does not state one.

**Standard practice.** One calibrated temperature scale, stated in Methods (P-5).

**Strongest reading.** The windows move to lower temperature as current rises; their absolute temperatures are uncertain by ~1.3 K, more than the window width of ~0.4 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4b, S2c, S5, S6, S7, S8, S9
- **Would settle it:** The raw and calibrated thermometer readings for each sweep.
- **Summary:** The labelled image series behind these plots show clearing about 1.3 K lower at every current.

### C-06: operating-map data taken at 0.011 G

**Claim (verbatim).** "Figure 4 shows representative measurements obtained at an applied field of 0.011 G. See also Figures S2-S10 for extended data. The before-pulsing data contain approximately 7–15 vortices within the region of interest" (Results, p. 9; Figs. 4, 5, S2)

**Internal evidence.** The dashed region in Fig. 4a is about 78 × 50 µm (scaled from the 50 µm bar), so B·A/Φ0 = 1.1e-6 T × 3.9e-9 m² / 2.07e-15 Wb ≈ 2. The counts are 7-15, and about ten vortices are visible in the pre-pulse frame. On the same sample with the same line geometry (Area 2), Fig. 6b has 1-2 vortices at ±1.1 µT and reaches 7-15 only between about 4.5 and 14 µT. The same estimate reproduces the counts of Fig. 3 (2.3 µT, ~6-7).

**Literature.** Flux quantization; vortex density rising linearly with cooling field [C-002].

**Alternatives.** A residual field of several µT during these sweeps only, or a mislabelled field. Zero vortices at zero applied field in Fig. 6b argues against a fixed offset.

**Standard practice.** A measured field at the sample, including remanence (P-5).

**Strongest reading.** The sweeps were taken at a vortex density corresponding to roughly 4-8 µT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 6b, S2b
- **Would settle it:** The coil calibration and residual field for Sample B Area 1.
- **Summary:** At 1.1 µT the counted area holds about 2 flux quanta; 7-15 vortices need about 4-8 µT.

### C-07: pre-pulse variation is stochastic

**Check.** Pre-pulse counts in Fig. S2b show no trend with the later pulse temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Summary:** Pre-pulse counts in Fig. S2b show no trend with the later pulse temperature.

### C-08: operating map with a diagonal band

**Check.** The band is present in the individual sweeps; its absolute temperatures are judged under C-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, S2c
- **Summary:** The band is present in the individual sweeps; its absolute temperatures are judged under C-05.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
