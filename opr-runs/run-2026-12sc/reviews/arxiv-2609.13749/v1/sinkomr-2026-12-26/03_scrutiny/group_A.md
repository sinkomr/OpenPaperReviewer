# Group A: Device, principle and calibration

### A-01: the interferometer is implemented

**Claim (verbatim).** "Here, we implement a non-linear quantum interferometer that uses a microwave cavity and a magnetic field resilient anharmonic superconducting quantum circuit made of granular aluminum." (Abstract, p. 1)

**Internal evidence.** Fig. 1a and Figs. 6 and 8 give the circuit. Fig. 2a,b show the Ramsey phase oscillating with the phase of the weak tone, and Fig. 2d the output field rotating in the I-Q plane. The circuit frequency moves with cavity photon number (Fig. 1b), which needs an anharmonic element. Operation at 100 mT is shown in Fig. 5a.

**Literature.** Ref. [24] reports the same kind of grAl circuit with a self-Kerr near 200-250 kHz and time-domain oscillations up to 0.7 T in-plane [C-002].

**Alternatives.** The Fig. 2d rotation arises from linear addition of the two tones alone, so it does not by itself show a non-linear process. The non-linearity enters protocol B through the photon-number shift of the circuit.

**Standard practice.** P-14: the sentence says what was built, and the figures show it. 'Quantum' refers to the circuit readout; the interfering fields are coherent tones and no non-classical state is shown.

