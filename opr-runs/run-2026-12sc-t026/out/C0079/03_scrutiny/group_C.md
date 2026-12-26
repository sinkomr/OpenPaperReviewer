# Group C: High-count-rate operation and timing

### C-01: Stable maximum bias current with MCR

**Claim (verbatim).** "the MCR readout maintains a nearly constant maximum applicable bias current as the count rate increases" (Sec. 4; Sec. 3.2, Fig. 4a)

**Internal evidence.** Undoing the 3D projection of Fig. 4a gives 27.0 uA (+/- 0.3) at all six rates up to about 12 Mcps.

**Literature.** A resistive DC path to ground is known to remove this effect [C-001, C-002].

**Alternatives.** None that matters for the observation.

**Standard practice.** P-12: one device; the rates of the curves and the criterion for the maximum current are not stated.

**Strongest reading.** As written, up to about 12 Mcps on this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Upper current is constant within reading error at all rates shown.

### C-02: Conventional readout compresses the range

**Check.** Fig. 4b: about 27.0 uA at the lowest rate falling to 22.2 uA (+/- 0.3) near 12 Mcps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The decrease is clear in the data.

### C-03: Charge accumulation explains the compression

**Claim (verbatim).** "The resulting charge accumulation in the coupling capacitor produces a count-rate-dependent baseline shift, which perturbs the effective bias condition of the SNSPD." (Sec. 3.2)

**Internal evidence.** Not fitted in the paper.

**Literature.** Kerman et al. show that with no DC path but the nanowire, the current recovers towards a value above I_b that grows with rate [C-002].

**Alternatives.** Heating would not be expected to differ between the two readouts.

**Standard practice.** P-14: the paper omits the estimate. Here: the mean current excess is about I_b r tau_e, so I_max(r) ~ I_max(0)/(1 + r tau_e). With tau_e = 10 ns (read from the Fig. 3a tail) this gives 26.5, 25.9, 24.8 and 24.0 uA at 2, 4, 9 and 12 Mcps, against 25.0, 24.2, 22.6 and 22.2 uA measured: right sign and order of size, but only about 60% of the fall; the rest is not accounted for.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-002
- **Summary:** An order-of-magnitude estimate and prior work agree with the mechanism.

### C-04: Short memory credited with removing bias drift

**Claim (verbatim).** "By configuring the readout memory time to be comparable to the electrical recovery time of the nanowire, the MCR architecture ... suppressing charge accumulation and the associated baseline and bias-point drift at high count rates." (Abstract; Secs. 3.2, 4)

**Internal evidence.** Fig. 4 compares a long-capacitor circuit without the branch to a short-capacitor circuit with it, so two things change at once. By the paper's own Eqs. (2)-(3) the matched load is a pure resistance at DC and all frequencies: the detector current does not depend on C_tot at all, and its mean has a DC return through R_RL and L_RL. Bias-point drift is therefore removed by the RL branch for any matched C_tot, long or short. C_tot sets only the memory of the amplifier-side output. The output baseline itself is not measured.

**Literature.** Cahall et al. use an L-R path to ground so that the detector is not reverse biased at high rates [C-001]; Kerman et al. remove the shift with a DC-coupled resistive load [C-002].

**Alternatives.** DC path through the branch (not memory matching): predicted by the circuit and not tested against.

**Standard practice.** P-4: no branch-only (large C_tot) or capacitor-only control.

**Strongest reading.** The MCR circuit as a whole removes the bias-point drift (C-01). The drift removal follows from the DC return in the branch; memory matching shapes the output pulse.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2)-(3), Fig. 4; C-001; C-002
- **Would settle it:** Fig. 4 with the RL branch and a large capacitor (and L_RL = R_L^2 C_tot or simply a resistor to ground), and with the small capacitor and no branch.
- **Summary:** The bias drift is removed by the branch's DC path, independent of the capacitor; the circuit effect stands.

### C-05: Jitter at 10 Mcps

**Claim (verbatim).** "Experimentally, the MCR architecture reduces the timing jitter from approximately 45 ps to 29 ps at 10 Mcps" (Abstract; Fig. 5)

**Internal evidence.** Interpolating Fig. 5 on the log axis gives about 45 ps (conventional) and 28.5 ps (MCR) at 10 Mcps, and the two series separate steadily from 0.5 Mcps. The bias is 0.92 of each readout's own maximum, about 24.8 uA (MCR) against about 20.6 uA (conventional) at this rate; the body states the protocol, the abstract does not. If the whole fall of the conventional limit were a DC shift (C-03), the effective current at detection would be similar in the two; the C-03 estimate accounts for only part of the fall, so this is not established.

**Literature.** Count-rate-dependent jitter in SNSPD readout is established [C-010].

**Alternatives.** Bias current difference: possibly offset by the DC shift, but not measured. Multiphoton events: only the single-photon peak is fitted for both.

**Standard practice.** P-2, P-12 depart: one device, no error bars, fit not shown. The 16 ps gap is large against the point-to-point smoothness (below 1 ps).

**Strongest reading.** As written, on this device under this bias rule.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 3.2
- **Summary:** Read correctly from a smooth data series; obtained at each readout's own bias, one device.

### C-06: Jitter gain attributed to suppressed baseline fluctuation

**Claim (verbatim).** "By mitigating baseline shifts and fluctuations[18], the MCR readout helps maintain a more stable pulse-detection threshold, thereby reducing the associated timing degradation at high count rates." (Sec. 3.2)

**Internal evidence.** No baseline is measured for either readout in this paper, and the conventional capacitor value is not given.

**Literature.** The preprint of ref. [18] reports, at 10 Mcps and for coupling capacitors of 2.2 to 100 nF, that shortening the readout time constant raises the baseline standard deviation and the jitter (about 38 ps near 830 ns to 140 ps near 100 ns) [C-004]. That is the preprint's version; the published text was not opened. The MCR circuit (33-100 pF, bipolar, matched) lies far outside that range and has a different waveform, so the source neither establishes nor excludes a gain there. A linear estimate shows the sign can depend on which part of the baseline is counted.

**Alternatives.** Narrower pulses with less overlap, different amplitude and slope at threshold, different bias current: none separated.

**Standard practice.** P-15 departs.

**Strongest reading.** Jitter is lower with MCR at high rates (C-05); why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; C-004
- **Would settle it:** Measure the pre-event baseline distribution for both readouts versus rate, and jitter versus C_tot down to the MCR value.
- **Summary:** No baseline data, and the cited source's preprint reports the opposite trend in its tested range.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
