# Group F: MDI-QKD modelling

### F-01: Modelled MDI-QKD gain

**Claim (verbatim).** "An overall increase in secret key rate and transmission distance are observed along with an improved tolerance to timing misalignment between incoming WCPs are observed using a three-decoy state MDI-QKD model." (Abstract, p. 1; Fig. 5)

**Internal evidence.** Fig. 5 shows higher rate, longer range and a wider delay window for the PNR analysis. §4 lists intensities, probabilities, loss, efficiency and dark counts; error-correction leakage, security parameters, statistical-fluctuation method, misalignment and the pulse model are not in the main text.

**Literature.** The model builds on established MDI-QKD modelling [C-008] and finite-key analysis [C-009]. Neither source treats this PNR veto.

**Alternatives.** Rejecting events with two photons on one detector can plausibly lower errors in the X basis without discarding single-pair events, so a gain is physically plausible. Its size depends on the unavailable detector model.

**Standard practice.** A model result of this kind needs its equations and parameters (P-21). No key-exchange experiment is claimed.

**Strongest reading.** In a model described as using the Section 3 detector response, PNR selection raises the simulated key rate.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4 pp. 9–12, Fig. 5; C-008; C-009
- **Would settle it:** S5 and S4: detector-pulse model, error-correction efficiency, security parameters, misalignment and pile-up treatment, and code.
- **Summary:** Fig. 5 shows the gains in the authors' model, whose key inputs and detector model are not available.

### F-02: Zero-delay key rate

**Check.** Fig. 5a peaks are at these values, and the ratio of the rounded values is 1.108. This is agreement of text with the model output, not a check of the model (F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The numbers agree with the plotted model curves.

### F-03: Positive-rate delay window

**Check.** Crossings are near ±108 and ±116 ps. The gain is 16 ps, about 8 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The zero crossings in Fig. 5a give these full widths.

### F-04: Distance at 120 ps

**Check.** The 120 ps curves end near 35.6 and 46.2 km. 120 ps lies outside the positive-rate window at 50 km total distance (Fig. 5a), which is consistent because these distances are shorter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Matches the distance panel and recomputes to 29.8 %.

### F-05: Accumulated key length

**Claim (verbatim).** "The total length of useful secret key increases from 17.53 Mbits for simple threshold detection to 23 Mbits with PNR-selection, representing a 31.2% increase" (§4, p. 11; key-length panel of Fig. 5)

**Internal evidence.** The vector coordinates of the key-length panel give end values of 17.53 Mbit (threshold, matching the text) and 20.9 Mbit (PNR). The text's 23 Mbit and 31.2 % do not match; 20.9/17.53 = 1.19. The top of the PNR shaded band is near 22 Mbit.

**Literature.** Not a literature question.

**Alternatives.** The text may quote another run set or a different statistic; the paper does not say.

**Standard practice.** Text and figure should give one value (P-3).

**Strongest reading.** In the plotted model, PNR selection raises the final key length by about 19 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, key-length panel (printed as panel b)
- **Would settle it:** The values of the 20 simulated runs; a corrected figure or text.
- **Summary:** The plotted PNR curve ends near 20.9 Mbit, a gain of about 19 %, not 23 Mbit and 31 %.

### F-06: Need for synchronization

**Claim (verbatim).** "results in increased tolerance to timing mismatch during the course of the MDI-QKD run without the need for elaborate timing synchronization between QKD runs." (§4, p. 11)

**Internal evidence.** The window grows from ±108 to ±116 ps; the drift modelled is bounded to ±150 ps, beyond both. No case without synchronization over a realistic drift is compared with one with it. The conclusion itself says only that PNR selection 'can complement' synchronization.

**Literature.** Not a literature question.

**Alternatives.** None.

**Standard practice.** Would need a drift comparison (P-10).

**Strongest reading.** PNR selection modestly widens the tolerable delay in the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, §4 p. 11, Conclusion p. 13
- **Would settle it:** Key rate with and without active synchronization for a realistic measured drift.
- **Summary:** A window wider by 16 ps does not show that synchronization can be dropped.

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
