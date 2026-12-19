# Group B: Samples and instrument-level qualification (TaP, Fig. 2)

Values read off Fig. 2 come from panels rendered at 400 dpi, with reading uncertainties of about ±1.5 µΩ (panels b and c) and ±0.5 µΩ (panel d).

### B-01: TaP sample preparation

**Check.** Ref. 34 (opened, C-003) reports TaP vapor-transport growth and a thinning-down step for transport samples. The paper gives no dimensions, orientation, contact layout or number of samples, and SI 7.1 (p. 16) says "The TaP geometry record does not support an absolute resistivity". The claim is only about the route and is met.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the cited work describes the preparation route; the sample's own geometry is unstated.

### B-02: Co2MnGa film preparation

**Check.** The sentence states substrate, thickness, capping and patterning. No structural, magnetic or geometric characterization is given (Hall-bar width and length are needed for the heating estimate in D-09). Nothing contradicts it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a plain statement of method; the film is uncharacterized in the paper.

### B-03: overload at 100 µA RMS

**Check.** Fig. 2a and SI Table 2 (p. 9) record an overload at 10 mV range, 10 µV sensitivity, 0 readings accepted, 300 K, 0 T, 177.77 Hz. The value is consistent across main text, caption and SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the overload is reported identically in text, figure and SI.

### B-04: the signal exceeded the input configuration

**Claim (verbatim).** "…produced an overload (Fig. 2a), indicating that the signal exceeded the selected input configuration." (p. 3)

**Internal evidence.** The expected sample signal is small: the zero-field resistance at 300 K is about 0.100 mΩ (Fig. 3, ±0.003), so 100 µA RMS gives about 10 nV, against a 10 mV range: a ratio near 10^-6 (calculation). An overload at that range therefore means that a voltage of about 10 mV reached the input, and the sample's resistive signal cannot have been that voltage if the channel is the same as in Fig. 3 (the channel is not stated, Q-3). SI p. 8 says the retest "did not identify whether the original cause was an inappropriate range, pickup, contact behavior or another transient", and SI Table 2 says "establishing recovery but not the physical overload cause".

**Literature.** None needed.

**Alternatives.** Pickup, a common-mode or DC offset on the input, a wiring or reference problem, or a different channel assignment. The paper excludes none of them, as it says.

**Standard practice.** An unexplained overload is normally traced before the range is raised (P-8).

**Strongest reading.** The input saw a voltage beyond the 10 mV range; whether it was signal from the sample or something else is not established, and the sample alone cannot explain it if Fig. 3 refers to the same channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 zero-field panel, Fig. 2a, SI p. 8
- **Would settle it:** the raw trace at the overload, with the input channel and an unconnected-input test.
- **Summary:** an input-range event occurred; calling it "the signal" is unsupported, as the SI also says.

### B-05: successful recovery of the acquisition process

**Claim (verbatim).** "The repeated measurement returned 12 readable values, which were reported back to the main agent and confirmed successful recovery of the acquisition process." (p. 3)

**Internal evidence.** Fig. 2a shows 12 readings, X between about 0 and −50 nV (±3 nV). At 100 µA RMS that is X/I between 0 and −0.5 mΩ, a negative, scattered quantity about five times the 0.1 mΩ zero-field resistance of Fig. 3 at 300 K, if the channel is the same (calculation; Q-3). SI Table 2: "establishing recovery but not the physical overload cause". Readable is not the same as valid.

**Literature.** None needed.

**Alternatives.** The 12 values could be noise at the 1 V range (a signal of about 10 nV is 10^-8 of that range) or a different channel. Nothing in the paper excludes either.

**Standard practice.** A recovery would be confirmed by a value that reproduces the known resistance (P-3, P-5).

**Strongest reading.** The lock-in stopped flagging an overload and returned 12 numbers; whether they are the sample's resistance is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SI Table 2
- **Would settle it:** X/I from the retest against the 300 K zero-field resistance measured in the same wiring.
- **Summary:** readability was restored; validity of the readings is not shown.

### B-06: the 3 mA gate comparison

**Check.** Recomputed from SI Eqs. S4–S5: 3 × 1.04200 = 3.12600 µΩ (matches 3.126); |ΔY|/u = 4.15734/1.04200 = 3.99. Fig. 2b: the means read 54, 58.5 and 54 µΩ (±1.5), so the 3-mA minus return difference is about 4.5 ± 2 µΩ, consistent with 4.157. The quantity is Y/I, the out-of-phase component (axis label "Y/I (µΩ)"), not the resistance. The numbers agree across text, figure and SI. u is from four block means (3 degrees of freedom for each run); with about 6 degrees of freedom its relative uncertainty is about 1/√12 = 29 %, so the gate lies between about 2.2 and 4.0 µΩ at ±1 s.d. and the observed 4.157 µΩ exceeds all of that range (calculation). SI p. 7 calls the screen descriptive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the arithmetic and the figure agree; the quantity is Y/I and the gate is a screen.

