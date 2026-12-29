# Group E: Spoken digits and digital twin

### E-01: 83% spoken-digit accuracy

**Claim (verbatim).** "we demonstrate input encoding optimization on benchmark data for spoken-digit recognition, achieving 83% accuracy" (Abstract; §2.5; Fig. 5D-E)

**Internal evidence.** The diagonal of Fig. 5D sums to 336 of 400 (84%), consistent with 0.83 averaged over 10 fold shuffles. The optimised encoding was measured on the device, up from 0.47 with the baseline encoding. Caveats that set the scope: 400 recordings, speakers mixed across folds, one hardware run per encoding, and §4.7 does not say whether the recordings used by the optimiser were separate from these 400. Optimisation was in simulation only, which limits direct fitting to the measured data.

**Literature.** No outside comparison is claimed.

**Alternatives.** Encoding choice tuned on the evaluation recordings; speaker identity shared between folds. Neither changes the measured number.

**Standard practice.** A held-out speaker or recording set would be expected for a generalisation statement (P-2).

**Strongest reading.** 83% cross-validated accuracy on this 400-recording subset with the optimised encoding.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D; §4.7
- **Summary:** Confusion matrix sums to 336/400; optimised encoding was run on the hardware.

### E-02: Surrogate-based encoding optimisation

**Claim (verbatim).** "Using our model as a digital twin for reservoir evolution, we demonstrate input encoding optimization on benchmark data" (Abstract; §2.5)

**Internal evidence.** Fig. S6 documents a two-stage CMA-ES search; the final encoding was applied to the device and accuracy rose from about 0.47 to 0.83 (Fig. 5E). The twin predicts lower fitness (best ≈0.72 and ≈0.79) than the hardware result, and only one optimised point is measured, so quantitative fidelity of the twin is not established, only that its suggestion helped. Part of the gain comes with more input (16×10 against 8×8), seen in the reference rising from 0.53 to 0.58.

**Literature.** No outside source needed.

**Alternatives.** A hand choice of 16 channels and longer read time might do as well; no such ablation is shown.

**Standard practice.** An ablation against random search or hand-tuning with the same budget is optional for this claim.

**Strongest reading.** The surrogate-guided search produced a much better hardware encoding.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5E; Fig. S6
- **Summary:** An encoding found in simulation raised hardware accuracy from 0.47 to 0.83.

### E-03: One-time surrogate transfers to hardware

**Claim (verbatim).** "This shows that the surrogate model, trained once on device data, can be used to design input encodings that transfer to the real hardware." (§2.5, p. 12)

**Internal evidence.** §2.5 says the XGBoost model was used "this time retraining it on shorter timescales and with a larger number of short-scale examples". So it was not the model trained once for Fig. 3. The retraining data, its error and its parameters are not described. Fig. S2D lists 8 channels and 32 time bins, which matches neither encoding of §4.7 (8×8, 16×10).

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-7.

**Strongest reading.** A surrogate trained on device data suggested an encoding that worked on the device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.5; §4.7; Fig. S2D
- **Would settle it:** Describe the retraining set and report predicted against measured accuracy for several encodings.
- **Summary:** Transfer is shown once; the text also says the surrogate was retrained on new short-timescale data.

### E-04: Gain attributed to the reservoir

**Claim (verbatim).** "compared against a linear model trained directly on the spectrogram, which isolates the performance gained from the reservoir itself" (§2.5, p. 12; Fig. 5E margin +0.25)

**Internal evidence.** The reference is a ridge classifier on the 160 cochleagram values. The reservoir features come only from constant-on read windows between PWM writes (§2.5, §4.7; Fig. 5B), so they depend on the input only through memory in the sample or instrument; mirror runs put the instrument term near 0.7% (Fig. S5). The baseline encoding scored below the reference (0.47 against 0.53), so the pipeline does not gain from extra features automatically (Fig. 5E).

**Literature.** No outside source is needed.

**Alternatives.** Instrument history (LED, amplifier) could contribute; the speech protocol was not run on a mirror. A digital nonlinear expansion might match 0.83, but the claim does not say otherwise.

**Standard practice.** A mirror run (P-3) and a dimension-matched digital baseline (P-8) would be useful additions; neither is needed for the claim.

**Strongest reading.** The hardware reservoir beats a linear classifier on the raw cochleagram by about 0.25.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.5; §4.7; Fig. 5B, 5E; Fig. S5
- **Summary:** Read windows carry input information only through memory, so the margin over a linear classifier comes from the reservoir.

### E-05: Real-time processing rate

**Claim (verbatim).** "The overall processing rate is chosen so that the data is processed at the same rate that it is produced in the real world, i.e. one spoken digit per second." (§2.5, p. 12; Conclusions)

**Internal evidence.** With the §4.7 settings (16 bursts, 10 bins, Tr 162 µs, Tw 79 µs; Fig. 5B) one clip takes about 16 × 2.73 ms ≈ 44 ms of optical time, far under 1 s. But §4.7 computes the cochleagram with Hilbert envelopes on the host, normalises each recording to its own maximum (which needs the whole clip) and streams it to the device. No timing of host processing, streaming, device write-read or readout is reported. Fig. 5B suggests ~2.7 ms per burst, so the optical step itself is fast.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Real-time claims need a measured end-to-end latency with causal preprocessing.

**Strongest reading.** The optical write-read step keeps up with one clip per second; end-to-end real-time operation with a causal front end is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.7; Fig. 5B
- **Would settle it:** Measure end-to-end latency with causal front-end processing.
- **Summary:** Optical time of about 44 ms per clip keeps pace; end-to-end latency with causal preprocessing is not reported.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
