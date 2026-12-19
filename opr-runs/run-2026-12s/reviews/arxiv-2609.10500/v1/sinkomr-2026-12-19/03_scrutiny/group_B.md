# Group B: Time-domain waveforms, lifetimes and bandwidths

### B-01: Waveform shape

**Check.** Fig. 1b shows a rapid rise to a peak at t ≈ 0 and a decay for both devices; the MoS2/Au trace has a pedestal (≈0.12–0.15 at 150 ps) and the MoSe2/Ag trace is noisy after ≈25 ps. "Ultrafast" is relative: the 10–90 % rise is ≈10 ps (±3 ps). Taken as a description of the traces the claim is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1b shows a rise and a decay for both devices, with a pedestal and noise.

### B-02: Lifetimes 48.5 ps and 14.2 ps

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag." (p. 4)

**Internal evidence.** The values are written on Fig. 1b. Checking against the traces, with a baseline: MoS2/Au, fall from ≈0.68 above baseline at 5 ps to ≈0.10 at 100 ps gives ≈50 ps (reading ±5 ps); MoSe2/Ag, ≈0.92 above baseline at 0 ps to ≈0.17 at 20 ps gives ≈12 ps (±3 ps). Both agree with the labels within the reading uncertainty. No uncertainty is given on either number, no fit window or baseline treatment is stated, and the "deconvolution" is undescribed, so the values are decay constants of the sampled waveform, not shown to be deconvolved. Fig. 2c and Fig. 3 give 44.6 ps and ≈20–40 ps for a MoS2/Au device (see C-01, C-05); whether these are the same device as Fig. 1 is not said.

**Literature.** None needed for the value.

**Alternatives.** The decay constants may include readout and circuit time constants (A-01).

**Standard practice.** An uncertainty from the fit and from repeat devices (P-3, P-20); this is a caveat, not a reason to lower the verdict of the quantity as a decay constant.

**Strongest reading.** The sampled waveform of the MoS2/Au device decays with a time constant ≈48 ps (±5 ps by reading) and that of the MoSe2/Ag device ≈14 ps (±3 ps).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the decay constants are consistent with the traces; whether they are intrinsic is judged in A-01.

### B-03: "Intrinsic" 3-dB bandwidths 4.4 and 7.5 GHz

**Claim (verbatim).** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)." (p. 4)

**Internal evidence.** The guide line in Fig. 1c is at 0.5 of the low-frequency amplitude, where the crossings read 4.4 and 7.5 GHz (±0.3 GHz). The paper does not define its convention. A photocurrent falling to 0.5 is the half-photocurrent ("optical 3-dB") convention used in some photodetector literature, but it is −6 dB in electrical amplitude terms, and the electrical −3 dB (I/I0 = 0.707) occurs at ≈3.3 GHz and ≈5 GHz (±0.5) on the same curves. Recomputation for a single-exponential decay: f(0.707) = 1/(2πτ) = 3.28 GHz (48.5 ps) and 11.2 GHz (14.2 ps); f(0.5) = √3/(2πτ) = 5.7 and 19.4 GHz. The reported bandwidth ratio is 1.7 against a lifetime ratio of 3.4; the product f·τ is 0.21 (MoS2) and 0.11 (MoSe2). So the MoSe2/Ag bandwidth sits a factor ≈2.6 below what its 14.2 ps decay allows under the 0.5 convention (and the 0.707 value of 11.2 GHz is also above 5 GHz), consistent with the measured spectrum being limited by the ≈10 ps rise, i.e. the readout or circuit, not the decay.

**Literature.** [15] (C-006) uses f = 0.55/τ for its bandwidth and treats RC and instrument bounds separately.

**Alternatives.** The FFT includes the instrument response, the rise and noise; the bandwidth of a pulse response is a device bandwidth only for a linear system, and linearity in pump power is not shown (P-26).

**Standard practice.** State the −3 dB definition, deconvolve the IRF and give uncertainty (P-3, P-24).

**Strongest reading.** The FFT amplitude of the measured waveforms falls to 0.5 at ≈4.4 GHz (MoS2/Au) and ≈7.5 GHz (MoSe2/Ag), and to 0.707 at ≈3.3 and ≈5 GHz. These are bandwidths of the measured waveforms, not shown to be intrinsic or to follow from the lifetimes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c, p. 4–5 (guide line at 0.5; rise ≈10 ps); C-006
- **Would settle it:** the −3 dB point (0.707) stated and the IRF-deconvolved spectrum, plus power dependence.
- **Summary:** the 4.4/7.5 GHz points are the half-amplitude crossings of the measured spectrum, inconsistent with the lifetimes, not shown intrinsic.

### B-04: Multi-GHz response "demonstrates" circumvention of drift limits by hot-carrier transport

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport [14]." (p. 4)

**Internal evidence.** The inference is from speed alone. Order of magnitude: with D = μkT/e, μ = 100 cm²/Vs gives D ≈ 2.6 cm²/s and a transit time L²/D of ≈1 ns for L = 0.5 µm and ≈15 ns for 2 µm; μ = 10 cm²/Vs is ten times longer. A 50 ps response is much faster than that, so it is not limited by cold-carrier drift or diffusion over micrometres. But speed does not say what governs the response: a photothermoelectric current has no carrier transit time, and a circuit R·C or a heated metal electrode gives a fast, position-independent decay as well. The paper gives no measurement of non-equilibrium carrier transport.

**Literature.** [14] could not be located (C-007). [7] (opened, C-003) reports a ≈3 ps response in metal–MoS2 detectors set by carrier recombination, not by hot-carrier transport, so a fast response does not need hot-carrier transport.

**Alternatives.** PTE; short carrier lifetime (recombination-limited, as in [7]); RC; metal heating. None excluded.

**Standard practice.** Excitation-energy dependence and a metal-only control (P-6, P-8, P-31).

**Strongest reading.** The zero-bias response decays in ≈50 ps, much faster than cold-carrier transit over micrometres would allow, so it is not limited by band-edge drift across the channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1; C-003
- **Would settle it:** a measurement separating thermal (PTE), recombination-limited and transport-limited response, such as excitation-energy and gate dependence.
- **Summary:** the speed excludes cold-carrier transit, but "governed by non-equilibrium hot-carrier transport" is not shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
