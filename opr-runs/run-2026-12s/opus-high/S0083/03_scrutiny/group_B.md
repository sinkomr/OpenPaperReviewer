# Group B: Zero-bias transients and bandwidth

### B-01: Lifetimes of 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag)

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag." (Results, p. 4)

**Internal evidence.** Fig. 1b shows one normalized trace per material with clearly different decays. Read from the 600 dpi crop, the MoSe2/Ag trace falls to 1/e of its peak at ≈ 14 ± 2 ps, consistent with 14.2 ps. The MoS2/Au trace reaches 1/e at ≈ 60 ± 5 ps after the peak but sits on a level of ≈ 0.15 that is also present before t = 0, so an exponential plus offset of ≈ 48 ps is plausible. The same MoS2/Au edge gives 44.6 ps (mean) and 38–50 ps point to point in Fig. 2c, so the scatter between measurements is about ±10 %. No uncertainty is quoted, the deconvolution kernel is not stated, and the number of devices is not given (P-3, P-4, P-9, P-20).

**Literature.** Not applicable (a measured value).

**Alternatives.** The values could shift with the fit model (offset or not, bi- vs single-exponential) and the deconvolution kernel; this would move them by of order 10 %, not change their order of magnitude.

**Standard practice.** A lifetime with a fit uncertainty, the fit range and model, and the instrument response used. These are missing but the claim is a value read from the paper's own fit, and the traces visibly support decays of tens of ps and ~14 ps. The missing uncertainty is a caveat, not a reason to doubt the values' scale.

**Strongest reading.** Single-device decays of ≈ 45–50 ps (MoS2/Au) and ≈ 14 ps (MoSe2/Ag), uncertainty about ±10 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1b shows decays consistent with ~48 ps and ~14 ps; uncertainty and deconvolution kernel are not given.

### B-02: 3-dB bandwidths of 4.4 and 7.5 GHz

**Claim (verbatim).** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)." (Results, p. 4)

**Internal evidence.** In Fig. 1c the reference line that defines the bandwidths is drawn at a normalized current of 0.50 ± 0.02 (read at 600 dpi; the line lies 87 px below "1" on a 286 px decade, 10^(−87/286) = 0.497). A 3 dB drop is a factor 10^(−3/10) = 0.50 in power, which for a current spectrum is a factor 10^(−3/20) = 0.708 in amplitude. The line at 0.50 of the current is 20·log10(0.50) = −6.0 dB. At 0.71 the curves read ≈ 3.0 ± 0.2 GHz (MoS2/Au) and ≈ 5.1 ± 0.4 GHz (MoSe2/Ag). So the numbers quoted are half-amplitude (−6 dB) frequencies, and the 3-dB bandwidths in the usual sense are ≈ 30 % lower. The FFT window, zero padding and the background subtracted are not stated (P-9, P-11); the low-frequency normalization depends on them, because both traces still carry 0.1–0.15 of their peak at the end of the 150 ps window (Fig. 1b). "Intrinsic" depends on A-04.

**Literature.** The half-power definition is the standard detector bandwidth (P-25; benchmark C-018, unverified). The point is a matter of the decibel definition, checkable without a source.

**Alternatives.** If Fig. 1c plotted power (|I|²), 0.5 would be the 3-dB point; the axis is labelled "Current (a.u.)", and the curves are the FFT of current traces (caption). Under the "optical 3-dB" convention used for some optical links, half of the detected current is quoted; the paper does not state that convention, and for photodetectors the half-power electrical point is the usual one. Re-read in Phase 7 at 600 dpi: the line is at 0.50, and the curves cross 0.71 at ≈ 3.1 and ≈ 5.0 GHz.

**Standard practice.** Half-power point of |I(f)|² with the window and background stated, and the result shown to be insensitive to the window (P-25, P-11).

**Strongest reading.** Half-amplitude frequencies of 4.4 and 7.5 GHz; 3-dB (half-power) bandwidths of ≈ 3.0 and ≈ 5.1 GHz, i.e. multi-GHz response at zero bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01
- **Basis:** paper: Fig. 1c (reference line at 0.50 of the current spectrum); Fig. 1b; C-018
- **Would settle it:** The spectra replotted as |I(f)|² (or in dB with 20·log10 of current), with the window and background stated.
- **Summary:** The bandwidths are read at half amplitude (−6 dB); at the half-power point the spectra give about 3.0 and 5.1 GHz.

### B-03: Lifetimes "translating to" the bandwidths

**Claim (verbatim).** "The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively." (Abstract, sentence 3)

