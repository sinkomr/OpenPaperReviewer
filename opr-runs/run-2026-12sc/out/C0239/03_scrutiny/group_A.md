# Group A: Design and operating principle

### A-01: shorter arrays expected to add less noise

**Check.** [7] shows that internal loss puts a long TWPA's intrinsic noise slightly above the standard quantum limit [C-007]; it does not compare array lengths or use SNAILs. The expectation follows from loss scaling with length but is not tested in this paper, which never measures the two arrays' noise under the same conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** added noise of the 736 and 1632 devices measured at equal gain against the same reference plane.
- **Summary:** The cited work supports loss-induced noise, not a shorter-versus-longer SNAIL comparison.

### A-02: superior performance of the short array

**Check.** The only support is [26], listed as "TBD, 2026" with no title that can be opened as cited. No data here bear on squeezing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: reference [26], p. 15–16
- **Would settle it:** a citable source, or the data.
- **Summary:** The supporting reference is a placeholder.

### A-03: quantum-noise power over 4 GHz

**Claim (verbatim).** "The quantum noise at 6 GHz equals 10 pVrms / √Hz which over 4 GHz band yields rms-voltage noise of ∼ 1 µVrms , which corresponds to -107 dBm of power." (p. 3)

**Internal evidence.** 10 pV/√Hz × √(4×10⁹ Hz) = 0.63 µV, not 1 µV. Into 50 Ω that is 8×10⁻¹⁵ W = −111 dBm. The same follows from ½hf × 4 GHz = 7.9×10⁻¹⁵ W. The figure of −107 dBm corresponds to 1 µV and is 4 dB high.

**Literature.** Arithmetic; none needed.

**Alternatives.** A full hf per mode (signal plus idler) would give −108 dBm, but the stated 10 pV/√Hz is the ½hf density.

**Standard practice.** P-9.

**Strongest reading.** The input-referred vacuum noise over 4 GHz is about −111 dBm (−108 dBm with the idler contribution).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (the stated density and bandwidth)
- **Would settle it:** correcting the arithmetic.
- **Summary:** The stated inputs give 0.63 µV and −111 dBm.

### A-04: naive series configuration saturates the second stage

**Check.** With the corrected −111 dBm, 10 dB of gain with signal and idler noise gives about −98 to −101 dBm at the second stage, at the −100 dBm compression point reported for a 1632-SNAIL device at 20 dB gain [C-001] and inside the −110 to −95 dBm range of [29] [C-003]. The argument holds for devices like these; it is not universal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Summary:** The order of magnitude survives the arithmetic error in A-03.

### A-05: idler filtering and noise, after [32]

**Check.** [32] gives a loss-and-idler model in which a phase-preserving amplifier reaches the quantum limit only with a cold idler input [C-006]. It treats calibration and a pre-amplifier; it is not a measurement of two cascaded TWPAs, and the paper here does not compare filtered with unfiltered noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** noise of the cascade with the interstage filter replaced by a wideband one.
- **Summary:** The mechanism is in the source; the cascade-specific magnitude is not.

### A-06: L-TWPA half-pump outside the filter

**Check.** fpL/2 = 4.7 GHz lies below the 5–6 GHz passband and Fig. 1b shows about −20 dB there (±2 dB by eye). The idlers of the 5.25–5.65 GHz signals in the L-TWPA (3.75–4.15 GHz) are further out, about −20 to −30 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Filter curve and pump frequency agree with the statement.

### A-07: strong idlers completely filtered out

**Claim (verbatim).** "Similarly, strong idlers are completely filtered out, which prevents complication of the spectrum and avoids unwanted intermodulations in the system." (p. 4)

**Internal evidence.** The S-TWPA is a three-wave-mixing amplifier pumped at 11 GHz (Fig. 1). A signal at fs has its idler at 11 GHz − fs. For the measured band 5.25–5.65 GHz the idlers are at 5.35–5.75 GHz, inside the 5–6 GHz interstage filter, where Fig. 1b shows it passing within a few dB. They reach the L-TWPA (pump 9.4 GHz), which makes further idlers of them at 9.4 − (11 − fs) = fs − 1.6 GHz = 3.65–4.05 GHz. This is the spectrum p. 4 describes as the problem. No output spectrum is shown.

**Literature.** Frequency conservation; none needed.

**Alternatives.** "Idlers" might mean only those of the L-TWPA, which are generated after the filter and so are not removed by it either (the 4–8 GHz output filter attenuates only those below 4 GHz). No reading in which the first-stage idlers are removed fits 11 GHz and 5–6 GHz.

**Standard practice.** P-12: a two-tone output spectrum would show the products.

**Strongest reading.** The filter removes the 11 GHz pump and suppresses input noise at the L-TWPA idler frequencies below 5 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1 and caption (pump 11 GHz, filter 5–6 GHz), p. 5; Fig. 2 window 5.25–5.65 GHz
- **Would settle it:** an output spectrum from 3 to 8 GHz with a probe tone applied and both pumps on.
- **Summary:** First-stage idlers fall inside the filter passband.

### A-08: extra circulator reduced ripples

**Check.** No trace with and without the circulator is shown; residual ripples are visible in Fig. 2a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** the two gain traces.
- **Summary:** Asserted without the comparison.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
