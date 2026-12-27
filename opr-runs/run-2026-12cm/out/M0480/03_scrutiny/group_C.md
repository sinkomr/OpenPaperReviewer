# Phase 3: Group C, Compute-in-memory precision

### C-01: Near-ideal MVM for 4x4 and 4x8

**Claim (verbatim).** "charge-domain matrix– vector multiplication (MVM) exhibits near-ideal behaviour with linearity of 1 and error probability below 1% for 4×4 and 4×8 configurations, operating below 3 V" (Abstract; p. 10, Fig. 8)

**Internal evidence.** Section B says the precision is evaluated with 'Monte Carlo-sampled V − C products' digitized by an ADC with equidistant boundaries. No matrix–vector product, array, summed charge or ADC is measured. No capacitance levels are reported: Fig. 4a and Fig. 9a give distributions of 2Pr, and the only C–V data (Fig. 6b) show two zero-bias values. So the numbers are a simulation of scalar products whose noise comes from polarization statistics. Within that model, Fig. 8b shows about 0.5 % (4×4) and 0.7 % (4×8; Table I) error right after 4 K wake-up, rising to 9 % and 24.5 % after cycling. The text does say Monte Carlo and Table I says 2×3-bit; the abstract and conclusions give neither the simulation nor the fresh-device condition. 'Linearity of 1' matches the ≈100 % score.

**Literature.** The cited method paper defines the linearity score and maps state distributions to multiplication through a measured linear C–P relation on its own, differently annealed devices [C-001]. No such calibration is shown for these devices or at 4 K.

**Alternatives.** Low error can reflect the model's omissions: no device-to-device spread, read noise, parasitics, charge summation or ADC noise. With n = 10 per state, sub-1 % tail probabilities are extrapolations of a fitted Gaussian.

**Standard practice.** Measured capacitance per state at the read voltage, then an array or at least summed-charge measurement (P-18); device count (P-12).

**Strongest reading.** A Monte Carlo model fed by cycle-to-cycle polarization statistics predicts about 1 % or less error for 4×4 and 4×8 scalar products immediately after 4 K wake-up.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; paper: Fig. 8b; C-001
- **Would settle it:** Per-state C at 4 K at the read voltage, and a measured multiply-accumulate on a small array.
- **Summary:** Simulated scalar products from polarization statistics, not measured MVM.

### C-02: Over 99 % precision with 3-bit

**Claim (verbatim).** "Over 99% Precision In-Memory Computing at 4 K with 3-bit Ferroelectric Hf0.5Zr0.5O2 Capacitors" (Title)

**Internal evidence.** Fig. 8 defines configurations as voltage levels × FeCAP states. 4×8 is 2-bit voltage with 3-bit FeCAP and gives about 0.7 % error after wake-up (Table I). The title's '3-bit' is right for the capacitor states. With 3-bit on both sides (8×8) the 4 K error is about 22 %, that is about 78 % precision, and after 10⁸ cycles about 53 %. 4×16 gives about 26 % error. The title states neither the 2-bit input nor the fresh-device condition, and the precision is simulated (C-01).

**Literature.** Not needed.

**Alternatives.** None beyond those of C-01.

**Standard practice.** State the configuration with the number (P-9).

**Strongest reading.** About 99.3 % correct simulated products for 2-bit inputs on 3-bit states, immediately after 4 K wake-up.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b; paper: p. 10
- **Would settle it:** The same metric measured in hardware, quoted with its configuration.
- **Summary:** Holds only for 2-bit × 3-bit, fresh, simulated.

### C-03: Multilevel memories for capacitive CIM

**Claim (verbatim).** "using Hf0.5Zr0.5O2 (HZO) ferroelectric capacitors (FeCAPs) as multilevel analog memories for capacitive compute in-memory (CIM) architectures" (Abstract)

**Internal evidence.** Multilevel behaviour is shown for switched polarization (Figs. 3c, 4a), which is read by switching and so destroys the state. The capacitive read the CIM scheme needs appears only as one C–V loop at 1 kHz with zero-bias values of about 32.1 and 30.9 fF/µm², a window of about 4 %. No intermediate capacitance state is measured.

