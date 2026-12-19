# Group B: Binary switching

### B-01: Forming-free binary switching

**Claim (verbatim).** "we experimentally report forming-free binary switching between a high resistance state (HRS) and a low resistance state (LRS)" (Abstract; Sec. 3.2, p. 16–18; Fig. 2b)

**Internal evidence.** Fig. 2b plots I–V sweeps for cycles 1, 16, … 200 over ±1 V. The curve labelled "1th cycle" sits in the same family as later cycles: HRS at ≈ 1 mA at 0.5 V, a set step (read about 0.7 V ±0.05 V for the first cycle, against a distribution mean of 0.44 V in Fig. 2c) and a reset on the negative side. No separate, higher-voltage forming sweep is shown or mentioned; the sweep range is ±1 V, below the 1.25–1.5 V forming voltages of Table 1. Not stated: that the device was virgin, the compliance current (the LRS current reaches ≈ 40 mA at 1 V with no plateau), the sweep rate. The as-fabricated state is already conductive (HRS ≈ 2.5 mS, ≈ 390 Ω; effective resistivity ≈ 4.5×10^3 Ω·cm for a 50 µm pad and 17 nm film, my calculation), so there is no insulating pristine state for a forming step to act on.

A scaling check (calculation, assumption: forming voltage scales with film thickness at the same field): [13] formed at ≈ 1.25 V in 50 nm, 0.25 MV/cm; the same field across 17 nm is ≈ 0.43 V, inside this device's set range (0.3–0.6 V). A thin film would then show no separate forming step, which supports the paper's hedged explanation (B-08) but also means "forming-free" here partly means "forming voltage ≈ set voltage".

**Literature.** C-001 (same stack, 50 nm): digital switching appeared after electroforming at high voltage; analog before. C-005: forming-free analog switching in Au/NiO/Au, so forming-free behaviour in NiO is not new, but the claim here is about binary switching.

**Alternatives.** The first plotted sweep follows earlier unrecorded biasing; a lower-resistance pristine film (shorted regions) mimics "no forming". Neither is excluded; no control sweep on several virgin devices is given.

**Standard practice.** Show the first sweep of several virgin devices with compliance stated (P-24).

**Strongest reading.** In the plotted data, switching between ≈ 2.5 and ≈ 70 mS occurs from the first plotted cycle at |V| ≤ 1 V with no separate forming step.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. S3; C-001
- **Summary:** Fig. 2b shows switching from the first plotted cycle below 1 V with no separate forming step.

### B-02: Bipolar polarity

**Check.** Fig. 2b shows set only for positive and reset only for negative top-electrode bias on all plotted cycles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b shows the stated polarity.

### B-03: Set and reset voltages

**Claim (verbatim).** "Set and reset voltages are centered roughly around 0.5 V and -0.5 V respectively with very narrow dispersion." (Sec. 3.2, p. 17; Fig. 2c)

**Internal evidence.** Fig. 2c: set μ = 0.4398 V, σ = 0.0981 V (σ/μ = 0.223); reset μ = −0.4926 V, σ = 0.0747 V (σ/μ = 0.1517); 1000 cycles; bins 0.1 V wide with four bins each. Recomputed σ/μ: 0.0981/0.4398 = 0.223 and 0.0747/0.4926 = 0.152. The centre of the set distribution is 12 % below 0.5 V, and σ is about 0.1 V on a ±1 V window. In Fig. 2b the first-cycle set sits near 0.7 V, at the upper edge.

**Alternatives and practice.** "Very narrow" has no benchmark; σ/μ of 15–22 % is moderate. Histograms with four bins carry little shape information (P-23).

**Strongest reading.** Set ≈ 0.44 V (σ ≈ 0.10 V) and reset ≈ −0.49 V (σ ≈ 0.07 V) over 1000 cycles of one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** the cycle-by-cycle voltage series and a benchmark for what counts as narrow.
- **Summary:** The centres are about right, but σ/μ of 15–22 % is moderate, not "very narrow".

