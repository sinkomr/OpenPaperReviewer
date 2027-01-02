# Group F

### F-01: Insertion loss 16.8 dB

**Check.** Fig. 6(a) reads about −17 dB at 5.49 GHz relative to the through line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 6(a).

### F-02: Resonator loss tangents on the same dielectric

**Check.** Fig. 14 supports the values. App. K says the resonators are from an earlier fabrication run and a separate cooldown, so 'the same SiNx' is the same recipe, not the same film. The TWPA's effective value, 1.38e-3, is 19–28 % higher, and more if the SiNx participation of the line is below one; this is not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV D, App. K
- **Would settle it:** Resonators co-fabricated with the amplifier, and the simulated SiNx participation of the line.
- **Summary:** Same process but not the same film; the TWPA value, 19–28 % higher, is unexplained.

### F-03: Saturation more gradual than the standard model

**Check.** β = 0.71 from Fig. 6(b). The fit is a lumped law applied to a line whose power falls by 17 dB; a calculation in this review with a local β = 1 law integrated along such a line gives an apparent β of about 1.5 (A0 fixed, input −131 to −81 dBm), so the distribution does not produce the low value and the local exponent would be lower still. [46] reports power dependence slower than the uniform-TLS model in resonators [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011
- **Summary:** Direction holds; β is an effective whole-line value, not a material constant.

### F-04: Pump heating of TLS

**Claim (verbatim).** "The reduced loss and the increased critical power are both consistent with a pump-induced rise of the TLS temperature T"

**Internal evidence.** Fig. 6(b) shows both effects. No temperature is estimated: from tanh(ħω/2kBT), a 7.5 % loss reduction needs T ≈ 80 mK (this review). The paper says temperature dependence was not measured.

**Literature.** [47] reports chip heating in a kinetic-inductance TWPA under a strong pump [C-012]. An off-resonant pump can also saturate a TLS bath directly [C-010].

**Alternatives.** Direct off-resonant (or, with the pump at about 2ωq, two-photon) saturation of TLSs is not discussed or excluded.

**Standard practice.** A temperature sweep of the unpumped loss, or a chip thermometer, separates the two (P-7).

**Strongest reading.** The pump reduces small-signal loss and raises the saturation power; heating is one candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV D; C-010, C-012
- **Would settle it:** Loss against stage temperature with the pump off, compared with the pumped data.
- **Summary:** Consistency is asserted without a temperature estimate, and direct off-resonant saturation is not considered.

### F-05: TLS dielectric loss is the primary limitation

**Claim (verbatim).** "Our analysis identifies two-level-system-dominated dielectric loss as the primary limitation to the performance of our device."

**Internal evidence.** Fig. 6(b): 15.3 of 16.8 dB recovers with signal power, and loss is still falling. Fig. 14: resonators with the same dielectric recipe show low-power loss of 1.1e-3 that saturates. The TLS parameters also predict the gain expansion (G-03).

**Literature.** The resonator value is at the level [38] reports for nitrogen-rich films [C-005].

**Alternatives.** Conductor or quasiparticle loss would not saturate this way at 10 mK; reflections cannot give 17 dB given the 4 K mismatch data. Interface TLS rather than SiNx bulk is not excluded and would not change the claim as worded.

**Standard practice.** Power dependence plus witness resonators (P-19). A lower-loss dielectric control is the missing direct test.

**Strongest reading.** As written. A distributed-loss estimate in this review puts the added noise at 1.3 photons with this loss against about 0.5 for a lossless line at this gain. Power-handling compression is a separate, unstudied limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Most of the loss saturates with signal power, and a loss-limited model accounts for the measured noise.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
