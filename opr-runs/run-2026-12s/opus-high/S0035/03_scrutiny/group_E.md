# Group E: Thermal behaviour

### E-01: Fig. 3a,b are temperature sweeps at fixed CG = +2 V

**Claim (verbatim).** "Linear and log scale plot of IAK as a function of VAK at various temperatures for a fixed CG bias of +2V." (Fig. 3a,b caption, p. 8)

**Internal evidence.** The ON branches of the RT, 40, 60, 80 and 100 °C curves in Fig. 3a lie at 19.1, 15.8, 10.9, 7.5, 5.5 V at 0.45 µA. At eight current levels from 0.45 to 0.04 µA, each coincides within ≤ 0.21 V (≤ 0.11 V with Fig. 2a) with the correspondingly coloured curve of Fig. 2a (CG = 0, 2, 4, 6, 8 V) and of Fig. 2f (dIAK/dt = 1E-3 to 1E-1 µA/s); table in `05_methods.md`, Topic 5. Two inconsistencies follow. (1) The RT curve of Fig. 3a, labelled CG = +2 V, coincides with the CG = 0 V curve of Fig. 2a (ON branch 19.2 V), whereas Fig. 2a's CG = 2 V curve sits at 15.8 V; if these are the same device at room temperature, the labels conflict. (2) If they are different devices, five curves agreeing within a line width down through the knee, under three different control variables, is not what separate measurements show. Either way, the ON-state temperature dependence in Fig. 3a is not shown by data independent of Figs. 2a and 2f. The blocking branches do differ between the three panels (first-curve VBO ≈ 54, 58, 61 V). Fig. 3c, captioned "(as in panel a)", reaches 2.45 nA at 61 V, whereas Fig. 3a/3b break over near 20–25 nA, a further tenfold inconsistency.

**Literature.** Not needed: a matter of the paper's own panels (checklist C-CONSISTENCY 4).

**Alternatives.** A plotting error in which ON-branch data were reused across panels would explain the coincidence; so would mislabelling. Neither changes the conclusion that the panels are not independent evidence for three dependences. Device statistics (Figs. 3d, 3e) are separate evidence and are judged under E-02 and E-03.

**Standard practice.** P-16, P-19.

**Strongest reading.** Fig. 3a shows S-curves whose blocking branches shift with temperature; its ON-state branches coincide with curves attributed elsewhere to CG and slew rate. The temperature conclusions do not rest on this panel: the device statistics of Figs. 3d and 3e (p. 8) give the decrease of ON-state voltage and VBO with temperature (E-02, E-03, Supported), so after correcting the panel every temperature conclusion stands, and the severity is Minor (lowered from Major in Phase 7; see `07_verification.md`). The coincidence remains evidence for the Major findings D-01 and D-04.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 2a; Fig. 2f; Fig. 3c
- **Would settle it:** the raw data files and device identities behind Figs. 2a, 2f and 3a.
- **Summary:** Fig. 3a's ON branches coincide within ≈ 0.2 V with Fig. 2a's CG series and Fig. 2f's slew-rate series; its RT/CG = 2 V curve matches Fig. 2a's CG = 0 V curve.

### E-02: With CG > 0 V, VBO decreases with temperature

**Claim (verbatim).** "However, with CG> 0V, VBO decreases as the thermally induced anode leakage current increases." (p. 8)

**Internal evidence.** Fig. 3e (device statistics, about 8–10 points per box) gives VBO medians ≈ 57, 46, 37, 27, 21, 17, 12, 11 V from 21 to 160 °C, a clear monotonic decrease. The caption does not state the CG for Fig. 3e; the text places it at CG > 0, and at CG = 0 V the same quantity rises with temperature (Fig. 1g), so the gate condition matters and should be stated. Leakage rising with temperature at a given voltage is visible in Fig. 3c (and Fig. 3b, a log replot of Fig. 3a; see E-01 for that panel's limits). The causal link ("as ... leakage ... increases") is the standard thyristor picture: leakage current adds to the gain loop, lowering VBO.

**Literature.** Thermal triggering by leakage is textbook thyristor behaviour ([35], not opened).

**Alternatives.** Gate current changing with temperature at fixed CG = 2 V would also lower VBO; gate current is not reported. This does not change the observed trend.

**Standard practice.** P-20: device statistics are given.

**Strongest reading.** At positive CG, VBO falls monotonically from ≈ 57 to ≈ 11 V between 21 and 160 °C across devices, accompanied by rising blocking leakage.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. 3c; p. 8
- **Summary:** Device statistics show VBO falling monotonically with temperature at positive CG, with leakage rising.

### E-03: ON-state voltage and VBO decrease with temperature across devices

**Check.** Fig. 3d gives ON-state voltage ≈ 26 → 10.7 V from 20 to 160 °C with error bars; Fig. 3e gives VBO medians ≈ 57 → 11 V. Both trends are monotonic and larger than the plotted spreads. Device counts are not stated (≈ 8–10 points per box in Fig. 3e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 3e
- **Summary:** Both device-statistics panels show monotonic decreases with temperature.

### E-04: Blocking current vs voltage linear to 40 °C, nonlinear above

**Check.** Fig. 3c shows straight-line IAK(V) at 21 and 40 °C up to ≈ 61 and 54 V, and curved traces at 60–160 °C, as stated. The caption says "(as in panel a)", but Fig. 3c reaches 2.45 nA at 61 V while Fig. 3a/3b break over at ≈ 20–25 nA, so the two cannot be the same sweeps as plotted (P-16). The explanation "due to a decrease in potential energy" is not specified enough to test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Fig. 3a, 3b
- **Would settle it:** the sweeps behind Fig. 3c identified, with consistent current scales.
- **Summary:** The linear-then-nonlinear shape is visible, but Fig. 3c's currents are ten times below those of the panel it is said to replot.

### E-05: Stable operation up to 160 °C

**Check.** Thyristor switching is observed up to 160 °C at CG = 2 V (Fig. 3a, 3e) and up to 120 °C at CG = 0 V (Fig. 1g). "Stably" is not tested: no repeated cycling, time-at-temperature, return-to-room-temperature or degradation data are shown, and VBO falls from ≈ 57 to ≈ 11 V over the range, which is a strong drift for a blocking device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3e; Fig. 1g
- **Would settle it:** repeated thermal cycles with I–V before and after, and hold-at-temperature tests.
- **Summary:** Switching persists to 160 °C, but stability (repeatability, degradation) is not measured.

### E-06: Linear VBO vs anode current at low temperature from SCLC

**Check.** No low-temperature data appear in the main text, and the paper's temperature range starts at room temperature (Figs. 1g, 3). Ref. [38] (Baliga 1981, field-controlled thyristors) was reached only as a bibliographic record [C-009]. Supplementary material was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-009
- **Would settle it:** VBO vs anode current at low temperature, with an SCLC fit.
- **Summary:** The low-temperature result is stated without data in the material available.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
