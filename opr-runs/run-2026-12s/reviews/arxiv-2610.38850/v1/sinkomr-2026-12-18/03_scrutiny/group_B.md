# Group B: Autonomous calibration and parameter selection on TaP (Fig. 2)

### B-01: Overload recovery

**Check.** Fig. 2a shows the lock-in in OVERLOAD at 10 mV / 10 µV with 0 accepted readings, then READABLE at 1 V / 50 mV with 12 readings (X scattering from about 0 to −50 nV); SI Table 2 gives "12/12 readable values". The statement is limited to readability and "recovery of the acquisition process", which the data show. (Whether the retest values are a measurement of the sample is a separate point, B-02.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a and SI Table 2 show the overload cleared and 12 readable values returned.

### B-02: The agent's diagnosis of the overload

**Claim (verbatim).** "interpreted the event as an instrumental range problem rather than a material response and formulated a corrective action" (p. 3)

**Internal evidence.** The overload is plainly instrumental, not a material response. "Range problem" is narrower. An order-of-magnitude estimate (calculation, from values read off Fig. 3, assuming the same sample and contacts as Fig. 2, which the paper does not state): the zero-field resistance at 300 K is about 0.10 mΩ (±0.005), so at 100 µA RMS the sample's in-phase signal is about 10 nV (0.10 mΩ × 100 µA = 1.0 × 10⁻⁸ V). The first attempt overloaded a 10 mV input range with 10 µV sensitivity, a signal at least 10³ above the expected sample voltage (10 µV / 10 nV), so something other than the sample (pickup, common-mode, grounding, wiring or input configuration) drove it. After moving to 1 V / 50 mV, the 12 values scatter about 0 to −50 nV (Fig. 2a inset) around a negative mean, the same size as the scatter and larger than the expected 10 nV signal. SI p. 9 states: "establishing recovery but not the physical overload cause". The main text's "instrumental range problem" is thus a narrower statement than the SI supports.

**Literature.** None needed.

**Alternatives.** Pickup or common-mode signal, input mis-wiring, phase-reference problem. None is excluded.

**Standard practice.** Identify the overload source (shorted input, disconnected sample) before changing the range; widening the range by this factor reduces resolution (P-8, P-5).

**Strongest reading.** The agent identified an instrumental origin and widened the range; the cause of the large signal was not identified, as the SI says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2a; Fig. 3 zero-field panel; SI p. 9 (Table 2)
- **Would settle it:** Repeat with the sample inputs shorted and with the source off, recording the input level at 10 mV range.
- **Summary:** The overload was instrumental, but "range problem" is more specific than the SI, which says the cause is unidentified.

### B-03: The 3-mA difference and threshold

**Check.** SI Eq. S4 and S5: ΔY = −4.15734 µΩ, u_Δ,Y = 1.04200 µΩ, so 3 u_Δ = 3.12601 µΩ (recomputed: 3 × 1.042 = 3.126 ✓) and |ΔY|/u_Δ = 3.99. Fig. 2b means (about 54, 58.5, 54 µΩ at 1, 3, 1-return mA) agree with a 3-mA minus return difference of +4.2 µΩ within the ±1 µΩ reading uncertainty. The value is for the Y/I channel, which the main text does not say (the figure axis and the SI do); this is addressed in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The numbers match the SI and Fig. 2b and recompute from the stated inputs.

### B-04: Reliable resistance estimate from the current gate

**Claim (verbatim).** "In this way, the agent automatically selects an excitation that preserves a consistent current–voltage response and therefore supports a reliable resistance estimate." (p. 4)

**Internal evidence.** The gate is applied to Y/I, the quadrature component (Fig. 2b; SI Eq. S4). Fig. 3 gives a zero-field resistance of about 15 µΩ at 100 K (±3) and 2 µΩ at 2 K (±3), assuming the same crystal and contacts as Fig. 2 (not stated). Y/I is 55 to 60 µΩ in Fig. 2b and 2c: 3.6 to 3.9 times that at 100 K, at least 12 times at 2 K. Without it, SI Eq. S8 gives X/I = −5.96 ± 6.99 µΩ and Y/I = 60.41 ± 5.53 µΩ for the 0.5-mA run at 2 K, so Y is ten times X and X is not resolved from zero. A 4 µΩ change in Y/I says little about the unshown X/I. The failed screen "did not uniquely distinguish heating, non-ohmic response, contact changes, pickup or temporal drift" (SI p. 7). The source range is not given; SI Fig. 5 shows a range-dependent shift of about 4%.

**Defence pass (Phase 7).** The channel is disclosed (axis label, SI Eq. S4) and the rules are called operational; that does not answer the channel: X/I is not shown, yet the main text concludes "a reliable resistance estimate". Major stands: if the finding is right, the Fig. 2b and 2c demonstrations of "qualifies measurement conditions" (B-09) narrow to the quadrature channel.

**Strongest reading.** The quadrature signal at 3 mA differed from the return by about four times its uncertainty; current independence of the resistance is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b; Fig. 3 zero-field panel; SI Eq. S4, S8; SI Fig. 5
- **Would settle it:** X/I for the same bracket.
- **Summary:** The gate was applied to the quadrature channel, which exceeds the sample's resistance, so it does not show a reliable resistance estimate.

### B-05: SNR 6.81 against 10

**Check.** Recomputed from SI Eq. S8: sqrt(5.9593² + 60.414²) = 60.71; sqrt(6.9917² + 5.5346²) = 8.917; ratio 6.808 ✓ (paper 6.8079). The statement of the number is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The SNR recomputes from the SI inputs.

### B-06: 1 mA is more reliably detectable

**Check.** The SNR is dominated by the Y channel (|Y| = 60 µΩ against |X| = 6 µΩ), so it measures detectability of the quadrature offset, not of the sample resistance. Using the in-phase values, |X|/u_X = 5.96/6.99 = 0.85 at 0.5 mA, and the sample's expected 2 K zero-field resistance (about 2 µΩ) is below the noise at either current. The SNR at 1 mA is not given in the text; Fig. 2c shows the 1 mA error bar (about ±3 µΩ) smaller than that at 0.5 mA, so a higher SNR for 1 mA is plausible from the plot. The decision (stay at 1 mA) is conservative and not harmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; SI Eq. S7 and S8
- **Would settle it:** The 1-mA SNR and the in-phase X/I detectability at each current.
- **Summary:** Retaining 1 mA is reasonable but the SNR is the quadrature-dominated one and the 1-mA value is not given.

### B-07: The 30 windows

**Check.** SI p. 8: 30 = 2×3×3 + 2×2×3 windows, of which 18 are 1-s and 12 are 3-s windows (recomputed ✓). Fig. 2d shows all 1-s within-window u values at 6 to 16 µΩ, above 5 µΩ; so the statement holds for the 18 1-s windows, not "30". The count in the main text is wrong; the SI says all 30 were inconclusive, which includes the 3-s windows. The main text does not mention that the longer setting was also not qualified (see B-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; SI p. 8 (Sec. 2.2, window count)
- **Would settle it:** Reword to 18 of 18 1-s windows, and state the 3-s result.
- **Summary:** The 1-s windows all missed the target but the "30" counts both settings.

### B-08: Speed against data-quality trade-off

**Claim (verbatim).** "This test allows the system to balance measurement speed against data quality, selecting an acquisition time that is sufficiently long for reliable statistics without unnecessarily prolonging the experiment." (p. 4)

**Internal evidence.** SI p. 8: "All windows remained inconclusive under the full acceptance rules" and "Independent follow-up qualification was not completed, and no net time saving was established." SI Table 2 (p. 9): "neither a timing setting nor a net time saving was qualified". Fig. 2d shows 3-s within-window values of about 3 to 5 µΩ under the dashed line, but the line is the total target and the values are the within-window part only; repeatability was unresolved. So no acquisition time was shown sufficient.

**Literature.** None needed.

**Alternatives.** None needed; this is the paper's own record.

**Standard practice.** More than two traces per setting (P-20, P-21).

**Defence pass (Phase 7).** The authors can reply that the sentence only says the longer setting was retained, that the 3-s values are under 5 µΩ, and that the panel itself reads "AI: faster timing not qualified" and "30/30 windows inconclusive" (p. 5). That answers the severity, not the verdict: the SI states the opposite of "sufficiently long for reliable statistics". Severity is lowered from Major to Minor because the limit is stated in the figure panel, the caption and the SI, and the headline wording (p. 2) is "evaluates trade-offs", which a comparison left unqualified still is (B-09).

**Strongest reading.** The agent compared two time constants against a fixed target; the shorter failed, the longer was not qualified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: SI p. 8 (Sec. 2.2); SI p. 9 (Table 2); Fig. 2d
- **Would settle it:** A completed qualification of the 3-s setting with the between-run term from several traces, and a stated time saving.
- **Summary:** The SI states no timing setting and no time saving was qualified, contrary to the main-text sentence; Fig. 2d says so too.

### B-09: TaP: qualifies, recovers, evaluates trade-offs

**Claim (verbatim).** "In the non-magnetic Weyl semimetal TaP, QUANTA qualifies measurement conditions, recovers from instrument faults and evaluates trade-offs between signal quality and acquisition time." (p. 2)

**Internal evidence.** Qualifies conditions: two settings were withheld (3 mA, 0.5 mA) and 1 mA retained with 180 of 180 valid readings, but the gates act on the quadrature channel (B-04, B-06). Recovers from faults: one overload cleared by a range change (n = 1), cause unidentified (B-02). Evaluates trade-offs: done as a comparison of two time constants but left unqualified, as Fig. 2d and the SI say (B-08); the literal word "evaluates" is met, the stated outcome is not.

**Literature.** None needed.

**Alternatives.** The gates are fixed numerical rules chosen by people ("operational choices", SI p. 6); the same decisions follow from a script applying them, so the demonstration does not isolate the agent's contribution (see E-04).

**Standard practice.** At least one in-phase demonstration per gate and a complete trade-off (P-12, P-13, P-14).

**Defence pass (Phase 7).** The authors can reply that the three verbs are each illustrated: two settings were withheld by the gates, an overload was cleared, and two time constants were compared. The review answers this: the first verb rests on gates applied to the quadrature channel (B-04), the second on one example whose cause the SI leaves open, and the third was evaluated but left unqualified. Because the narrower form (gated rejection, one recovery, an inconclusive timing comparison) stands, the headline rule gives Major.

**Strongest reading.** In the logged examples the system rejected two excitation settings by preset rules, cleared one overload, and compared two time constants without qualifying either.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2; SI p. 8 and 9; p. 6 to 7
- **Would settle it:** The in-phase repeat of the current and detectability gates and a qualified timing setting.
- **Summary:** The trade-off was evaluated but left unqualified; qualification rests on gates applied to the quadrature channel and fault recovery on one example.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09 (E-01, E-03)
- Registry changes made in this phase: none
