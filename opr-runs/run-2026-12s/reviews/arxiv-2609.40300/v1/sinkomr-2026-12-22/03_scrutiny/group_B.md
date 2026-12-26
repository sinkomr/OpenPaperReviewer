# Phase 3: Group B, Device stacks and switching metrics

### B-01: No switching without PMMA

**Check.** The only evidence is in Fig. S2, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2 (Fig. S2 not supplied)
- **Would settle it:** Fig. S2.
- **Summary:** The evidence is Fig. S2, which is not available.

### B-02: Pinholes as cause

**Check.** The evidence is Fig. S3, which was not supplied. A shorted junction would also show a large linear current, which cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2 (Fig. S3 not supplied)
- **Would settle it:** Fig. S3 with the I-V of the PMMA-free device.
- **Summary:** Pinhole evidence is only in the missing Fig. S3.

### B-03: Digital switching with PMMA

**Check.** Fig. 2a shows abrupt SET near 0.1-0.15 V and RESET near -0.9 to -1.05 V over five cycles. It is five cycles of one device; the SET step is accompanied by a second, smaller step near 0.25 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Five overlaid cycles show abrupt SET and RESET.

### B-04: SET/RESET distributions

**Claim (verbatim).** "For the device without the SnO2 layer, the VSET and VRESET distributions are centred at 0.21 ± 0.019 V and -1.041 ± 0.081 V, respectively" (2.2, p.6, Fig. 2c)

**Internal evidence.** Cropped at 600 dpi, Fig. 2c shows SET bars near 0.12 V (about 420), 0.20 V (about 1120) and 0.24 V (about 460). The 0.12 V bar lies about 4.7 sigma below the fitted centre (0.09/0.019) and outside the curve. It is roughly a fifth of the 2000 SET events. The RESET fit follows its data.

**Literature.** Per-cycle variability is the relevant statistic [C-008].

**Alternatives.** Binning or voltage-step quantization could split the peak; step size is not stated.

**Standard practice.** Report median and quantiles or cumulative distributions, with the fit rule (P-12).

**Strongest reading.** SET clusters between about 0.1 and 0.25 V, mostly near 0.2 V; RESET near -1.0 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** The per-cycle V_SET list or a cumulative distribution.
- **Summary:** The SET Gaussian ignores a separate bar of about 420 cycles near 0.12 V, so sigma understates the spread.

### B-05: Reproducible across devices

**Claim (verbatim).** "Multiple devices were tested to evaluate reproducibility, and the Ag-Bi devices exhibited consistent SET and RESET voltages" (2.2, p.6)

**Internal evidence.** No figure, number of devices or device-to-device spread is given. All distributions are cycle-to-cycle and appear to be per device.

**Literature.** Endurance and variability should combine data from several devices [C-008].

**Alternatives.** The displayed device may be the best one.

**Standard practice.** State N devices, yield and device-to-device distributions (P-11, P-13).

**Strongest reading.** At least one device per stack switched repeatedly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: 2.2; C-008
- **Would settle it:** Distributions of V_SET, V_RESET and ON/OFF over a stated number of devices, with yield.
- **Summary:** No device count and no device-to-device data are shown anywhere in the main text.

### B-06: Analog switching with SnO2

**Claim (verbatim).** "these devices exhibited gradual (analog) switching instead of digital switching" (2.2, p.6, Fig. 2b)

**Internal evidence.** Fig. 2b: current steps by a factor of about 3 near 0.6 V (about 7 to 20 mA) and about 3 near -0.75 V. The steps are still abrupt at the plotted resolution. The overall HRS/LRS ratio is at most about 10. The text does not mention this loss of window.

**Literature.** Not needed for this reading.

**Alternatives.** A series or interface resistance from SnO2 would shrink the apparent window and soften the switching without any analog state.

**Standard practice.** Analog behaviour is shown by many stable intermediate states under controlled voltage, current or pulses (P-7); none for this stack.

**Strongest reading.** Adding SnO2 gives a smaller, less abrupt switching window with higher V_SET.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** DC stop-voltage or pulsed multilevel programming with retention of each level on SnO2 devices.
- **Summary:** The window shrinks to under about one decade, with visible step-like SET and RESET; no multilevel states are shown.

### B-07: SnO2 reduces variation

**Claim (verbatim).** "along with significantly reduced cycle-to-cycle variation compared to devices without the SnO2" (2.2, p.6)

**Internal evidence.** Sigma with SnO2 vs without: V_SET 0.041 vs 0.019 V; V_RESET 0.090 vs 0.081 V. Relative (sigma/|mean|): SET 0.041/0.588 = 7.0% vs 0.019/0.21 = 9.0% (slightly lower); RESET 0.090/0.649 = 13.9% vs 0.081/1.041 = 7.8% (much higher). Fig. 2d's RESET Gaussian also misses a tall bar near -0.6 V. Fig. 2b's five cycles overlap more tightly than Fig. 2a's, but five cycles do not outweigh more than 1000.

**Literature.** Not needed.

**Alternatives.** Using B-04's missed 0.12 V bar would enlarge the SnO2-free SET spread, which could reverse the SET comparison only; RESET stays worse with SnO2.

**Standard practice.** Compare spreads with a stated measure over several devices (P-12).

**Bars, not fits.** The Gaussians fit Fig. 2c (SET) and 2d (RESET) poorly. A rough standard deviation from bar heights read off the figure gives SET about 0.040 V without and 0.038 V with SnO2 (relative about 21% and 6%), and RESET, omitting the few events near -0.45 V, about 0.08 and 0.075 V (relative about 8% and 12%). So the best reply, that SET spread relative to V_SET falls, holds; absolute spreads are about equal and relative RESET spread rises.

