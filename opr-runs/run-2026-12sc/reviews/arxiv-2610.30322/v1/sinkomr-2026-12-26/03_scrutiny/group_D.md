# Group D: Amplifier performance and tuning

### D-01: About 20 MHz shift

**Check.** Pumped peaks at 4.3399 GHz (H = 0) and 4.3197 GHz (hybrid) differ by 20.2 MHz (Fig. 3f). Most of this is the position of the lower, magnon-like mode at that field (C-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two gain peaks are 20 MHz apart.

### D-02: 15 times the bandwidth

**Claim (verbatim).** "15 times larger than the bandwidth itself (1.2 MHz)" (p. 6)

**Internal evidence.** 20 / 1.2 = 16.7, not 15. The hatched regions traced from Fig. 3f are about 1.5 MHz (H = 0) and 1.9 MHz (hybrid) wide (± 0.2, line width included), against 1.2 and 1.6 MHz quoted; with these the ratio is 11 to 13. How B was extracted is not stated (P-6).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the bandwidth definition and extraction.

**Strongest reading.** The shift is more than ten times the bandwidth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 3f
- **Would settle it:** the extracted bandwidths and the rule used.
- **Summary:** The shift far exceeds the bandwidth, but the factor 15 does not follow from the quoted numbers.

### D-03: Gain–bandwidth products of 4.8 and 1.9 MHz

**Claim (verbatim).** "we calculate GBP = 4.8 MHz for the uncoupled resonator and GBP = 1.9 MHz for the coupled resonator" (p. 6)

**Internal evidence.** The arithmetic of (G − 1) × B checks: (10^0.70 − 1) × 1.2 = 4.8 MHz and (10^0.34 − 1) × 1.6 = 1.9 MHz. B is the width of the hatched region above the pump-off maximum, not a 3 dB bandwidth.

**Literature.** The product that stays constant in a resonant parametric amplifier is √G × (3 dB bandwidth), with G the power gain [C-001, C-002, C-003, C-004]. None of the sources opened uses (G − 1) × B. Of the four cited here, [1] was not reached, and [39] as opened mentions a gain–bandwidth compromise without this formula [C-009].

**Alternatives.** With √G and the paper's own B: 2.24 × 1.2 = 2.7 MHz and 1.48 × 1.6 = 2.4 MHz, a ratio of 1.1 instead of 2.5. With 3 dB widths traced from Fig. 3f (about 1.0 and 1.8 MHz, ± 0.2): 2.2 and 2.7 MHz. √G × bandwidth is a high-gain relation, and 3.4 dB (G = 2.2) is not high gain; with √(G − 1) instead the values are 2.4 and 1.7 MHz, a ratio of 1.4, still well below 2.5. The traced widths are those of the pumped output peak, a stand-in for a gain profile. The size of any reduction is therefore not fixed by these data, but most of the reported factor comes from the formula. The paper states its formula and cites four works for it; none of the three opened gives it.

**Standard practice.** √G × Δf(3 dB) from a gain profile against signal frequency (P-11).

**Strongest reading.** (G − 1) × B is smaller in the hybrid case. The gain–bandwidth product shows no clear reduction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3f; C-001; C-003
- **Would settle it:** gain profiles with stated 3 dB bandwidths and √G × Δf.
- **Summary:** The formula differs from the standard one; with √G times bandwidth the two cases are about equal.

### D-04: Reduction because pump efficiency is halved

**Claim (verbatim).** "This reduction is likely due to the hybridization of the superconducting nanowire resonator mode with the magnon mode, where the pump efficiency to the nanowire resonator is reduced in half." (p. 6)

**Internal evidence.** Asserted. "Half" assumes a 50:50 mode. The pumped lower mode has a photon weight of about 0.16 to 0.23 (C-01), and the reduction it explains largely disappears with √G × bandwidth (D-03). With the pump power unchanged, lower pump efficiency would also not by itself lower the gain–bandwidth product, which is set by the linewidth [C-001].

**Literature.** As D-03.

**Alternatives.** Added magnon loss, a different external coupling, or a pump detuning and power that were not optimized for this mode.

**Standard practice.** Optimize pump frequency and power in each configuration before comparing; model the two-mode system (P-11, P-13).

**Strongest reading.** At the same generator power the hybrid mode shows less peak gain (3.4 against 7 dB). The explanation is hedged ("likely"), and the Conclusions attribute the lower gain to "the additional magnonic contribution and associated dissipation" without relying on halved pump efficiency, so removing the sentence leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01, D-03
- **Basis:** paper: p. 6, Fig. 3; C-001
- **Would settle it:** gain optimized over pump frequency and power at several detunings, compared with a coupled-mode model.
- **Summary:** The explanation assumes equal hybridization and a reduced product, neither of which the data show.

### D-05: Magnetic tuning of the amplification position

**Claim (verbatim).** "Thus, magnon–photon coupling provides a route to magnetically tune the spectral position of kinetic-inductance parametric amplification." (Abstract)

**Internal evidence.** Gain is shown at two settings: the bare resonator at H = 0 and the lower hybrid mode at −1.3021 kOe. No third field and no hybrid-mode gain against field is shown. The upper hybrid mode showed no clear gain (Fig. 3c).

**Literature.** Two-mode KIPAs have been demonstrated with resonator pairs [C-002, C-007]; they do not show magnetic tuning.

**Alternatives.** Not applicable.

**Standard practice.** Optimized gain at a series of fields across the anticrossing (P-7).

**Strongest reading.** Bringing the magnon near the resonator gives a second frequency, 20 MHz lower, at which smaller gain (3.4 dB) is observed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** gain and frequency at five or more fields.
- **Summary:** Gain is shown at one hybrid setting plus the bare resonator, not as a tuned series.

### D-06: Continuous reconfiguration

**Claim (verbatim).** "the operating frequency of the parametric amplification process can be continuously reconfigured without altering the device geometry" (Conclusions)

**Internal evidence.** Only two fields have gain data. The mode that shows gain becomes more magnon-like as it moves away from the resonator, so gain need not persist over the range; the upper mode showed none at the setting tried.

**Literature.** None cited.

**Alternatives.** Gain may exist only over part of the branch.

**Standard practice.** A field series (P-7).

**Strongest reading.** The hybrid-mode frequencies vary continuously with field (Fig. 1b); gain is shown at discrete points only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3f
- **Would settle it:** gain measured at intermediate fields.
- **Summary:** No measurement shows gain tuned continuously.

### D-07: True power amplification

**Claim (verbatim).** "The shaded areas show the regime where the power output of the pumped resonator is higher than the maximal power output level of the unpumped resonator mode, i.e. the regime with a true power amplification." (p. 6)

**Internal evidence.** The first half is shown (Fig. 3f). "True power amplification" needs output above the input or through level. No input power at the device, line loss or bypass measurement is given; the unpumped resonance itself transmits at −15 dB or less on the VNA scales (Figs. 2i, 3a), including unknown cable loss.

**Literature.** The benchmark KIPA reports about 7 dB of insertion loss in transmission [C-001], so a resonant device can lose signal off the gain condition; here no such figure is given.

**Alternatives.** The device may still attenuate overall while pumped. The sentence's "i.e." can be read as defining the term by the pump-off maximum; the shaded region then stands, but the Conclusions call the nanowire "an effective kinetic-inductance-based parametric amplifier", which needs the qualification "relative to the pump-off output".

**Standard practice.** Calibrated through level (P-3, P-10).

**Strongest reading.** In the shaded region the output exceeds the best pump-off output of the same resonance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i, Fig. 3a, Fig. 3f
- **Would settle it:** pumped output against a calibrated bypass or input power at the chip.
- **Summary:** Exceeding the pump-off peak does not show net amplification of the input.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: D-07 added; D-06 headline set to no (it is in the conclusions only, not the abstract)
