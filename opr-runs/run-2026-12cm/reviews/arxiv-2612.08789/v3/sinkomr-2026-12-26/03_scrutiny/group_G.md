# Group G: Electrical transport

### G-01: 15-fold conductance ratio

**Check.** Table S3 values give 15.1, and the bias-reversal sweeps (Fig. S10) keep the order. The claim concerns these two contact pairs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** 0.5575/0.0368 = 15.1 for these two devices.

### G-02: Conductance uncertainties

**Claim (verbatim).** "Linear fits to the current–voltage characteristics yield two-terminal conductances of 0.556 ± 0.003 and 0.037 ± 0.003 nS for the tricorn and star, respectively" (Results p.11; Fig. 8c; Table S3)

**Internal evidence.** 0.55753 rounds to 0.558, not 0.556, and the SI uncertainties are about 9 and 14 times smaller than those in the main text.

**Literature.** Not applicable.

**Alternatives.** Different fits or typographical error.

**Standard practice.** One value per quantity (P-6).

**Strongest reading.** About 0.56 and 0.037 nS.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; SI S7.2
- **Would settle it:** Make the main text, Fig. 8 and Table S3 agree.
- **Summary:** The SI gives 0.55753±0.00035 and 0.03684±0.00021 nS.

### G-03: V restricts transport

**Claim (verbatim).** "This has a direct impact on electrical transport properties with a reduction in conductance" (Abstract; Discussion p.11-12; Conclusions p.14)

**Internal evidence.** One tricorn (G41) and one star (H43), one contact pair each, two-terminal. No triangle or MoS2 device. Only the electrode separation is said to match; overlap widths and current paths differ (Fig. 8a,b). The paper says the ratio is not an intrinsic conductivity ratio.

**Literature.** V effects on MoS2 transport depend on concentration (refs 3, 5).

**Alternatives.** Contact resistance, particles in the channel, cracks, thickness, adsorbates.

**Standard practice.** Device statistics (P-12).

**Strongest reading.** The measured star device conducts 15 times less than the measured tricorn device; attribution to V is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; SI S7
- **Would settle it:** Several devices per morphology, including triangles and a V-free CVD control, with transfer-length or four-probe measurements.
- **Summary:** One device and one contact pair per morphology cannot separate composition from contacts, geometry or flake quality.

### G-04: Stronger acceptor-like gate response

**Claim (verbatim).** "despite an increasingly pronounced acceptor-like gate response" (Abstract; Results p.11; Conclusions p.14)

**Internal evidence.** The fits give -10.2% (tricorn) and -16.4% (star) over 0-5 V. Gate current (read from Fig. S9, ±3 pA) has a sweep-averaged part rising by about 30-55 pA, against source-drain currents of 56 and 3.7 pA. Comparing forward and backward branches suggests that only about 1% of it reaches the measured Isd, too little to remove the tricorn slope (5.7 pA). The star's change is 0.6 pA: a 0.5% share of a 50 pA leakage rise is 0.25 pA, enough to cancel the difference between 16.4% and 10.2%. Quoted uncertainties (±0.3, ±0.4%) are fit errors. The SI says polarity is not established; the abstract and conclusions state a trend anyway.

**Literature.** V as an acceptor in MoS2 is established [C-002, C-007].

**Alternatives.** Leakage, charging and trapping; device-to-device variation.

**Standard practice.** IG plotted with the transfer curve and several devices are recommended [C-013] (P-12).

**Strongest reading.** Both recorded devices show source-drain current falling with positive gate voltage, consistent with acceptor-like behaviour. That the response grows with V content is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8d, S8, S9; Table S3
- **Would settle it:** Several devices per type, slow or pulsed gate steps with settled currents, both terminals monitored, and gate leakage subtracted.
- **Summary:** Both devices show a negative slope, but one device each and large gate currents cannot support a trend with V.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
