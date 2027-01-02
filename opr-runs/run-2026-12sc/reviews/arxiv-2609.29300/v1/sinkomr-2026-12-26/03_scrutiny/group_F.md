# Phase 3: Group F, System, performance, prior work and cited statements

### F-01: Two existing architectures

**Claim (verbatim).** "Yet existing JJ-based TRNGs converge on two architectures incompatible with real-time QEC." (Sec. I, p. 1)

**Internal evidence.** The paper names SFQ and RF-chaos designs.

**Literature.** Foltyn and Zgirski propose and test random bits from pulsed switching of a current-biased Al Dayem nanobridge, with NIST tests [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Cite and compare.

**Strongest reading.** SFQ and chaotic designs are two of several approaches.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Discussion of prior switching-based generators.
- **Summary:** A third architecture, pulsed switching of a current-biased junction or nanobridge read directly, was published in 2014.

### F-02: Untested assumption

**Claim (verbatim).** "Yet existing Josephson-junction-based TRNGs all rest on a widely accepted but untested assumption: that reliable entropy extraction requires precisely controlled device parameters." (Abstract)

**Internal evidence.** Not supported by any citation or survey.

**Literature.** [C-002] sets the pulse amplitude from a measured S-curve for whatever junction is used.

**Alternatives.** Not applicable.

**Standard practice.** Cite where the assumption is made. Marked not headline: it is framing, and no result depends on it.

**Strongest reading.** SFQ circuits do need controlled parameters, which the paper states with [10] (Sec. I). It is framing: no result depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract; C-002
- **Would settle it:** A source stating the assumption.
- **Summary:** No source is given for the assumption, and prior switching-based work tunes bias without requiring precise parameters.

### F-03: Unprecedented among cryogenic TRNGs

**Claim (verbatim).** "The robustness and certified randomness are, to our knowledge, unprecedented among cryogenic TRNGs." (Sec. II B, p. 4)

**Internal evidence.** See E-01 and D-05.

**Literature.** [C-002] reports NIST-tested random bits from switching in Al structures.

**Alternatives.** Not applicable.

**Standard practice.** A comparison with prior cryogenic generators.

**Strongest reading.** No novelty of robustness or certification is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Table III
- **Would settle it:** A literature comparison with numbers.
- **Summary:** Robustness is shown for one device and certification is not established; earlier work tested switching-based bits.

### F-04: Integrated single-junction footprint

**Claim (verbatim).** "The generator occupies a single-junction footprint, dissipates virtually zero static power, introduces no clock-domain overhead, and is a plug-and-play, always-on entropy source" (Sec. I, p. 2)

**Internal evidence.** Fig. 7 and Fig. 8 show room-temperature generator, amplifier, digitizer and FPGA or PC; the source is clocked by pulses. Review estimate: V I tp = 32 mV × 0.35 mA × 0.5 ms = 6 nJ per switch at the quoted current (20 nJ with the Fig. 3(b) values), about 3 to 10 µW average at 1 kHz and P = 0.5.

**Literature.** One measured system offers about 19 µW at 20 mK and 540 µW at 100 mK [C-012], so the average is small at the operating temperatures; the objection is to integration, not the cooling budget.

**Alternatives.** Not applicable.

**Standard practice.** An on-chip demonstration and a power budget.

**Strongest reading.** The entropy element is one junction-scale device; static power is zero with bias off.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, Fig. 8, Sec. IV D; C-012
- **Would settle it:** An integrated demonstration with measured dissipation.
- **Summary:** The demonstrated setup uses external pulse, amplification and processing electronics, and each switching event dissipates nanojoules.

### F-05: Rate limited only by the plasma frequency

**Claim (verbatim).** "we generate bits at the junction’s natural switching rate, limited only by the Josephson plasma frequency" (Sec. I, p. 1)

**Internal evidence.** Table IV gives about 1 kbit/s raw (500 bit/s after hashing). The correlation at 1 kHz shows recovery limits the rate at millisecond scale.

**Literature.** None.

**Alternatives.** A redesigned circuit might be faster; not tested.

**Standard practice.** Measured bit quality against repetition rate.

**Strongest reading.** About 1 kbit/s raw was demonstrated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, ρ(1) = 0.3195 at 1 kHz; Table IV
- **Would settle it:** Autocorrelation and entropy at MHz to GHz repetition.
- **Summary:** Measured at 0.5 and 1 kHz, and successive bits are already correlated at 1 ms spacing.

### F-06: Meets real-time QEC demands

**Claim (verbatim).** "constitutes a TRNG that inherently meets real-time QEC demands." (Sec. I, p. 1)

**Internal evidence.** Output is about 500 bit/s after hashing. The paper itself says decoding demands microsecond-level random seed updates (Sec. I).

**Literature.** A surface-code cycle is 1.1 µs [C-009], about 900 times shorter than one raw bit period.

**Alternatives.** QEC randomness needs depend on the protocol and are not quantified.

**Standard practice.** State required bit rate and latency and compare.

**Strongest reading.** It may seed a pseudorandom generator.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table IV; C-009
- **Would settle it:** A required-rate budget and a demonstration meeting it.
- **Summary:** A rate of 500 hashed bits per second is far below the microsecond error-correction cycle.

### F-07: CMOS sources fail below 4 K

**Claim (verbatim).** "conventional CMOS entropy sources fail below 4 K, with power dissipation prohibitive for mK thermal budgets [9]." (Sec. I, p. 1)

**Internal evidence.** Asserted by citation.

**Literature.** [9] [C-010] abstract compares CMOS and spintronic generators at large and does not mention 4 K.

**Alternatives.** Cryogenic CMOS circuits are operated at 4 K and below; recollection, not verified.

**Standard practice.** A source on cryogenic CMOS noise sources.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. I; C-010
- **Would settle it:** The passage of [9], or another source, that reports failure below 4 K.
- **Summary:** The cited review's full text could not be reached and its abstract says nothing about cryogenic operation.

### F-08: Degradation of memristive and magnetic TRNGs

**Claim (verbatim).** "Memristive, spin-torque and magnetic TRNGs suffer from irreversible cycle-to-cycle degradation that accumulates and cannot be calibrated out [16]." (Sec. II B, p. 4)

**Internal evidence.** Asserted by citation.

**Literature.** [16] [C-011] abstract discusses noise amplification, oscillator jitter, metastability and chaos; it does not mention degradation.

**Alternatives.** Endurance differs between device families.

**Standard practice.** Primary endurance studies.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II B; C-011
- **Would settle it:** The passage of [16] or primary endurance data.
- **Summary:** The cited review is about electrical-noise generators; its full text could not be reached.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