### B-04: Low cycle-to-cycle variability

**Claim (verbatim).** "The limited variation in these switching voltage values indicates low cycle-to-cycle variability, which is essential for reliable device operation." (Sec. 3.2, p. 17; also p. 3, 28)

**Internal evidence.** One device, 1000 cycles. σ/μ: set voltage 0.22, reset voltage 0.15, HRS conductance 0.345, LRS conductance 0.187 (Fig. 2c–e, recomputed 8.8765×10^-4/0.00257 = 0.345 and 0.01248/0.0669 = 0.187). The HRS histogram spans ≈ 1–6 mS (a factor of about 6) and the LRS ≈ 35–100 mS. In Fig. 2b, reset transitions are irregular (some at −0.4 V, some near −0.9 V, with noisy LRS and HRS currents near −1 V) and "HRS" current at −1 V approaches the LRS current on some cycles. Fig. 3d, e use only ≈ 10 cycles up to cycle 200, and Fig. S3 up to cycle 401, not 1000.

**Alternatives and practice.** "Low" has no stated benchmark; values of 15–35 % are what a reader would call moderate. No endurance trend (first vs last 100 cycles) is shown (P-22).

**Strongest reading.** Moderate, quantified cycle-to-cycle spread (σ/μ 0.15–0.35) over 1000 cycles of one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b–e
- **Would settle it:** the cycle series with first and last 100 cycles compared, and a stated benchmark.
- **Summary:** The spread is quantified at σ/μ 0.15–0.35, which supports "moderate" more than "low".

### B-05: Very low device-to-device variation

**Claim (verbatim).** "reported very low device-to-device variation" (Sec. 1, p. 4; also Conclusion p. 28)

**Internal evidence.** Fig. 2g, 15 devices: Gmax μ = 0.03267 S, σ = 0.01909 S, σ/μ = 0.58452; Gmin μ = 0.00172 S, σ = 8.54677×10^-4 S, σ/μ = 0.496 (recomputed: 0.01909/0.03267 = 0.584 and 8.54677×10^-4/0.00172 = 0.497). The paper's own text on p. 18 says "Although both Gmax and Gmin show noticeable variation" (σ/μ of 58 % and 50 %). The Introduction says "very low", the Conclusion "low". Gmax across devices (mean 33 mS) is also about half the 1000-cycle mean of the single device in Figs. 2d–e (67 mS).

**Alternatives and practice.** None needed: the statement conflicts with the figures the paper gives.

**Strongest reading.** Distinguishable HRS and LRS in 15 devices with 50–58 % spread in each conductance (device separation ≈ 19×).

- **Headline:** no (the abstract does not mention device-to-device variation)
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g; p. 18 text
- **Would settle it:** none needed beyond correcting the wording; a larger device set would quantify the real spread.
- **Summary:** The paper's σ/μ values of 0.50–0.58 and its own "noticeable variation" contradict "very low".

### B-06: Separated states and memory window

**Claim (verbatim).** "the two distributions remain well separated with … negligible overlap and significant memory window, ensuring reliable distinction between the HRS and LRS states" (Sec. 3.2, p. 17–18; Fig. 2d, e)

**Check.** At 0.2 V read, HRS conductance spans ≈ 1–6 mS and LRS ≈ 35–100 mS in 1000 cycles: no overlap; worst-case ratio ≈ 0.035/0.006 ≈ 6, mean ratio 26. Across 15 devices the Gmax and Gmin means differ by ≈ 19× with tails not overlapping in Fig. 2g. The window is modest compared with the 10^4–10^5 windows of [18] (C-002 abstract: on/off > 10^5), a difference the paper does not discuss but tabulates in Table 1. Fig. 2f gives ≈ 10–12, see B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The HRS and LRS histograms do not overlap in 1000 cycles; the window is ≈ 26× on means.

### B-07: Binary retention 10^4 s

