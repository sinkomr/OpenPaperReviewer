# Phase 3: Group D, time-resolved reconstruction

### D-01: transient reconstruction

**Claim (verbatim).** "Combined with time-resolved frequency-comb spectroscopy[3], the method reconstructs transient fields" (abstract)

**Internal evidence.** Fig. 3g–j show the standing wave building up and decaying; Fig. 3k tracks the drive envelope. The conclusion says the transients are repeatable ones: the reconstruction is stroboscopic.

**Literature.** The frequency-comb method is described in [C-002].

**Alternatives.** None that would produce a delay-dependent pattern following the drive.

**Standard practice.** Probe pulse width, comb spacing and repetition period should be given (P-6); they are not in the main text.

**Strongest reading.** As written, for repetitive microsecond-scale transients.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3g–k; C-002
- **Summary:** Repetitive envelopes are reconstructed in time and space.

### D-02: 130-ns response time

**Claim (verbatim).** "the method reconstructs transient fields with a 130-ns response time" (abstract)

**Internal evidence.** No measurement of a response time is shown. The only timing test, Fig. 3k, uses a drive with 10–90% edges of about 1.4 µs, about ten times the claimed response, sampled every 200 ns. Digitised, the measured edges do not lag the drive (half-height at 1.96 against 2.04 µs rising), so the data exclude a lag of many hundreds of ns but cannot resolve 130 ns. The dips in Fig. 2a are a few MHz wide, which would give times of order 100 ns, so the number is plausible; the paper gives no linewidth, formula or step response that yields it.

**Literature.** The cited [49] concerns a V[TCNE]x film on a superconducting resonator at 0.43 K (ring-down 170 ns, energy decay 85 ns) and says nothing about this sensor [C-003]. The method paper [C-002] shows, for a PIM–Walker system at 3.6 GHz, coupling build-up of roughly 0.13 µs at 4.8 dBm and 0.3 µs at −6.5 dBm (read from its Fig. 3F).

**Alternatives.** The response could be set by probe-pulse width, or by build-up of the pump-induced mode, both unreported.

**Standard practice.** Step response with a fast edge and a stated criterion (P-15, P-2).

**Strongest reading.** Edges of about 1.4 µs are followed without visible broadening; the response is faster than these edges, but 130 ns is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 3k; C-002, C-003
- **Would settle it:** Measure the step response with a drive edge much shorter than 100 ns at several amplitudes, with probe-pulse width stated.
- **Summary:** The number is neither measured here nor given by the cited source.

### D-03: linewidth sets the response time

**Claim (verbatim).** "whereas the magnon damping rate sets a 130-ns sensor response time" (p.4)

**Internal evidence.** No linewidth of this sphere is reported and no calculation connects one to 130 ns. (1/(2π × 130 ns) = 1.2 MHz would be the rate needed.)

**Literature.** [C-002] reports that PIM–Walker coupling forms through nonlinear dynamics whose duration shortens as drive power rises, with overshoot at high power. That is a different sample and frequency, but it indicates that a single linewidth does not set the response. [C-003] does not concern this system.

**Alternatives.** Drive-dependent formation of the pump-induced mode; probe-pulse duration; Walker-mode ring-down.

**Standard practice.** Show response time against amplitude and linewidth (P-15).

**Strongest reading.** Magnon damping is one contribution to the response time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4; C-002, C-003
- **Would settle it:** Response time measured against drive amplitude, compared with the fitted linewidths.
- **Summary:** Asserted only; prior work by this method shows drive-dependent formation times.

### D-04: trace follows drive

**Claim (verbatim).** "The measured field closely follows the drive waveform, validating the temporal fidelity of the reconstruction" (p.4)

**Internal evidence.** Fig. 3k: plateau and edges agree to about 0.1 in normalised amplitude, half-height times to 0.1 µs. Two differences are not discussed: the off level is 0.17 against 0.09, and on the rising edge the measurement leads the drive by up to about 0.2 µs, which a causal sensor cannot do, so the two time origins differ by at least that much.

**Literature.** Not needed.

**Alternatives.** Trigger or cable-delay offset; nonlinearity near threshold.

**Standard practice.** Common timing reference (P-15).

**Strongest reading.** As written at the microsecond scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3k
- **Summary:** Close at the microsecond scale; floor and lead limit finer statements.

### D-05: rise from the noise floor

**Claim (verbatim).** "evolving from a signal level consistent with the noise floor to the established standing-wave pattern and back after the drive is switched off" (p.4)

**Internal evidence.** Maps g and j are nearly black on a scale whose lowest colour is about 200 nT or less. Fig. 3k shows the off level at 0.17 of plateau, roughly 115–145 nT, consistent with the splitting threshold B0 (A-04) and far above a 58 pT/√Hz-type noise level for any reasonable integration bandwidth.

**Literature.** Not needed.

**Alternatives.** Residual drive leakage (drive trace 0.09).

**Standard practice.** Define the floor (P-3).

**Strongest reading.** The off state reads a constant minimum value set mainly by the method's threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: p.2, Fig. 3k
- **Would settle it:** State what value a drive-off pixel returns and why.
- **Summary:** The floor looks like the threshold, not measurement noise.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
