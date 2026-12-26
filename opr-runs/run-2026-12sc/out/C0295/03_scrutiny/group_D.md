# Group D scrutiny

### D-01: Events in the grey band

**Check.** Reviewer's extraction of Fig. 7: 242 of 291 events (83 %) lie in 3.5–5.5×10^5. The band's width has no stated derivation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 83 % of 2023 events are in the band.

### D-02: Two clusters

**Check.** Medians of the groups in Fig. 7 are 4.77×10^5 and 9.51×10^5, ratio 1.99; Fig. 8 gives 4.72×10^5 and 9.51×10^5, ratio 2.02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clusters at one and two times a common step.

### D-03: Agreement with the expected value

**Claim (verbatim).** "The resulting flux jump amplitude distributions are consistent with the expected values derived from the SQUID and FLL configuration, with a main population centered between 4.5 × 105 and 5 × 105 ADUs." (Sec. 5, p21)

**Internal evidence.** Eq. 2 gives 4.36×10^5. Main-group medians are 4.77×10^5 (2023) and 4.72×10^5 (2025), 9 % and 8 % above (from Figs. 7, 8). No uncertainty is given on the nominal parameters, so 'consistent' has no test (P-16). Sec. 4.1 states the offset.

**Literature.** No outside value of the QUBIC parameters was opened.

**Alternatives.** A conversion factor about 9 % different from nominal (Rfb, Mfb, DAC step) would explain it.

**Standard practice.** A tolerance on the nominal factor, per channel, is needed.

**Strongest reading.** The main step is within about 10 % of the nominal value and recurs at twice that size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; Figs. 7, 8
- **Would settle it:** Measured Mfb and Rfb with uncertainties, or per-channel fits of the step size.
- **Summary:** Centre is 8–9 % above nominal with no stated tolerance.

### D-04: Causes of the offset

**Claim (verbatim).** "This offset may arise from uncertainties and channel-to-channel variations in the effective readout parameters ... The finite loop gain and the non-horizontal feedback load line may also introduce a small deviation" (Sec. 4.1, p15)

**Internal evidence.** Sec. 2.3 (claim A-06) says finite gain and load line make the jump lower than one quantum. The offset is upward, so that effect has the wrong sign to explain it; by the model under A-06 it can only widen the gap between nominal and observed conversion.

**Literature.** Not needed.

**Alternatives.** Parameter error (first sentence) remains a candidate.

**Standard practice.** Per-channel step sizes would test channel-to-channel variation (P-16).

**Strongest reading.** Readout-parameter error may explain the offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Sec. 4.1
- **Would settle it:** Per-channel step distribution against measured feedback parameters.
- **Summary:** Loop gain lowers the step, so it cannot produce an excess.

### D-05: Campaigns are alike

**Claim (verbatim).** "The amplitude distribution is remarkably similar to that observed in 2023" (Sec. 4.1, p14)

**Internal evidence.** Peak positions agree (4.77 and 4.72×10^5). The spread does not: main-group s.d. 2.9×10^4 against 3.9×10^4, events below 4.0×10^5 are 4 % against 13 %, events in 0.55–0.85×10^6 2 % against 6 % (reviewer's extraction).

**Literature.** Not applicable.

**Alternatives.** Different noise, scan mix or thresholds in 2025 (P-3).

**Standard practice.** Quote widths and tail fractions.

**Strongest reading.** Both campaigns show the same main peak and multiples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8
- **Would settle it:** A table of peak, width and tail fraction per campaign.
- **Summary:** Same peaks, wider distribution and larger tail in 2025.

### D-06: Cluster at three quanta

**Check.** About six 2025 events lie near 1.37–1.45×10^6 (Fig. 8), close to 3 × 4.72×10^5 = 1.42×10^6. 'Clearly identifiable' is generous for so few, but they are there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small group sits near three times the step.

### D-07: No population below one quantum

**Claim (verbatim).** "The absence of a substantial population below the nominal single quantum peak should therefore be interpreted in light of the saturation cut." (Sec. 4.1, p15)

**Internal evidence.** Fig. 8, the data being discussed, has 46 of 357 events (13 %) below 4.0×10^5 and 61 (17 %) below 4.2×10^5, down to 2.4×10^5 (reviewer's extraction from the vector figure). Even the 30 below 3.5×10^5 (more than three main-group s.d. below its median) are nearly as many as the 36 in the two-quantum group, which the paper calls a cluster. The Fig. 8 histogram shows the same tail.

**Literature.** Not needed.

**Alternatives.** The tail could be underestimated jumps (noise, drift, bad boundaries) or false detections above thr_amp = 2×10^5. A fixed per-channel step does not allow them as true jumps (P-20). Channel-to-channel gain spread of this size would also widen the upper side equally.

**Standard practice.** Events off the quantum grid should be inspected and counted (P-8).

**Strongest reading.** Most 2025 events are at or above one quantum; no second peak appears below it, so "population" could mean a distinct cluster, and part of the tail is scatter of the main peak.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** A table of the below-quantum events with their timestreams, classed as true, mis-measured or false.
- **Summary:** Fig. 8 itself shows 13 % of 2025 events well below the peak.

### D-08: Consistency shows robustness

**Check.** Agreement between campaigns shows the output is repeatable; it does not show the detections are correct, and the two differ in their tails (D-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8
- **Would settle it:** The same validation with known truth in both campaigns.
- **Summary:** Repeatability, not accuracy, is shown.

### D-09: Event-to-event variation

**Claim (verbatim).** "the amplitude is determined from the local baseline levels before and after each discontinuity, allowing the correction to account for possible event-to-event variations arising from the FLL operating point and the readout chain." (Sec. 4.1, p13)

**Internal evidence.** No channel with repeated jumps is used to show a real variation. For an integrating loop the step in one channel is a fixed multiple of R Φ0/M, so scatter within a channel would be estimator error (reviewer's model, A-06). The paper itself leaves a study with quantization to future work.

**Literature.** Not needed.

**Alternatives.** The spread may be measurement error that a quantized correction would remove (P-20).

**Standard practice.** Compare step sizes within single channels.

**Strongest reading.** The estimator can follow channel-to-channel differences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1
- **Would settle it:** Within-channel step sizes divided by the nearest integer, against their noise.
- **Summary:** No real event-to-event variation is demonstrated.

### D-10: Expected range in Fig. 12

**Claim (verbatim).** "The vertical dashed red lines indicate the expected amplitude range around the theoretical value." (Fig. 12 caption, p19)

**Internal evidence.** The lines are at about 4.6 and 4.9×10^5. The theoretical value of Eq. 2, 4.36×10^5, lies outside them. The captions of Figs. 7 and 8 describe the same lines as the region of the histogram peak (P-5).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Mark the Eq. 2 value on the plot.

**Strongest reading.** The lines bracket the observed peak bin.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12; Eq. 2; Figs. 7, 8 captions
- **Would settle it:** Relabel the lines and add 4.36×10^5.
- **Summary:** The 'theoretical' range excludes the theoretical value.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
