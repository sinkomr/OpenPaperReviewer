# Group D: What PNR selection does to the interference

### D-01: Attribution to resolving single-photon coincidences

**Claim (verbatim).** "These observations are attributed to the improved capability to resolve single-photon coincidence events at the expense of multi-photon ones, especially for small time delays between the input WCPs." (Abstract, p. 1)

**Internal evidence.** Fig. 2d and Fig. 3c show that the veto removes more events at small delay. The text (§3, p. 5) says its model accounts for overlapping electrical pulses, so the delay dependence is electrical as well as optical. At ±550 ps, where the threshold curve is back at its baseline (0.97 and 0.99), the HIGH fraction is still 0.18–0.19 against 0.131 at ±3000 ps. A counting estimate (methods, topic 2): for distinguishable inputs, each detector receiving x = 0.26 detected photons per pulse pair and HIGH meaning two or more in the electrically summed pulse, f_HIGH is 0.233 at zero delay and 0.130 when the pulses are far apart. The measured values are 0.231 and 0.131; with fully interfering inputs the same estimate gives 0.235. The one parameter x, fixed from the far value, predicts the dip value within 0.01 at all five μ of Fig. 3c.

**Literature.** For phase-randomized coherent states the single-photon-per-port coincidence at zero delay is at least half that of distinguishable inputs, the same 50 % limit as for threshold detection [C-001]. SNSPD number resolution depends on the electrical pulse shape and timing [C-011].

**Alternatives.** Interference-specific rejection: not supported, since distinguishable inputs would be rejected equally often. Pile-up of the two inputs' pulses on one detector: reproduces the measured fractions. No control in the main text separates them; S2 mentions a 'HIGH response control experiment' that was not available.

**Standard practice.** A post-selection effect on a HOM dip is normally compared with a distinguishable-input reference at the same delay (P-7, P-17).

**Strongest reading.** The PNR curve differs from the threshold curve because a veto whose rate depends on the overlap of the two inputs' electrical pulses removes more events near zero delay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d, Fig. 3c, §3 p. 5; C-001; C-011
- **Would settle it:** A scan with crossed polarizations (distinguishable inputs) analysed both ways: the attribution to interference predicts no PNR dip, pile-up predicts a dip of about 11 % at μ = 0.56.
- **Summary:** The HIGH veto does remove more events near zero delay, but it does so through pulse pile-up that needs no interference.

### D-02: Improvement of the HOM profile

**Claim (verbatim).** "These observations reveal the benefits of rejecting multi-photon coincidence events in improving the HOM interference profile." (Conclusion, p. 13)

**Internal evidence.** "These observations" covers the measured curves and, in the sentence just before, the decoy-bounded visibility (Fig. 4). For the curves: the visibility is referenced to ±3000 ps, where the two inputs cannot pile up in the read-out. Since Q_pnr = Q_th(1 − f_HIGH), V_pnr = 1 − (1 − V_th)(1 − f_dip)/(1 − f_far). The second factor, 0.769/0.869 at μ = 0.56, alone turns 46.3 % into 52.4–52.5 %, and would turn no interference into an 11.5 % 'dip'. The counting estimate (methods, topic 2) gives nearly the same f_dip with and without interference. For the decoy bound: a single-photon pair cannot produce a two-photon response at zero delay when it gives a coincidence, so the veto does not change Y11. The lower PNR upper bound (0.041 against 0.100) is therefore a tighter estimate of the same quantity, not better interference; it does not depend on the reference mismatch.

**Literature.** For phase-randomized coherent inputs and ideal number resolution, the zero-delay chance of one photon at each port is at least half that for distinguishable inputs at the same delay, because averaging over the relative phase keeps the mean product of the port intensities at half or more of its distinguishable value while their sum is unchanged. This is the 50 % limit [C-001, C-002]. Values of 52–56 % are not an interference visibility.

**Alternatives.** Pile-up (reference mismatch) reproduces the numbers. In the counting estimate with a matched distinguishable reference, threshold and PNR visibilities are both 50 % to within 0.2 points at these intensities, so little genuine gain is expected from the veto.

**Standard practice.** A distinguishable-input control sets the baseline for a post-selected dip (P-7, P-17).

**Strongest reading.** Rejecting HIGH events gives a deeper, wider far-normalized curve (C-01) and, in the decoy analysis as applied, a tighter lower bound on V11 (E-02, without uncertainties). Neither shows that the interference itself is improved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d, Fig. 3b,c, Fig. 4, §3 p. 5; C-001; C-002
- **Would settle it:** PNR-selected visibility against distinguishable inputs at the same delay (crossed polarization), compared with the threshold analysis.
- **Summary:** The decoy bound tightens, but the deeper, wider measured dip arises from the reference delay; improved interference is not shown.

### D-03: Apparent increase in coherence

**Claim (verbatim).** "The temporal broadening of the HOM dip can be seen as an apparent increase in the coherence of the WCP inputs by selecting single-photon coincidence events without changing the spectral linewidth" (Conclusion, p. 13)

**Internal evidence.** The HOM width here is set by the 400 ps pulse duration, not by the 100 kHz linewidth. At ±550 ps the threshold curve is at its baseline while the PNR curve is at 0.91–0.94 of its ±3000 ps value: that residual is the veto, and it widens the half-depth crossing. Referenced to the outer scan points instead, the widths are about 353 and 384 ps.

**Literature.** No source was found or cited for post-selection lengthening the coherence of the inputs.

**Alternatives.** Delay dependence of electrical pile-up: consistent with Fig. 2d, including the slow return between 550 and 3000 ps.

**Standard practice.** Dividing by a distinguishable-input reference would test it (P-17).

**Strongest reading.** The measured half-depth width of the far-normalized PNR curve is larger; that is not a change of coherence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d, §2 p. 3 (400 ps pulses)
- **Would settle it:** The distinguishable-input scan of D-01, and the width of the PNR curve after dividing by it.
- **Summary:** The extra width lies where the threshold dip has ended and follows the HIGH-veto rate, not optical coherence.

### D-04: Tolerance to timing mismatch

**Claim (verbatim).** "The increase in temporal width of the HOM interference plot points to an apparent increase in coherence without changing the laser source and an increased tolerance to temporal mismatch between the input WCPs." (§3, p. 5)

**Internal evidence.** The argument is from the width of the far-normalized curve, which D-03 traces to the veto. The paper's own model for key generation gives a much smaller change, a positive-rate window of 232.5 against 216.2 ps (Fig. 5a), which is a separate modelled quantity.

**Literature.** Not a literature question.

**Alternatives.** Same as D-03.

**Standard practice.** Tolerance to mismatch is shown by a figure of merit that matters to the protocol (error rate, key rate), not by dip width alone.

**Strongest reading.** Any gain in tolerance rests on the Section 4 model, not on the measured width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d; Fig. 5a
- **Would settle it:** Single-photon-pair error or visibility against delay, from a distinguishable-referenced or decoy analysis with uncertainties.
- **Summary:** A wider normalized dip from a veto baseline does not show that interference survives larger delays.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
