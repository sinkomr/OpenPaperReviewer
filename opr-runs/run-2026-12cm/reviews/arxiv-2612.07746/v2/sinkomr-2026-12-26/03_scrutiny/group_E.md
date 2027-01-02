# Phase 3: Group E, Experimental IDT measurement

### E-01: Multiharmonic SAW generation measured

**Claim (verbatim).** "experimentally demonstrate multiharmonic SAW generation using broadband interdigital transducers (IDTs)." (Abstract; Sec. II B; Fig. 3)

**Internal evidence.** Time-gated peaks at 0.29, 0.85, 1.43, 2.00, 2.57, 3.14, 3.70, 4.27 and 4.84 GHz (±0.02 GHz): odd multiples of 0.285 GHz, at -27 to -58 dB, standing 20 dB or more above the gated floor nearby. Raw and gated traces are both shown. With six 1 µm fingers per period (12 µm) this gives 3.42 km/s, matching 3.4 km/s.

**Literature.** Split-finger IDTs for harmonic synthesis are established [C-008, C-009].

**Alternatives.** Electromagnetic crosstalk is removed by gating; the peaks survive.

**Standard practice.** Gate window, VNA power and calibration are not stated (optional for this claim). (checklist P-1, P-10, P-11, P-19)

**Strongest reading.** As written, for one device design.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Gated S21 shows a series of harmonic passbands up to about 4.8 GHz.

### E-02: Basis for the simulated waveform

**Claim (verbatim).** "This multiharmonic response provides experimental support for accessing several excitation frequencies with a single transducer, forming the basis for constructing traveling strain waveforms from discrete acoustic Fourier components." (Sec. II B)

**Internal evidence.** Simulation: ten consecutive harmonics of 354 MHz, equal amplitude, in phase. Device: odd harmonics of 285 MHz (even ones weak, e.g. -52 dB at 0.58 GHz), levels from -27 to -58 dB, largest near 0.85-1.43 GHz; the 3.70 GHz passband is about 25 dB below them. No phase or time-domain pulse is shown. The text does not mention the differences.

**Literature.** Schülein et al. synthesise pulses by actively setting amplitude and phase of each harmonic [C-008].

**Alternatives.** Amplitude and phase pre-compensation at the source could equalise the odd harmonics, but cannot create missing ones efficiently.

**Standard practice.** Show a synthesised waveform, or simulate the measured spectrum (P-6). (checklist P-6, P-13)

**Strongest reading.** One transducer can generate several harmonics of its fundamental up to about 4.8 GHz. The paper claims no more than a basis: Sec. III C says the measurements give a basis "for developing" the pulse and that a controlled phase relationship is still required. A sentence stating the differences would suffice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. II B
- **Would settle it:** Drive the device with phased tones and show the time-domain pulse, or simulate with the Fig. 3 frequencies and amplitudes.
- **Summary:** The device has odd harmonics of 0.285 GHz with a 30 dB spread, not the simulated drive.

### E-03: Floating-electrode IDT

**Claim (verbatim).** "we have experimentally generated and detected SAWs using a floating-electrode broadband IDT capable of exciting multiple SAW harmonics in the GHz regime." (Sec. III C)

**Internal evidence.** Sec. II B and the Fig. 3 caption say split-finger; Sec. III C says floating-electrode. No second device is described.

**Strongest reading.** A broadband IDT was measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II B, Fig. 3 caption
- **Would settle it:** One name, or description of the second device.
- **Summary:** Sec. II calls the device split-finger.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