### B-07: selects an excitation that supports a reliable resistance estimate

**Claim (verbatim).** "In this way, the agent automatically selects an excitation that preserves a consistent current–voltage response and therefore supports a reliable resistance estimate." (p. 4)

**Internal evidence.** The gate is applied to Y/I. At 100 K Y/I is about 55 µΩ (Fig. 2b) while the zero-field resistance is about 15 µΩ (Fig. 3, ±1), so the compared component is about 3.5 times larger than the resistance itself and is not the resistance. The comparison for X/I (the in-phase part, which carries the resistance) is not reported in the paper (Q-1). SI p. 7: "the failed screen did not uniquely distinguish heating, non-ohmic response, contact changes, pickup or temporal drift", and the check is "not a formal demonstration of 1% equivalence". The one fact established is that Y/I at 3 mA differs from the 1 mA runs by about 7 % while the two 1 mA runs agree.

**Literature.** None needed.

**Alternatives.** Heating or pickup at 3 mA would also move Y/I without moving X/I, and the reverse. The paper excludes none.

**Standard practice.** Current independence of the resistance is shown on the in-phase signal, over several currents, with uncertainty (P-3, P-8).

**Strongest reading.** At 100 K and 0 T, Y/I at 3 mA differs from 1 mA by more than the screening threshold and 1 mA repeats; 1 mA is therefore the safer of the two currents tested for Y/I. A statement about the resistance (X/I) is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b axis label, Fig. 3 zero-field panel, SI p. 7
- **Would settle it:** the same 1–3–1 bracket analysed for X/I with its uncertainty.
- **Summary:** the gate tests the quadrature component, so "reliable resistance estimate" is not shown.

### B-08: SNR of 6.81

**Check.** Recomputed from SI Eq. S8: |r| = √(5.9593² + 60.4140²) = 60.707 µΩ; u = √(6.9917² + 5.5346²) = 8.917 µΩ; SNR = 6.808. It agrees with 6.81 and with Fig. 2c. The origin of the cutoff is worded differently in the two places ("heuristically set by the QUANTA agent" on p. 4; "selected criteria" and "operational choices recorded for the campaign" in SI p. 6; Q-9), which does not change the number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the number recomputes; who chose the cutoff is described inconsistently.

### B-09: the 1 mA setting is more reliably detectable

**Claim (verbatim).** "QUANTA therefore retained the 1 mA setting, which provided a more reliably detectable signal." (p. 4)

**Internal evidence.** The SNR is formed from the complex magnitude, and that is dominated by Y (60.4 µΩ against X = −6.0 µΩ). The resistance of the sample sits in X. At 2 K and 0 T the zero-field resistance is about 1.6 µΩ (Fig. 3, ±0.5), below the 7.0 µΩ block uncertainty at 0.5 mA, and, scaling the noise as 1/I, below the roughly 3.5 µΩ expected at 1 mA (estimate). So at both currents the in-phase sample signal at 2 K and 0 T is not detected, and the SNR gate is passed or failed by the out-of-phase offset. At +9 T the resistance is about 300 to 420 µΩ (Fig. 3), far above the noise at either current. The conclusion "1 mA, not 0.5 mA" is conservative and harmless, and SI Table 2 says the equivalence of 0.5 mA "remained unproven".

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Detectability is tested on the signal of interest, at the condition where it is smallest (P-3, P-18). The test condition, 0 T, is where the sample signal is nearly zero.

**Strongest reading.** At 2 K and 0 T the complex signal at 0.5 mA is noisier than the chosen gate allows; this does not bear on the detectability of the field-dependent resistance, which is much larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. S8, Fig. 3 zero-field panel
- **Would settle it:** the in-phase SNR at the field where the measurement is to be used.
- **Summary:** the choice is safe, but the gate measures the quadrature offset, not the sample signal.

### B-10: the shorter setting never met the precision

**Check.** Fig. 2d: every 1-s point lies above 5 µΩ (about 5.5 to 15.5, ±0.5), so the statement holds for the 18 windows at 1 s. The 30 windows are 2×3×3 + 2×2×3 = 30 (SI p. 8): 18 at 1 s and 12 at 3 s. In Fig. 2d the 3-s windows (squares, at the 160 s and 323 s spans) lie both below 5 µΩ (about 3 to 4.8) and above it (two near 8 µΩ at 160 s), so the sentence's "any of the 30" mixes the two settings. SI p. 8 says all 30 windows were inconclusive under the full rules, which include a repeatability term, so the 3-s windows did not qualify either.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, SI p. 8
- **Would settle it:** the count of windows by setting, stated in the text.
- **Summary:** true for the 18 windows at 1 s; the count of 30 includes 12 at 3 s.