**Internal evidence.** For a single-exponential response the current spectrum is |I(f)| = 1/√(1 + (2πfτ)²), so f3dB = 1/(2πτ): 1/(2π × 48.5 ps) = 3.28 GHz and 1/(2π × 14.2 ps) = 11.2 GHz; the half-amplitude points are √3/(2πτ) = 5.7 and 19.4 GHz. For MoS2/Au the measured half-power point (≈ 3.0 GHz, B-02) agrees with 1/(2πτ). For MoSe2/Ag it does not: ≈ 5.1 GHz measured against 11.2 GHz expected. The bandwidth ratio (7.5/4.4 = 1.7, or 5.1/3.0 = 1.7) is half the lifetime ratio (48.5/14.2 = 3.4). The MoSe2 spectrum has a shoulder at ≈ 0.4 from 8 to 20 GHz (Fig. 1c), and its trace a tail of 0.1–0.2 out to ≈ 90 ps plus a bump at 110–140 ps (Fig. 1b); the bandwidth is set by these slower parts, not by the 14.2 ps decay.

**Literature.** Not needed: the conversion is arithmetic.

**Alternatives.** A finite rise time also lowers the bandwidth; the rise (≈ 10 ps, A-03) is the same for both materials and cannot account for a factor of two in MoSe2 only.

**Standard practice.** State the bandwidth from the full waveform, and do not equate it with a lifetime unless the response is single-pole (P-17).

**Strongest reading.** Both devices have multi-GHz bandwidths; for MoS2/Au the bandwidth is consistent with its decay time; for MoSe2/Ag the bandwidth is limited by slower components, not by the 14.2 ps lifetime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01, B-02
- **Basis:** paper: Fig. 1b; Fig. 1c; Abstract
- **Would settle it:** A fit of the full MoSe2 waveform (all components) and the bandwidth computed from it.
- **Summary:** MoS2's bandwidth matches 1/(2πτ); MoSe2's is half that expected from 14.2 ps and is set by slower tails.

### B-04: Cold diffusion would need hundreds of ps over microns

**Check.** With D = μkBT/q, μ = 100 cm² V⁻¹ s⁻¹ gives D = 100 × 0.0259 V = 2.6 cm² s⁻¹, and the diffusion time over L = 1 µm is L²/(2D) = (10⁻⁴ cm)²/(5.2 cm² s⁻¹) ≈ 1.9 ns (19 ns at 10 cm² V⁻¹ s⁻¹). The statement is conservative: cold diffusion over a micron takes nanoseconds, longer than "hundreds of picoseconds". Its use in B-05 is a separate question.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** D = μkT/q gives ≈ 2 ns for 1 µm at 100 cm²/Vs; the statement is a conservative lower bound.

### B-05: A multi-GHz zero-bias response demonstrates hot-carrier transport

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport" (Results, p. 4–5)

**Internal evidence.** The argument is: cold diffusion over microns is slow (B-04), the response is fast, so carriers are hot. The premise that extraction occurs over micron distances is not shown. The photocurrent falls from 225 to 35 pA between +1 and +3 µm (Fig. 2d), so it is generated within about the laser spot of the edge, where the relevant distance can be the depletion width or the spot overlap with the edge, not the channel length. Cold diffusion over 100 nm takes (10⁻⁵ cm)²/(5.2 cm² s⁻¹) ≈ 19 ps at 100 cm² V⁻¹ s⁻¹; over 50 nm, ≈ 5 ps.

**Literature.** Wang et al. (C-003) report "intrinsic response times as short as 3 ps" in monolayer MoS2 photodetectors and attribute them to fast recombination and defect capture of carriers that move "less than ∼10 nm in 5 ps", i.e. a GHz–THz response without hot-carrier transport. Massicotte et al. (C-004) report 5.5 ps responses in graphene/WSe2/graphene from out-of-plane drift. [14] could not be found (C-012).

**Alternatives.** (a) Response time set by the recombination or trapping lifetime of carriers generated near the edge (as in C-003); (b) cold diffusion or drift over the sub-100 nm distances that matter at an edge; (c) a photothermoelectric current following lattice or thermalized-carrier temperature, which needs no non-equilibrium carriers; (d) device RC (A-04). None is excluded.

**Standard practice.** Excluding alternatives by measurement (P-8): channel-length or spot-distance dependence with a known spot size, fluence dependence (P-24), temperature dependence.

**Strongest reading.** The zero-bias response is fast (tens of ps), far faster than cold diffusion across microns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01, B-02, B-04
- **Basis:** paper: Fig. 2d; Results p. 4–5; C-003; C-004
- **Would settle it:** Response time vs a controlled extraction distance (e.g. spot-to-edge distance with a measured spot, or channel length) together with fluence dependence.
- **Summary:** A fast response is also produced by recombination-limited or short-distance cold transport, as prior TMDC work shows.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