**Strongest reading.** Only the SET spread relative to the (higher) V_SET is smaller with SnO2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d; 2.2 p.6
- **Would settle it:** Per-cycle data for both stacks on several devices.
- **Summary:** The paper's sigma values are larger with SnO2 for SET and RESET; only relative SET spread is smaller.

### B-08: SnO2 slows ions

**Claim (verbatim).** "The bottom SnO2 interfacial layer likely slows ion migration and promotes interfacial ion accumulation, resulting in gradual switching" (2.2, p.6)

**Internal evidence.** No EIS, depth profile or barrier measurement on the SnO2 stack.

**Literature.** None cited.

**Alternatives.** SnO2 as series resistance, or a band-offset injection barrier, would raise V_SET and soften switching.

**Standard practice.** Test against series-resistance and barrier explanations (P-5).

**Strongest reading.** SnO2 changes the I-V; why is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2
- **Would settle it:** EIS or depth profiling on SnO2 devices, plus a known series resistor control.
- **Summary:** No measurement probes ion motion or accumulation at the SnO2 interface.

### B-09: Tunable digital to analog

**Claim (verbatim).** "Through interface and thickness engineering, the resistive switching behaviour can be systematically tuned from abrupt digital to gradual analog modes" (Abstract)

**Internal evidence.** Interface: two stacks (with and without SnO2); PMMA-free films do not switch. Thickness: the 235 nm device starts gradual and ends digital; 71 nm data are absent. No parameter is varied in steps and no analog mode is retained as a chosen setting.

**Literature.** Not needed.

**Alternatives.** Series resistance from SnO2 or thicker films (P-5).

**Standard practice.** A thickness series with device statistics and stable multilevel states.

**Strongest reading.** Changing the stack or thickness changes the I-V shape: with SnO2 the window is small and softer; thick films need cycling before abrupt switching.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4
- **Would settle it:** A thickness series with several devices each and multilevel programming.
- **Summary:** One SnO2 stack gives a small softer window; thick films drift from gradual to digital with cycling, not a tunable series.

### B-10: Ultra-low SET voltage

**Claim (verbatim).** "exhibiting an ultra-low SET voltage of ~0.08 V" (Abstract; conclusion; 2.2 p.11)

**Internal evidence.** The 137 nm SnO2-free devices give 0.10 V (text), 0.21 V (Fig. 2c) and 0.176 V (Fig. 2f). 0.08-0.10 V is quoted for thin devices with 'increased current noise and larger cycle-to-cycle variations' (p.11), evidence in Fig. S6. So the headline number is the lower edge of a different, noisier set.

**Literature.** No benchmark for 'ultra-low' is given in the paper.

**Alternatives.** Threshold extraction rule unstated; with sweep-step quantization 0.08 V may be one bin.

**Standard practice.** Quote the distribution and device count, with the extraction rule (P-11, P-12).

**Strongest reading.** Typical SET voltages of these PMMA devices are about 0.1-0.2 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: 2.2 p.6-11, Figs. 2c, 2f
- **Would settle it:** Fig. S6 and the 71 nm V_SET distribution with the extraction criterion.
- **Summary:** 0.08 V is the low end of 71 nm devices shown only in missing Fig. S6; 137 nm histogram centres are 0.18-0.21 V.

### B-11: ON/OFF above 10^4

**Claim (verbatim).** "a high ON/OFF ratio of >10⁴" (Abstract)

**Internal evidence.** Read values: Fig. 5a/b at 0.1 V: LRS about 8 mA, HRS about 5 uA, ratio about 1.6e3. Fig. 2a at -0.5 V: about 4e-2 / 4e-5 = 1e3. Fig. 2e at -0.5 V: about 5e-2 / 1e-6 = 5e4. Fig. 6c: about 1e3 at the start, about 7e4 at 4e4 s (read voltage unstated). Fig. 6b at -0.5 V: about 1e2 in cycle 1, then above 1e4 in many later cycles, because the HRS current falls. Uncertainty about a factor 2 or more.

**Literature.** A ratio depends on the read voltage, which should be stated with it (reviewer's judgement).

**Alternatives.** The highest ratios come from HRS drift (Figs. 6b, 6c) and particular loops (Fig. 2e).

**Standard practice.** State read voltage, and give the distribution over cycles and devices (P-14).

**Strongest reading.** Above 10^4 is reached in Fig. 2e, in later cycles of Fig. 6b and late in retention; Figs. 2a, 5 and early cycles give 10^2 to 10^3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2e, 5a, 6b, 6c
- **Would settle it:** A stated read voltage and cycle and device distributions of R_HRS/R_LRS.
- **Summary:** The ratio is never extracted; figures give about 10^3 to above 10^4 depending on device, read voltage and time.

### B-12: Forming-free

**Claim (verbatim).** "and forming-free operation" (Conclusion; 2.2 p.10)

**Internal evidence.** Fig. 2a switches from cycle 1; Fig. 4 needs repeated sweeps up to +/-3 V, and the text calls it a pre-forming process (p.11). The conclusion states forming-free without that limit.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Say which thickness (P-9).

**Strongest reading.** 137 nm devices are forming-free.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a-d; p.10
- **Would settle it:** A thickness-resolved statement of the forming voltage.
- **Summary:** Forming-free holds for 137 nm (and reportedly 71 nm) devices; 235 nm devices need a higher-voltage conditioning.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