**Literature.** The method paper measured polarization-dependent capacitance on its own devices and found it linear, with a window of a few percent of the total [C-001]. That makes the premise plausible but does not measure it here.

**Alternatives.** Intermediate polarization states may not map linearly or reproducibly onto capacitance at 4 K; nothing here excludes it.

**Standard practice.** C against programmed state with repeat reads, showing non-destructive readout (P-18).

**Strongest reading.** Multilevel polarization states exist, and the two extreme states differ in capacitance at 4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 6b; C-001
- **Would settle it:** Capacitance of the eight states, with σ, at 4 K.
- **Summary:** Only two capacitance states are measured.

### C-04: Open capacitive memory window at 4 K

**Check.** Fig. 6b shows zero-bias values about 1.2 fF/µm² apart on an asymmetric loop. One sweep, one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Window visible in Fig. 6b.

### C-05: All metrics better at 4 K fatigued than 300 K fresh

**Claim (verbatim).** "All metrics are consistently better at 4 K, even after fatigue, than at 300 K after WU." (Fig. 8 caption)

**Internal evidence.** Error probability and linearity are better for 4 K fatigued than for 300 K fresh in all four configurations. R² is not: the 300 K wake-up bars are at about 100 % and the 4 K fatigued bars at about 99.1–99.2 %.

**Literature.** Not needed.

**Alternatives.** None: the two bar heights are plainly different.

**Standard practice.** State the exception (P-3).

**Strongest reading.** Error probability and linearity are better at 4 K after cycling than at 300 K fresh.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Would settle it:** Correct the caption.
- **Summary:** R² is higher at 300 K fresh than at 4 K fatigued.

### C-06: Cycling costs less precision at 4 K

**Claim (verbatim).** "Extensive electric field cycling decreases the multiplication precision, however less at 4 K than at 300 K." (p. 10)

**Internal evidence.** True for linearity and R² in every configuration and for 4×4 error (8.5 against 19.3 points). For error probability the 4×8 increase is about equal (23.6 against 24.0), and 4×16 and 8×8 increase more at 4 K (36.5 against 13.2; 30.6 against 11.9). The text gives only the 4×4 example.

**Literature.** Not needed.

**Alternatives.** The 300 K error is already near 70 % for the wide configurations, so it has less room to grow.

**Standard practice.** Report all configurations in the sentence.

**Strongest reading.** Linearity, R² and 4×4 error degrade less at 4 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Would settle it:** A statement restricted to those metrics, or repeated data.
- **Summary:** Reversed for 4×16 and 8×8 error probability.

### C-07: Cooling improves each accuracy metric

**Check.** Fig. 9b shows 4×8 error falling from about 20 % to about 1 % and linearity rising; R² changes by only about 0.02 points and not monotonically. Simulated, as in C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Trends visible in Fig. 9b.

### C-08: 4 K wake-up lowers error, hurts R^2

**Check.** At 300 K the red crosses give about 41 % error, 98.4 % linearity and 99.974 % R², against 20 %, 99.3 % and 99.964 %. The R² difference is 0.01 points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 9b.

### C-09: Variability rises with temperature

**Check.** Clear above about 1.4 V; mixed below. Ten pulses per point give about 24 % uncertainty on each σ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Trend visible in Fig. 9a.

### C-10: Linearity at 4 K independent of history

**Claim (verbatim).** "near unity linearity at 4 K remains identical that is a promising feature for high precision MVMs" (p. 2, Introduction)

**Internal evidence.** The sentence says linearity at 4 K is the same whatever the wake-up temperature and thermal history. No linearity metric is given for 300 K wake-up measured at 4 K: the red crosses in Fig. 9b are at 300 K only. In Fig. 5b the 4 K curves for the two wake-ups differ greatly in shape and onset.

**Literature.** Not needed.

**Alternatives.** 'Near unity' may refer to the 2–3 V window of the 300 K wake-up curve.

**Standard practice.** Metrics for every wake-up and measurement pair (P-7).

**Strongest reading.** 4 K wake-up devices show near-unity simulated linearity at 4 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b, 9b
- **Would settle it:** The 4×8 linearity score for 300 K wake-up measured at 4 K.
- **Summary:** No metric for the second wake-up condition at 4 K.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