### B-11: a balanced choice of acquisition time

**Claim (verbatim).** "This test allows the system to balance measurement speed against data quality, selecting an acquisition time that is sufficiently long for reliable statistics without unnecessarily prolonging the experiment." (p. 4)

**Internal evidence.** Fig. 2d's own panel box reads "faster timing not qualified" and "30/30 windows inconclusive", and the caption says "The faster acquisition does not satisfy the required precision, so QUANTA retains the longer measurement condition". SI p. 8: "All windows remained inconclusive under the full acceptance rules … Independent follow-up qualification was not completed, and no net time saving was established." SI Table 2 (p. 9): "neither a timing setting nor a net time saving was qualified". The within-window u for 3 s is below 5 µΩ in some windows (Fig. 2d) but the total uncertainty needs the repeatability term, which was not qualified. The study compares the two time constants at equal averaging span; a speed-against-quality comparison needs equal total time including the settling wait. With uncorrelated readings at a fixed spacing, a three-times longer time constant should give about 1/√3 = 0.58 of the within-window u (estimate, white-noise assumption), and Fig. 2d shows ratios of roughly 0.4 to 0.9 across windows (±0.1), so the outcome is of the size the lock-in filter would give without any test, and says nothing about time-to-precision.

**Literature.** None needed.

**Alternatives.** The 1-s setting with more readings could reach 5 µΩ in the same total time; the paper does not test it.

**Standard practice.** A trade-off is shown by time-to-target-precision for each setting, with the settling time counted (P-6, P-12).

**Strongest reading.** At equal averaging span the 3-s time constant gave lower within-window scatter than 1 s; no acquisition time was qualified and no speed-against-quality balance was established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI p. 8, SI Table 2 p. 9, Fig. 2d
- **Would settle it:** time to reach u_total ≤ 5 µΩ, including settling, for both settings, with the repeatability term qualified.
- **Summary:** the main text says a sufficiently long time was selected; Fig. 2d and the SI say no setting or time saving was qualified.

### B-12: qualifies conditions, recovers from faults, evaluates trade-offs (TaP)

**Claim (verbatim).** "In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time." (p. 2)

**Internal evidence.** Qualifies measurement conditions: four screens, each at one temperature and field (300 K, 100 K, 2 K, 2 K with +9 T). The current screen tests Y/I (B-07) and the SNR screen the complex magnitude at 0 T (B-09). Recovers from instrument faults: one overload, where a different range returned readable values whose validity is not shown (B-05) and whose cause is open (B-04). Evaluates trade-offs: B-11, where no setting was qualified. SI Table 2 states these limits in plain words ("establishing recovery but not the physical overload cause"; "neither a timing setting nor a net time saving was qualified"). The main text states results more strongly: "confirmed successful recovery", "supports a reliable resistance estimate", "sufficiently long for reliable statistics". Fig. 2 is one sample and one pass; no repeated agent runs or baselines.

**Literature.** None needed. The checks are standard commissioning steps for lock-in transport.

**Alternatives.** A rule-based script would have produced the same four decisions given the same gates (the gates, not the LLM, set the decisions in b to d). Reply considered: the Fig. 2 panel boxes and SI Table 2 state the limits ("0.5 mA equivalence unproven", "faster timing not qualified", "establishing recovery but not the physical overload cause"), so the authors could say the claim is about capability and is honestly scoped. The figure and SI are indeed candid, but the Introduction (p. 2) and the main text (pp. 3–4: "confirmed successful recovery", "supports a reliable resistance estimate", "sufficiently long for reliable statistics") state the capabilities without them, so the stated-limitation rule does not lower the rating.

**Standard practice.** Qualification of lock-in transport conditions is normally shown on the in-phase signal at the measurement fields, with an independent check of the current (P-3, P-5, P-8).

**Strongest reading.** QUANTA applied four screening gates at single conditions on one sample, withheld 3 mA and 0.5 mA, and found that the 1-s lock-in setting did not meet a 5 µΩ target; it restored readable output after one overload without identifying its cause; the timing study was inconclusive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b–d, SI Table 2 p. 9, SI p. 7–8
- **Would settle it:** the three decisions repeated on the in-phase signal at the measurement field, with the timing study completed to a qualified setting.
- **Summary:** four screens were run; fault recovery, current choice and the time trade-off are narrower than stated.

## Group B summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-12 (E-01)
- Registry changes made in this phase: none