**Strongest reading.** The claim as written, with field resilience shown here to 100 mT only (see G-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2, 5; C-002
- **Summary:** A cavity plus grAl circuit reads out the phase-dependent interference of two tones.

### A-02: linear AC-Stark shift at low photon number

**Check.** Fig. 1b shows a monotonic shift that grows roughly in proportion to n_a (about 10 MHz at 1e4 and 100 MHz at 1e5, read from the plot). The logarithmic n_a axis hides linearity by eye, but the two readings agree with a linear law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** A smooth downward shift follows the expected dispersive form.

### A-03: value of the cross-Kerr parameter

**Claim (verbatim).** "Kaq being the cross-Kerr parameter stemming from the self-Kerr Kq of our circuit, estimated to 200±50 kHz from measurement of the Rabi oscillations[24]." (Sec. III, p. 4, after Eq. (1))

**Internal evidence.** The sentences that follow (p. 4) compare the self-Kerr K_q with the estimate K0 ≈ 250 kHz, so 200 kHz is meant as K_q. The sentence can also be read as giving K_aq = 200 kHz, and no K_aq value is stated anywhere. Eq. (1) uses K_aq as the shift per cavity photon. Fig. 1b gives a shift of about 100 MHz at n_a = 1e5 (f_q read 5.875 and 5.77 GHz, ±5 MHz each), so about 1.0 kHz per photon, two hundred times smaller. With 200 kHz, n_a = 1e5 would move the circuit by 20 GHz.

**Literature.** Ref. [24] reports 200 kHz (fit) to 250 kHz as the self-Kerr of the circuit, and defines the cross-Kerr as χ = −2K g²/Δ² with g near 16 MHz [C-002]. With K = 250 kHz and Δ = 6.193 − 5.87 = 0.32 GHz this gives 2×250 kHz×(16/323)² = 1.2 kHz, matching Fig. 1b.

**Alternatives.** Read as a value of K_aq, it would be wrong by a factor of about 200; the context on p. 4 favours the self-Kerr reading.

**Standard practice.** P-27 and P-17: the shift per photon should be quoted from the measured slope. It sets how much interference signal the circuit can give.

**Strongest reading.** The self-Kerr of the circuit is about 200-250 kHz; the cross-Kerr per cavity photon is of order 1 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-002
- **Would settle it:** State the self-Kerr and the cross-Kerr separately, with the cross-Kerr fitted from Fig. 1b.
- **Summary:** 200 kHz holds as the self-Kerr, not as the cross-Kerr per cavity photon, which is about 1 kHz and is not stated.

### A-04: self-Kerr against the grAl estimate

**Check.** Ref. [24] gives the same estimate and finds 250 kHz from spectroscopy and 200 kHz from the Rabi fit [C-002]. The formula's inputs other than a are not listed here, and only the abstract of Ref. [25] was read [C-007], so only the agreement with the circuit's own data is checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The estimate matches the value measured on this kind of circuit in Ref. [24].

### A-05: photon number held in the circuit

**Claim (verbatim).** "Both timing and amplitude parameters were optimized for this measurement, and the circuit photon number, nq remains fixed at nq = 3 × 104 photon." (App. C, p. 11; App. C (G), p. 16)

**Internal evidence.** With a self-Kerr of 200 kHz per quantum (p. 4), 3e4 quanta imply a shift of order 6 GHz, the circuit frequency itself. The fringes of Fig. 15 would not sit near 5.83 GHz. No derivation of n_q is given.

**Literature.** Ref. [24] models this circuit with a Hilbert space of 120 quanta and finds populations up to about 60 [C-002].

**Alternatives.** n_q may be a drive-line photon estimate from Eq. (14) applied to the circuit port, which would not be an occupation of the circuit.

**Standard practice.** P-15: a value far outside what the stated non-linearity allows should be explained.

**Strongest reading.** The drive on the circuit was held fixed; the quoted occupation is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (self-Kerr 200 kHz), p. 11; C-002
- **Would settle it:** State how n_q was obtained and whether it is instead the drive-line or cavity photon number.
- **Summary:** 3e4 quanta at 200 kHz each would shift the circuit by about its own frequency.

### A-06: Ramsey timing

**Check.** p. 11 gives t_Ramsey = 150 ns and calls 25 ns 't_pulse'; p. 16 gives 250 ns and 30 ns. The values of the Fig. 1 caption hold for the main-text default only, and no figure-by-figure list is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 11, 16
- **Would settle it:** A table of pulse timings per figure.
- **Summary:** Appendix C gives 250 ns and 30 ns for some measurements, without saying which data use which.

### A-07: photon-number estimate

**Claim (verbatim).** "the photon number is estimated using the previously established formula : (W ) n0i = 8πPin κp ωRF κ2a" (App. A (D), p. 14, Eq. (14); ħ omitted by text extraction)

**Internal evidence.** Eq. (14) is n = 8πPκ_p/(ħω κ²), and κ, κ_p are listed as 2π × 5.2 MHz and 2π × 1.32 MHz (Eqs. 12-13). For rates in angular units the usual two-port result is n = 4κ_p P/(ħω κ²), smaller by 2π. Eqs. (5)-(6) place a 2π inside the drive term, which would be right only for κ_p in Hz. Fixed attenuation is 69 dB on p. 9 and 93 dB on pp. 10 and 19; the difference is close to the 23 dB coupler of p. 12 but is not explained. No uncertainty is given.

**Literature.** The standard practice in circuit QED is to fix photon number from the ac-Stark shift per photon [C-011].

**Alternatives.** The size of any error depends on whether angular or ordinary frequencies were inserted, which the paper does not say. The text's cross-check, that the circuit-free threshold of about 10 photons matches the amplifier specification (p. 18), is too coarse to test a factor of this size.

**Standard practice.** P-26 and P-4: all thresholds and the power sensitivity scale linearly with this calibration. An in-situ check is available from Fig. 1b and was not reported.

**Strongest reading.** n_w values are relative settings of the attenuator with an absolute scale that is uncertain by at least the unexplained factor, possibly 2π.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 9, 10, 12-14, 19; C-011
- **Would settle it:** Calibrate n_a and n_w from the measured ac-Stark shift with the fitted cross-Kerr, and give the uncertainty.
- **Summary:** The formula has an unexplained 2π and no in-situ check of photon number is shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-07
- Registry changes made in this phase: none