**Claim (verbatim).** "HRS and LRS states are found to be stable at least up to 104 s under continuous read bias." (Sec. 3.2, p. 18; Fig. 2f)

**Internal evidence.** Fig. 2f shows flat traces on a log axis from 0 to 10^4 s, Gmax ≈ 0.09 S and Gmin ≈ 0.007–0.008 S (read ±15 %). A decay of the size seen for the volatile states the paper cites (to ≈ 1/e in a few hundred seconds) would be obvious; a drift of ten percent would not. The HRS level plotted is 3× the mean of the HRS histogram (0.00257 S) and above every bin of Fig. 2d (maximum ≈ 0.006 S), and the retention ratio (≈ 10–12) differs from the cycle-mean ratio (26): either a different device or read condition, or a cycle outside the 1000-cycle distribution (Q-4). Room temperature only; one run.

**Strongest reading.** One device's two states show no visible drift (> ≈ 15 %) for 10^4 s at 0.2 V read and room temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2f shows no visible decay over 10^4 s, with an unexplained level mismatch against Fig. 2d.

### B-08: Thickness as the reason for forming-free behaviour

**Claim (verbatim).** "We do not require forming in our device probably because of the relatively lower thickness of the oxide layer in our device" (Sec. 3.2, p. 18)

**Internal evidence.** The only evidence is 17 nm here against 50 nm in [13] and [18]. No thickness series. Other differences from [13]: precursor chemistry (aqueous Ni(OH)2 gel against 2-methoxyethanol/acetylacetone, Table ST2), film density (5.14 g/cm3), hydroxide content (Fig. 1e, f; Table 3), top-electrode thickness and deposition (sputtered against e-beam, Table ST1). The scaling check in B-01 shows a 17 nm film's forming voltage would be ≈ 0.43 V by field scaling, so the hypothesis is quantitatively plausible but untested. The paper hedges it ("probably").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 18; Table ST2
- **Would settle it:** a series of films of different thickness (for example 5, 10, 17, 30, 50 nm) from the same process, with first-sweep set voltages.
- **Summary:** A hedged one-variable explanation with no thickness series; other process differences remain.

### B-09: LRS/HRS ratio

**Claim (verbatim).** "LRS conductance is centered around roughly 0.07 S or 70 mS (≈ 23 times higher than mean HRS)" (Sec. 3.2, p. 17)

**Check.** Recomputed from Fig. 2d, e: 0.0669/0.00257 = 26.0 (28 with the rounded 0.07 and 0.0025). The ratio 23 corresponds to neither. The other ratios in the paper are 10 (Fig. 2f, p. 18) and 19 (Fig. 2g means). The conclusions do not depend on the number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, e
- **Would settle it:** a corrected ratio.
- **Summary:** The paper's own means give 26, not 23.

### B-10: Low voltage and low energy

**Claim (verbatim).** "0.5 V being a relatively low voltage magnitude, this shows that our device is suitable for low voltage and low energy operation." (Sec. 3.2, p. 17)

**Internal evidence.** Voltage is low (set 0.44 V, ±1 V sweeps). Energy is not given. Calculation from the paper's numbers (P = V²G): a 0.3 V pulse across 3–27 mS dissipates 0.27–2.4 mW, so 200 ns costs 54–486 pJ per pulse. Reading at 0.2 V across the LRS (66.9 mS) draws 13 mA (2.7 mW) and across the HRS 0.5 mA (0.1 mW). DC set sweeps carry up to ≈ 40 mA with no compliance (Fig. 2b). These figures (assumption: conductance read as stated) are not low for a crossbar synapse, where static read power scales with array size. The paper offers no comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d, 2e, Fig. 4a (calculation shown)
- **Would settle it:** energy per programming pulse and per read, with the read current of a representative array.
- **Summary:** The voltage is low; the energy is not shown and the mS-level conductances imply tens to hundreds of pJ per pulse.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: B-04 and B-05 set to non-headline (the abstract does not rest on them)
