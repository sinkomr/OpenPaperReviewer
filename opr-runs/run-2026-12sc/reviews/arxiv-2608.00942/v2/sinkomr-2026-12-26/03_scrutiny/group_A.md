# Phase 3: Group A, Samples and methods

### A-01: Starting sample quality

**Claim (verbatim).** "The resultant samples were found to be of comparable quality to those used in previous studies, with a near optimal Tc = 109 K [22–24]." (II.A, p. 2)

**Internal evidence.** No ambient trace or phase analysis of the batch is shown. Fig. 5 has points of 106-110 K near 0 GPa, consistent with the value, but the 0.1 GPa RF trace in Fig. 4b marks 98 K (read ±1 K).

**Literature.** Refs [22-24] were not opened.

**Alternatives.** A 98 K RF onset could be RF thermometry or a second phase; neither is examined.

**Standard practice.** An ambient transition curve and phase fraction are normal. (P-3, P-22)

**Strongest reading.** A Bi-2223-rich powder with onset near 108 K is plausible but not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001
- **Would settle it:** An ambient-pressure susceptibility trace and diffraction pattern of the batch used.
- **Summary:** No ambient characterisation of this batch is shown; refs 22-24 were not opened.

### A-02: Pressure determination

**Claim (verbatim).** "Pressures were measured using the standard ruby fluorescence technique [26]. Above 30 GPa pressures were confirmed with diamond edge Raman measurements [27]." (II.A, p. 2)

**Internal evidence.** Both are standard gauges; Fig. 5 carries pressure error bars of about ±1-3 GPa.

**Literature.** Not checked; standard methods.

**Alternatives.** None that affects the claim.

**Standard practice.** Gradient across the sample would be good to report. (P-22)

**Strongest reading.** Pressures are measured by standard means.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 5
- **Summary:** Standard gauges, with pressure error bars plotted.

### A-03: Coil specification

**Claim (verbatim).** "Individual coils of 420 turns with an average resistance of 100 Ω and inductance of 40 µH." (II.B, p. 2)

**Internal evidence.** Calculation: 48 AWG copper (diameter 31.5 µm) is about 22 Ω/m at room temperature. 420 turns of 12 mm diameter are 420 × π × 0.012 m = 15.8 m, so about 350 Ω, not 100 Ω. For a coil a few mm long, L ≈ µ0 N² πr²/(l + 0.9r) ≈ 3 mH (l = 3 mm, r = 6 mm), about 70 times 40 µH.

**Literature.** Wire resistance from standard AWG tables (recalled, not opened).

**Alternatives.** The diameter may be misstated (about 3.5 mm would give 100 Ω).

**Standard practice.** Coil parameters should be self-consistent. (P-4)

**Strongest reading.** Coils were built as matched pairs; the numbers as printed do not agree with each other.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (wire gauge, diameter, turns)
- **Would settle it:** Measured resistance and inductance, or the true coil diameter.
- **Summary:** The stated wire, diameter and turn count imply a resistance and inductance well above those quoted.

### A-04: Modulation scheme

**Claim (verbatim).** "Corresponding signals from the pickup coils were then amplified by an instrumentation preamplifier and demodulated by the SRS 860 lock-in amplifier recording the lower sideband signal at fSB = fm −2fex." (II.B, p. 2)

**Internal evidence.** Fig. 1 describes a high-amplitude low-frequency modulation with a low-amplitude high-frequency excitation. Fig. 4 gives "a driving frequency of 98 Hz and a modulation frequency of 2450 Hz", the reverse ordering. With those numbers the printed formula fm − 2fex gives 2254 Hz; a sideband of this scheme would be expected near the higher frequency plus or minus twice the lower one.

**Literature.** Ref. [15] not accessible (C-019).

**Alternatives.** A naming swap between "driving" and "modulation" would resolve it.

**Standard practice.** The detection frequency should be unambiguous. (P-4, P-24)

**Strongest reading.** A sideband was detected; which frequency played which role is unclear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1 caption, Fig. 4 caption
- **Would settle it:** A statement of the excitation frequency, modulation frequency, amplitudes and detected frequency.
- **Summary:** The stated frequencies and sideband formula do not agree with the description of the scheme.

### A-05: Tc criterion and calibration

**Claim (verbatim).** "The critical temperature was assigned using the criteria of Chen et al. [5], with Tc identified as the temperature where the lock-in amplitude, |Vmod(T)|, exhibits the onset of a broad maximum and the phase angle, θmod(T), deviates from the near constant background." (II.B, p. 3)

**Internal evidence.** No amplitude data are shown for 43-60 GPa. In the deposit (C-001), within ±25 K of each plotted Tc on the recorded-temperature axis, |V| departs from a quadratic by 0.8-2.6 % peak to peak, against 7.6-9.2 % at the 50/50 transitions at 14-44 GPa (figures/raw_sideband_amplitude.png). At the recorded readings of the rows concerned there are small steps or slope changes (up to about 6 % near 249 K at 43 GPa), none a broad maximum. Above the arrows the plotted phase is nearly flat at 43 and 60 GPa and sloping at 50 and 55 GPa, but that axis is not the recorded one (C-02). The construction in Fig. 4a is a crossing of two straight lines on the phase alone.

**Literature.** Chen et al. read only as an abstract (C-009).

**Alternatives.** The paper says the phase is used to raise signal-to-noise for the smallest samples (p. 3), which would explain a phase-only rule, not the stated two-channel one. A change of slope in a drifting instrumental phase gives the same construction.

**Standard practice.** A stated, reproducible rule applied to both channels is needed. (P-2, P-9, P-24)

**Strongest reading.** A line-crossing construction on the phase was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 4a; C-001
- **Would settle it:** Amplitude and phase on the recorded temperature axis at each pressure, with the criterion applied to both.
- **Summary:** For 43-60 GPa the deposited amplitude has no broad maximum, so the stated two-channel criterion is not met by anything shown.

### A-06: RF method

**Claim (verbatim).** "Finally, an RF technique similar to that reported in Ref. [16] was used to measure the diamagnetic transition associated with superconductivity (Fig. 1c)." (II.B, p. 3)

**Internal evidence.** Short description; single-turn transformers, 2.3 MHz.

**Literature.** [16] (preprint, C-013) reports a drop in transmitted RF signal at Tc in lanthanum hydrides, with Lenz lenses; same principle, different system.

**Alternatives.** Not applicable.

**Standard practice.** Field dependence is part of a test of this method; see C-05. (P-25)

**Strongest reading.** An RF transmission method of the cited kind was used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-013
- **Summary:** The cited source describes RF transmission detection of superconducting transitions.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
