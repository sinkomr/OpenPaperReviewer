# Group B: Low-count-rate behaviour

### B-01: Measured amplitude ratio

**Check.** 73/90 mV = 0.81 as read from Fig. 3a. Bias current for this trace is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted peaks.

### B-02: Cause of the amplitude loss

**Claim (verbatim).** "This discrepancy is mainly attributed to the insertion loss introduced by the practical RL branch in the experimental circuit" (Sec. 3.1)

**Internal evidence.** No measurement or simulation with a lossy branch is shown.

**Literature.** None cited.

**Alternatives.** A short high-pass also attenuates a pulse whose rise is not instantaneous. Estimate for tau_e = 10 ns and R_L C_tot = 5 ns: the peak relative to a long-memory readout is 0.90, 0.83 and 0.76 for exponential rise times of 0.2, 0.5 and 1.0 ns (numerical first-order high-pass; rise times assumed). That covers the observed 0.81 with no branch loss. The rise time and the capacitor actually used are not given.

**Standard practice.** P-5: a simulation with the measured rise time and component parasitics would separate the two.

**Strongest reading.** The ideal simulation does not reproduce the measured ratio; the cause is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Fig. 3a
- **Would settle it:** Re-simulate with the measured rise time, the actual C_tot, L_RL and their parasitics.
- **Summary:** No evidence given; pulse differentiation with a finite rise time explains the number as well.

### B-03: SDE and DCR unchanged

**Check.** Normalized SDE curves nearly overlap. DCR with MCR is higher by up to a few times at low bias and about 1.5 times higher near 25 uA; the paper says this is ambient light and temperature but gives no data for either. Absolute SDE is not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SDE shapes agree; the DCR offset is visible and its stated cause untested.

### B-04: Low-rate jitter unchanged

**Check.** The two histograms overlap in Fig. 3c, and the lowest-rate points of Fig. 5 are 19.2 and 19.7 ps. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Histograms and Fig. 5 agree.

### B-05: Low-frequency noise suppression

**Claim (verbatim).** "its shortened electrical memory modifies the low-frequency response of the readout chain and suppresses low-frequency noise contributions." (Sec. 3.1)

**Internal evidence.** No noise spectrum or rms noise is shown for either configuration. Equal jitter at 81% amplitude is consistent with it, and also with a slew rate that is unchanged.

**Literature.** None cited.

**Alternatives.** The jitter at 25 uA may be set by rise-edge slew rate and detector-intrinsic terms that the coupling capacitor barely affects.

**Standard practice.** P-5: measure noise with both readouts.

**Strongest reading.** Low-rate jitter is unchanged; the reason is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Measure rms noise and edge slew rate for both readouts.
- **Summary:** No noise data support the stated cause.

### B-06: Monotonic recovery seen in the experiment

**Claim (verbatim).** "the detector maintains a smooth and monotonic bias-current recovery without observable ringing or overshoot." (Sec. 3.1, Fig. 3d)

**Internal evidence.** The MCR g2 rises smoothly with no peak above 1. But g2 follows efficiency, not current. Fig. 3b shows efficiency nearly flat above about 23 uA, so a moderate overshoot of the current would hardly change g2 if the bias was on the plateau. The bias used for Fig. 3d is not stated.

**Literature.** None needed.

**Alternatives.** Saturated efficiency hiding overshoot: not excluded.

**Standard practice.** P-16: repeat at a bias on the slope of the efficiency curve.

**Strongest reading.** No ringing or overshoot is visible in g2 at the (unstated) bias used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d
- **Would settle it:** g2 at a bias where efficiency still depends steeply on current, or a direct recovery measurement.
- **Summary:** g2 shows no overshoot signature, but is insensitive to it on an efficiency plateau.

### B-07: Cause of the faster autocorrelation recovery

**Claim (verbatim).** "the SNSPD experiences a larger effective load resistance during its bias-current recovery, resulting in a somewhat shorter effective recovery time." (Sec. 3.1, Fig. 3d)

**Internal evidence.** The paper gives R_RL about 51 ohm and R_L about 47 ohm. The MCR load lies between these (47 ohm at high frequency, 51 ohm at DC), so tau = L_k/R can shorten by at most 51/47 = 1.085. If only tau changes, g2(t) = SDE(I(t))/SDE(I_b) is compressed in time by that same factor at every level, whatever the shape of SDE(I). Read from Fig. 3d, the conventional-to-MCR ratios of the times after the event are 14.3/11.9 = 1.20 at g2 = 0.5, 25.7/16.5 = 1.56 at 0.9 and 31/18.7 = 1.66 at 0.95 (reading error about 0.5 ns). All exceed 1.085, and the ratio changes with level.

**Literature.** tau = L_k/R is the standard reset-time model [C-009].

**Alternatives.** Possible causes: a different bias current or temperature in the two runs; discriminator re-arming on the long conventional pulse tail; a current recovery in one configuration that is not a single exponential (for example a real conventional circuit that departs from the model). None is examined.

**Standard practice.** P-16 departs: no fit of either curve is given.

**Weight.** No conclusion in Sec. 4 uses the speed difference or its cause; the recovery claim there rests on Eqs. (2)-(3). The explanation needs correcting.

**Strongest reading.** The MCR g2 recovers clearly faster than the conventional one; the resistance difference accounts for only a small part.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1 text and Fig. 3d; C-009
- **Would settle it:** Fit both curves at identical bias and temperature, and record the current recovery or vary the discriminator threshold.
- **Summary:** A 1.085 resistance ratio cannot produce the measured 1.2 to 1.7 ratio of recovery times.

### B-08: Low-rate performance preserved

**Claim (verbatim).** "maintaining nearly unchanged timing performance at low count rates" (Abstract; Secs. 3.1, 4; Figs. 3, 5)

**Internal evidence.** 19.5 ps for both at 25 uA; 19.2 vs 19.7 ps at the lowest rate in Fig. 5.

**Literature.** Not needed.

**Alternatives.** None relevant.

**Standard practice.** P-12: one device, no error bars; adequate for a statement of near equality.

**Strongest reading.** As written, for the one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 5
- **Summary:** Two measurements show equal low-rate jitter.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
