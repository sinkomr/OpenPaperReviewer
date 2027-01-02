# Phase 3: Group C: Thermometer performance

### C-01: Saturation below 50 mK

**Check.** Fig. 2b shows Ic equal at 15 and 30 mK (20.96 µA) and 20.71 µA at 45 mK, flat while Eq. 1 with these constants gives about 23.1, 22.2 and 20.8 µA. Figs. 3 and 4 show all three thermometers reading 44–49 mK at 15–45 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ic is 20.96 µA at both 15 and 30 mK, against about 23.1 and 22.2 µA from Eq. 1.

### C-02: Electron decoupling as the cause

**Claim (verbatim).** "This saturation implies that the electrons within the weak link decouple from the MXC stage and pool at an elevated thermal floor." (IV, p. 6)

**Internal evidence.** Only the saturation is shown. The text of p. 4 calls the causes "probable" and to be tested, but p. 6 states that the saturation implies electron decoupling and the conclusion calls it an "observed" bottleneck.

**Literature.** Not checked against a source on switching saturation in these films.

**Alternatives.** (1) Quantum or noise-driven escape saturating the switching current, common in weak links; (2) electromagnetic noise on the twisted-pair bias line; (3) failure of Eq. 1 with this Ic(0); (4) heating by the measurement. The qubits, on the same chip, read about 15 mK (but see D-04), which would in any case not probe the bridge electrons.

**Standard practice.** Vary duty cycle and filtering, and measure the switching distribution width against temperature (P-21, P-23).

**Defence.** p. 4 calls the causes probable and to be tested, and p. 6 says they will be explored; no headline claim depends on which cause it is. Only the wording "observed electron-phonon decoupling" needs correcting.

**Strongest reading.** The bridges stop responding below about 50 mK for a reason not yet identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; p. 4
- **Would settle it:** Switching-current statistics against ramp rate, repetition rate and pad size, at base temperature
- **Summary:** Saturation alone does not show that electrons are hot; no test separates this from other causes.

### C-03: Bardeen relation down to 50 mK

**Claim (verbatim).** "The extracted critical currents demonstrate excellent long-term stability and follow the predicted Bardeen relation down to approximately 50 mK" (V, p. 6)

**Internal evidence.** Fig. 2b shows one unnamed thermometer. Inverting Eq. 1 on its points gives the Thermometer 3 values of Figs. 3 and 4, the closest of the three. Its points lie above the curve by about 0.8, 1.0 and 0.6 µA at 60, 75 and 85 mK (one sweep step is 0.25 µA), which is 6, 6 and 3 mK. Thermometers 1 and 2 read 8–17 mK below MXC from 60 to 100 mK (Fig. 4), which through the same curve means Ic up to about 3 µA above it.

**Literature.** Eq. 1 is discussed in A-01.

**Alternatives.** Device-specific Ic(0) or Tc, or a current–temperature law different from Eq. 1.

**Standard practice.** Show every device against its calibration curve and give residuals (P-12, P-14).

**Strongest reading.** Thermometer 3 follows Eq. 1 with the borrowed constants to within about 6 mK from 45 to 120 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 4
- **Would settle it:** Ic(T) of all three bridges plotted against the curve, with residuals
- **Summary:** The one bridge shown follows the curve within about 1 µA (about 6 mK); the other two, by Fig. 4, depart by up to about 17 mK.

### C-04: Stable over half an hour

**Check.** Fig. 2c: 25 readings over 28 min, 23 at 16.667 µA and 2 at 16.919 µA. This shows one bridge at one temperature is stable to about one current step. Because most readings are identical, noise below the step is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 23 of 25 readings are identical and 2 differ by one sweep step (1.5 mK).

### C-05: Excellent long-term stability

**Claim (verbatim).** "The extracted critical currents demonstrate excellent long-term stability" (V, p. 6)

**Internal evidence.** Fig. 2c is the only time series.

**Literature.** No outside source needed.

