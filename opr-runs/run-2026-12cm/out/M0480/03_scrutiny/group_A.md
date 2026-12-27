# Phase 3: Group A, Switching, states and wake-up

### A-01: P-V stability after 4 K wake-up

**Check.** Fig. 3b shows Pr near ±16 µC/cm² at all temperatures; the I–V peak shapes change, which the text says. Single device, unreplicated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loops in Fig. 3b agree across temperature.

### A-02: Analog programmability stable

**Check.** Fig. 3c curves nearly coincide; Fig. 3d shows level changes of roughly 1–2 µC/cm² with a step near 77 K, as the caption says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Levels vary little with temperature in Fig. 3d.

### A-03: Linearity better at low temperature

**Claim (verbatim).** "linearity of intermediate states can be better at low temperatures due to less abrupt domain reversal at 4 K. Here, we confirm this prediction experimentally." (p. 6)

**Internal evidence.** For wake-up at 4 K, Fig. 3c shows nearly the same 2Pr-versus-voltage curve from 4 to 300 K, and in Fig. 5b the '4K WU:4K' and '300K WU:4K' traces lie on each other. So at fixed 4 K wake-up the programming curves do not visibly change with measurement temperature. The linearity score of the simulated 4×8 product in Fig. 9b does rise on cooling, from about 99.3 % at 300 K to about 100 % at 4 K, so the paper shows a small gain at fixed wake-up. The visible differences are between wake-up conditions (red against blue or purple) and, for 300 K wake-up, between measurement temperatures (red against teal), where cooling produces a flat region up to about 1.8 V followed by a steep, straighter segment.

**Literature.** The cited model work (read as its preprint) reports by simulation and pulsing at 50 and 250 K that cooling increases update linearity [C-008]. It does not test 4 K wake-up devices.

**Alternatives.** Wake-up temperature, not measurement temperature or slower domain reversal, sets the curve shape; nothing separates the two beyond Fig. 5b.

**Standard practice.** A linearity number with uncertainty on more than one device for each (measurement T, wake-up T) pair (P-12, P-14).

**Strongest reading.** Linearity depends strongly on wake-up temperature; after 4 K wake-up cooling raises the simulated score by under 1 point, and after 300 K wake-up it straightens a restricted voltage range. The attribution to less abrupt domain reversal is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. 5b; paper: Fig. 9b; C-008
- **Would settle it:** A linearity metric against temperature at fixed wake-up, on several devices.
- **Summary:** Small simulated gain only; mechanism and programming-curve change are not shown.

### A-04: State variability falls at low T

**Claim (verbatim).** "The intermediate state standard deviation (σ) decreases at low temperature, and 8 states remain within 2σ of the 300 K value even at 4 K" (p. 6, Fig. 4a)

**Internal evidence.** Fig. 4a shows narrower 4 K Gaussians for most states and Fig. 9a shows lower σ/µ at 4 K above about 1.4 V. Below that the order is mixed (about 3.7 % at 4 K and 3.2 % at 300 K at 1.1 V).

**Literature.** Not needed.

**Alternatives.** Sampling noise: with 10 pulses per state the fractional standard error of σ is about 1/√(2·9) ≈ 24 %. The consistency of the trend over many states makes chance unlikely.

**Standard practice.** Device-to-device spread is not measured; this σ is cycle-to-cycle on what appears to be one device (P-12).

**Strongest reading.** Cycle-to-cycle spread of the eight plotted states is generally smaller at 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 9a
- **Summary:** Trend holds for most states, within one device and n = 10.

### A-05: Switching 78.2 % faster at 4 K

**Claim (verbatim).** "with 3 V the switching time is 78.2 % lower in 4 K compared to 300 K" (p. 6, Fig. 4b; abstract)

**Internal evidence.** Fig. 4b marks the horizontal shift at a normalized switched polarization near 0.6, from about 10 µs to about 2 µs, which agrees with 78 %. The two fitted curves converge toward saturation and are nearly equal above about 0.9, so the figure does not show a 78 % shorter time for completing a write. Each curve is normalized to its own saturation value. No uncertainty or fit law is given. The abstract's '78% faster' restates a 78 % shorter time.

