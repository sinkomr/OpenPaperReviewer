# Group E: KID and on-sky

### E-01: cryogenic testbed limited by LNA

**Claim (verbatim).** "we conclude that the measured performance of the cryogenic testbed is more likely limited by the LNA rather than the room-temperature readout system." (§4.4)

**Internal evidence.** 4.5 K is −192.1 dBm/Hz; at ≥ −80 dBm this is ≤ −112 dBc/Hz (paper: ≲ −110). IF loopback with the same tone count is −109.4, which is above the LNA estimate. In linear units: measured off resonance 2.9e-11, IF loopback 1.1e-11, LNA ≤ 1.0e-11 per Hz. The room-temperature readout is at least as large as the LNA, and 0.7e-11 or more is unexplained.

The authors note that the 1–2 dB gap between −107 and −105.4 is within the precision of the assumed power (§4.4). That allows the LNA to be part of the level, but the same uncertainty does not make it larger than the room-temperature term.

**Literature.** Sayers et al. found for the SKIPR system that the LNA was not the limiting source and that bypassing the cryostat gave similar noise [C-001]; that is a different configuration.

**Alternatives.** Lower ADC input level through the cryostat (raising converter noise relative to the carrier), cryostat cabling or thermal noise, a second amplifier. None is measured (P-4).

**Standard practice.** An LNA attribution is usually tested by changing tone power or LNA bias (P-3).

**Strongest reading.** The cryostat path adds noise beyond room-temperature loopback; its source is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4.4, Fig. 9 left; C-001
- **Would settle it:** Off-resonance noise against tone power at fixed room-temperature levels.
- **Summary:** Their estimate puts the LNA below the room-temperature noise.

### E-02: dissipation noise limited by LNA

**Claim (verbatim).** "nearly identical to the value measured off-resonance, indicating that it is limited by the cryogenic LNA." (§4.4)

**Internal evidence.** Dissipation −104.9 and off resonance −105.4 dBc/Hz agree (Fig. 9). That ties dissipation noise to the off-resonance level, whose source is E-01. How the on-resonance bases are normalised to dBc is not stated; a resonance dip changes the carrier by several dB.

**Literature.** Not needed.

**Alternatives.** Any part of the off-resonance budget, not only the LNA.

**Standard practice.** State the normalisation (P-14).

**Strongest reading.** Dissipation noise sits at the off-resonance system level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 9 left
- **Would settle it:** Same test as E-01 and the normalisation formula.
- **Summary:** Agreement with off resonance does not single out the LNA.

### E-03: dark frequency noise detector limited

**Claim (verbatim).** "the frequency response … has noise performance limited by the detector." (§4.4)

**Internal evidence.** Flat levels: frequency −102.3, off resonance −105.4, dissipation −104.9 (Fig. 9 left). Subtracting in power gives a detector-only part of −105.2 to −105.8 dBc/Hz, 45–50 % of the total, no larger than the readout part. Below about 10 Hz the excess over off resonance grows (about 8 dB at 1 Hz, about 10 dB at 0.1 Hz), so the detector side dominates there. The caption's statement that readout noise is well below detector noise holds at low frequency, not at the flat level. In Fig. 9 left the frequency noise stays above off resonance by about 3 dB or more everywhere, and by about 4–5 dB near 10 Hz, inside the signal band of up to about 20 Hz (§2). The paper also states that 1000 tones would put readout above detector noise in this dark set-up (§4.4). The claim therefore needs a margin stated, and the readout conclusions survive.

**Literature.** Sinclair et al. 2024 call operation detector-noise limited when on/off resonance differ by more than about 3 dB [C-004]; here the difference is 3.1 dB, at that boundary. Hempel-Costello et al. discuss electronics noise in dark data of this detector design [C-003].

**Alternatives.** The low-frequency excess on resonance may include readout noise that enters only on resonance; not tested.

**Standard practice.** Quote the frequency range and the on/off ratio (P-15).

**Strongest reading.** Detector noise dominates below roughly 10 Hz; at the quoted flat level detector and readout contribute about equally.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 left; C-004
- **Would settle it:** Frequency-basis noise with readout noise subtracted, against tone power.
- **Summary:** Clear at low frequency; marginal at the quoted flat level.

### E-04: 1000-tone extrapolation

**Claim (verbatim).** "the room-temperature readout would have a flat-spectrum noise amplitude approximately 1–2 dB higher than the detector noise for the KID frequency response." (§4.4)

**Internal evidence.** −100.6 against −102.3 is 1.7 dB. The −102.3 is the total on-resonance noise; against the detector-only part of about −105.5 the gap is about 5 dB.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Compare readout with detector-only noise.

**Strongest reading.** A 1000-tone readout would exceed the measured dark total by 1.7 dB and the detector part by about 5 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Stating which quantity is called detector noise.
- **Summary:** Compares with total noise, not detector noise.

### E-05: on-sky 10 dB margin

**Claim (verbatim).** "the expected KID noise on-sky … is calculated to be approximately 10 dB higher than in the dark lab-based setup … Therefore, the readout system's performance is sufficient" (§4.4)

**Internal evidence.** With 10 dB the detector noise would be near −92 dBc/Hz, 8 dB above the −100.6 readout.

**Literature.** Hempel-Costello et al. show roughly a factor of ten between dark and 180 K load, while they quote 40–150 K as the expected on-sky range [C-003]. The factor at lower load is smaller.

**Alternatives.** None.

**Standard practice.** State the load assumed.

**Strongest reading.** The cited factor applies at 180 K; at lower loads the margin shrinks but on-sky data from a different array, SKIPR (E-07), still show readout noise well below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The load-dependent noise for the intended instrument.
- **Summary:** The 10 dB is for a 180 K load.

### E-06: off-resonance budget on sky

**Check.** −100 and −100.6 add to −97.3 dBc/Hz; measured −98.5, 1.2 dB lower. The IF figure used is the 1000-tone one rather than −101.1 for 869 tones, a 0.5 dB matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes within the stated 1–2 dB.

### E-07: SKIPR detector-noise limited

**Claim (verbatim).** "the flat-spectrum noise amplitude increases to approximately −87 dBc Hz−1 … suggesting that the overall performance is detector-noise limited." (§4.4)

**Internal evidence.** Fig. 9 right: frequency −87.0 against off resonance −98.5 (11.5 dB) and dissipation −92.4 (6 dB); IF loopback −101.1. The frequency and dissipation medians stay above off resonance across 0.1–250 Hz and still fall at the upper end, so −87 is not a true floor.

**Literature.** Sayers et al. report photon-noise-limited imaging above about 10 Hz and an unexplained excess below [C-001]; their photon noise is about −90 dBc/Hz.

**Alternatives.** Atmosphere and pickup raise on-resonance noise but are not readout noise through the loopback path; on-resonance-only readout noise is suppressed by the margin seen.

**Standard practice.** Off-resonance comparison is the standard control and is shown (P-15).

**Strongest reading.** At 869 tones on one channel, noise on resonance exceeds the system's off-resonance noise by more than 3 dB at all frequencies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 right; C-001
- **Summary:** Large on/off margin.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-07
- Registry changes made in this phase: none