**Alternatives.** Drift on longer scales and shifts on thermal cycling are untested.

**Standard practice.** "Long-term" for a thermometer normally includes thermal cycling (P-11).

**Strongest reading.** Stable to one current step over half an hour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Repeat readings across days and across cooldowns on all bridges
- **Summary:** The data cover 28 minutes, one bridge, one temperature and one cooldown.

### C-06: Resolution and stability characterized

**Claim (verbatim).** "calibrate the Dayem bridge critical current as a function of temperature, and characterize its resolution and stability at cryogenic temperatures." (Abstract, p. 1)

**Internal evidence.** No number for resolution appears. From Eq. 1 and the 0.2525 µA step, one step is about 2.1 mK at 50 mK and 1.2 mK at 100 mK (calculation), which is a quantisation limit, not a measured resolution. Calibration is on similar devices (B-03).

**Literature.** Zgirski et al. obtain the switching threshold from many pulses at P = 0.5 [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Report resolution and accuracy separately (P-3, P-4).

**Strongest reading.** Readings are reproducible to about one step (1–2 mK).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; abstract
- **Would settle it:** A stated temperature resolution against T, from a switching distribution with a fine step
- **Summary:** Stability over half an hour is shown; no temperature resolution is stated anywhere.

### C-07: Outliers correspond to 1.5 mK

**Check.** Inverting Eq. 1 with Tc = 166 mK and Ic(0) = 23.34 µA gives 74.45 mK for 16.667 µA and 72.95 mK for 16.919 µA, matching the caption. The panel title says "~80 mK".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 74.45 and 72.95 mK.

### C-08: Quantitative local thermometry demonstrated

**Claim (verbatim).** "we obtain a local, quantitative measure of the chip temperature without the need for microwave calibration or qubit-specific control sequences." (Abstract, p. 1)

**Internal evidence.** All three bridges respond monotonically between 45 and 105 mK and need no microwave line. But they differ from one another by 11–15 mK from 75 to 105 mK and by 23 mK at 135 mK; below about 50 mK they read 44–49 mK whatever the MXC does; Thermometer 3 reads lower at 135 mK (115.5) than at 120 mK (120.1). No local temperature difference across the chip is measured; the whole stage is swept.

**Literature.** Switching-current thermometry with Dayem bridges is established (Zgirski et al.) [C-004].

**Alternatives.** The response is real; the open question is its absolute accuracy.

**Standard practice.** Uncertainty budget and per-device calibration (P-4, P-22).

**Strongest reading.** Co-fabricated Pd/Ti bridges give a monotonic, microwave-free temperature indication between about 60 and 120 mK, with absolute error up to about 20 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 3
- **Would settle it:** Per-device calibration with an uncertainty budget, and a test with a known on-chip temperature offset
- **Summary:** On-chip, microwave-free response is shown from about 50 to 120 mK; accuracy is no better than about 20 mK between devices, and locality is not tested.

### C-09: Sensitive range moved below 100 mK

**Claim (verbatim).** "we successfully depressed the sensor’s critical temperature Tc to shift its thermal sensitivity range directly into the sub-100 mK operating regime of transmon qubits." (V, p. 6)

**Internal evidence.** The paper's own sensitive range, 0.55–0.95 Tc, is 91–158 mK for Tc = 166 mK. Useful response exists from about 50 mK (the slope of Eq. 1 at 0.3 Tc is 57 % of maximum, calculation), but nothing below. Typical transmon operation near 10–30 mK is inside the blind region. The saturation is reported in the text, but the conclusion's wording does not restate it in this sentence.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the usable range with limits (P-19).

**Strongest reading.** The bridges respond over roughly 50–120 mK, part of which is below 100 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 2b; Fig. 4
- **Would settle it:** A bilayer with lower Tc showing response down to the qubit base temperature
- **Summary:** Tc is lower than for Ti, but the bridges are flat below about 50 mK, and by the paper's own criterion the steep range is about 91–158 mK.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: splits or merges, or none: none
