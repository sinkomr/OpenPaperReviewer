# Group B: Time-domain observations

### B-01: Lifetimes 48.5 ps and 14.2 ps

**Claim (verbatim).** "The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag" (Abstract; Fig. 1b)

**Internal evidence.** Fig. 1b shows the two waveforms normalized to peak with the lifetimes printed. No uncertainty, fit window, baseline treatment or deconvolution kernel is given. Values read from the crop (±0.03): MoS2/Au 0.55, 0.30, 0.15 at 50, 100, 150 ps; a single exponential from t = 0 would give 1/e times of ≈70–85 ps, so 48.5 ps requires the baseline/offset (≈0.1–0.15 visible at t < 0) or a deconvolution to be included in the fit. Fig. 2c uses 44.6 ps for a MoS2/Au device (it is not stated if the same one). The MoSe2/Ag trace is noisy: its tail oscillates between 0.1 and 0.2 and dips to 0 near 100 ps, so 14.2 ps is a fit of a few points at the beginning. One device per material is shown; repeatability is not given.

**Literature.** None needed.

**Alternatives.** Not an interpretation.

**Standard practice.** Report the fit model, window, uncertainty and number of devices (P-2, P-16).

**Strongest reading.** The recorded waveforms decay with fitted time constants of order 14 and 45–50 ps for one device each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 2c inset
- **Would settle it:** the fit model and uncertainties, and repeats on several devices.
- **Summary:** Decay constants are of the right order, but no uncertainty, fit or repeats; 48.5 ps is not reproducible by eye.

### B-02: 3-dB bandwidths

**Claim (verbatim).** "translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively" (Abstract; p. 4; Fig. 1c)

**Internal evidence.** Fig. 1c plots the FFT amplitude of the waveforms of Fig. 1b; the dotted horizontal line, at 0.50 ± 0.02, is crossed at 4.4 and 7.5 GHz. Three consistency checks. (1) A 3-dB drop of an amplitude (electrical convention) is 0.707, not 0.5; at 0.707 the curves cross at ≈3 and ≈5 GHz (read, ±0.5 GHz). 0.5 is the optical −3 dB convention for a photocurrent; the paper does not say which. (2) For a single exponential with time constant τ, |H(f)| = 1/sqrt(1 + (2πfτ)²), so the f at 0.707 is 1/(2πτ) = 3.3 GHz (τ = 48.5 ps) and 11.2 GHz (14.2 ps); at 0.5 it is √3/(2πτ) = 5.7 and 19.4 GHz. The paper's 4.4 GHz is close to this for MoS2, but 7.5 GHz is a factor 1.5–2.6 below the value for 14.2 ps. (3) The bandwidth ratio is 7.5/4.4 = 1.7 while the lifetime ratio is 48.5/14.2 = 3.4; "translating to" does not hold. Likely contributors, not tested here, are the finite rise time and the noisy 0.1–0.2 tail of the MoSe2 waveform in Fig. 1b. So the bandwidths are those of the whole recorded waveform (rise, noise and any line response), not of the stated lifetimes. The FFT also does not include the pump pulse/response deconvolution.

**Literature.** None cited. Bandwidth = FT of the impulse response is standard; the device bandwidth is that of the device only if the sampler response is divided out, see A-01.

**Alternatives.** Not an interpretation.

**Standard practice.** State the amplitude level, show the noise floor and the sampler response (P-7, P-13, P-21).

**Strongest reading.** The half-amplitude frequencies of the FFT of the two recorded waveforms are 4.4 and 7.5 GHz; they are not derived from the lifetimes and are not shown to be intrinsic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-01
- **Basis:** paper: Fig. 1b,c; recomputation above
- **Would settle it:** the FFT of the deconvolved impulse response with a stated amplitude level and noise floor.
- **Summary:** Numbers match the FFT of the plotted waveforms at a 0.5 level, but are not 3-dB in the electrical sense, not tied to the lifetimes, and not intrinsic.

### B-03: Clean single-exponential decay

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails" (p. 6; Fig. 2b)

**Internal evidence.** The MoS2/Au trace in Fig. 2b falls from 1 to ≈0.1 by ≈150 ps and then stays at ≈0.1–0.12 to 350 ps: a baseline of ≈10% of the peak, so not a pure single exponential. Fig. 2c shows, at 0 µm, a tail of ≈20 pA out to 400 ps. Fig. 3b shows a 1000 ps slow tail at ±0.3 V; at zero bias the tail amplitude is small. The statement is true to within that ≈10% residual.

**Literature.** None.

**Alternatives.** The residual may be a slow thermal or drift component; the paper itself fits a slow component for the biased devices.

**Standard practice.** Show a log-scale residual.

**Strongest reading.** At zero bias the decay is dominated by one fast exponential with a small (≈10%) slow baseline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** log-scale plot of the zero-bias trace with fit residuals.
- **Summary:** One fast exponential dominates but a ≈10% baseline remains.

### B-04: Absence of Schottky barrier decouples the pulse from drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift" (p. 6)

**Internal evidence.** "Absence of a Schottky barrier" is not demonstrated (A-02). The comparison device is WSe2/Au, a different material, with unstated thickness and fabrication; Fig. 2b shows it staying at 0.8–1.0 for 350 ps with no decay, not "nanosecond tails" demonstrated within the window. A difference between two materials with different contacts cannot be assigned to the contact type. Fig. 2a is a schematic, not data. The figure caption and text do not say what bias or position was used.

**Literature.** [10] is cited for tails indicative of trap-assisted recombination; its relevance to this device is not shown. [16] and [20] describe contact physics, [C-003] reports disorder and pinning at typical metal–semiconductor interfaces (its abstract does not discuss evaporation specifically).

**Alternatives.** Material-specific lifetime/trapping differences (WSe2 vs MoS2); different flake thickness; different built-in fields at the Ohmic device that are smaller but non-zero.

**Standard practice.** Compare the same material with Ohmic and Schottky contacts, with I–V.

**Strongest reading.** A WSe2/Au device shows a much slower zero-bias photocurrent than the MoS2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Fig. 2b; p. 6; C-003
- **Would settle it:** same-material devices with Ohmic and Schottky contacts and their I–V curves.
- **Summary:** Different materials compared; the absence of a barrier is not measured.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