**Literature.** The cited conference paper's abstract reports intrinsic switching over 60 % faster at 4 K [C-007].

**Alternatives.** Different saturation polarization at the two temperatures (normalization) and RC or set-up delays at the microsecond scale are not discussed.

**Standard practice.** Switching time defined at a stated switched fraction, with fit model and uncertainty (P-14).

**Strongest reading.** At 3 V, partial switching near 60 % of saturation is reached about five times sooner at 4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-007
- **Would settle it:** Switching time against switched fraction, in absolute polarization, for both temperatures.
- **Summary:** The figure supports the value only at one switched fraction near 0.6.

### A-06: Leakage diminished at low T

**Check.** Fig. 4c shows the current density near 2.5 V falling from several pA/µm² at 300 K to the baseline at low temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear in Fig. 4c.

### A-07: Leakage drop of 98 %

**Check.** 1 − 0.059/4.13 = 98.6 %. The 4 K value is at the instrument floor, as the text says, so it is an upper bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratio recomputes.

### A-08: MW stable 4 K vs 300 K

**Check.** Fig. 4d gives ΔMW from about 1 % at 3 V to 14.6 % at 1 V. The text cites Fig. 4c; the data are in Fig. 4d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ΔMW stays below 15 %.

### A-09: 28 % higher Pr for 300 K wake-up

**Claim (verbatim).** "WU at 300 K yields 28% higher Pr compared to that at 4 K and then heated to 300 K" (p. 7, Fig. 5a)

**Internal evidence.** Read from Fig. 5a at 600 dpi, Pr is about 23.6 ± 0.5 µC/cm² after 300 K wake-up and 16.5 ± 0.5 µC/cm² after 4 K wake-up. The ratio is 23.6/16.5 = 1.43 (±0.06), so the 300 K value is about 43 % higher, not 28 %; the 4 K value is about 30 % lower.

**Literature.** Not needed.

**Alternatives.** The 28 % is probably the reverse comparison: (23.6−16.5)/23.6 = 30 %, which agrees with 28 % within the reading error. Then the number is right and the wording is inverted.

**Standard practice.** State the two Pr values with uncertainties (P-14).

**Strongest reading.** 300 K wake-up gives substantially larger Pr than 4 K wake-up.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** The two Pr values as numbers.
- **Summary:** Fig. 5a gives about 43 % higher; 28 % fits only the reverse comparison.

### A-10: High linearity, higher voltage after 300 K WU and cooling

**Check.** The teal trace is flat to about 1.8 V and then rises roughly linearly to 3 V. 'High linearity' applies to that window only and carries no metric.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 5b over 2–3 V.

### A-11: Charge window depends on WU temperature

**Check.** Fig. 5a shows Pr ≈ 23.6 against 16.5 µC/cm² for the two wake-up temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large difference in Fig. 5a.

### A-12: Benefits at 300 K after 4 K wake-up

**Claim (verbatim).** "Benefits can also be observed at 300 K, following cooldown and wake-up pulsing at 4 K and subsequent warming up." (Abstract)

**Internal evidence.** In Fig. 9b at 300 K, the 4 K wake-up (blue) gives 4×8 error about 20 % against about 41 % for 300 K wake-up (red cross), and linearity about 99.3 % against 98.4 %. R² is about 0.01 percentage points worse, which the text says. Pr is 30 % lower (Fig. 5a), which the text also says.

**Literature.** Not needed.

**Alternatives.** Device-to-device difference: whether the two wake-up histories were applied to the same or different devices is not stated (P-12).

**Standard practice.** Replicate devices per wake-up condition.

**Strongest reading.** Some 300 K metrics are better after a 4 K wake-up, at the cost of charge window.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b, 9b
- **Summary:** Fig. 9b shows lower error and better linearity, on unreplicated data.

## Group A summary

- Verdicts: 9 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
