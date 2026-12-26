# Phase 3: Group A, Devices and static diode effect

### A-01: Flux- and gate-tunable diode effect

**Check.** Fig. 1f shows eta swinging between about +20 and -21 % with one flux-quantum period and zeros near integer and half-integer flux (P-4); Fig. S1 shows the asymmetry growing with gate voltage while it is small at flux zero. SQUID-2 (Fig. S6) repeats the flux dependence with up to about 16 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d-f; paper: Fig. S1
- **Summary:** Flux-periodic, sign-changing eta of about 20 % with gate dependence is plainly shown.

### A-02: No hysteresis

**Check.** Up and down sweeps overlap in Fig. 1b,c and the maps of Fig. S6e-g agree. This speaks to dc bias only; it does not address heating under microwaves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c
- **Summary:** Overlapping up and down sweeps support the overdamped, weak-heating reading for dc measurements.

### A-03: Interference origin

**Check.** Two asymmetric arms with a second harmonic give a flux-odd diode effect [C-001]; with first harmonics only it vanishes identically, and with the Table 1 amplitudes and zero phases the maximum is 20.3 %, matching Fig. 1f. Loop inductance (a separate point, D-08) is a possible additional contribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-001
- **Summary:** Standard two-harmonic interferometer mechanism; my recomputation gives 20 % with real CPRs.

### A-04: Stable rectification

**Check.** Fig. 1h shows two well-separated peaks with no intermediate counts; Fig. S6c,d repeats it on SQUID-2 over 11.7 h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1g,h
- **Summary:** Two well-separated voltage peaks over 20,000 samples and 6.6 h.

### A-05: SQUID-2 gives similar results

**Claim (verbatim).** "Corresponding data from SQUID-2, which yield similar results, are presented in Supplementary Section 2." (Sec. 2, p. 5; Figs. S6-S8)

**Internal evidence.** Figs. S6 and S7 reproduce the flux-dependent diode effect and monotonic enhancement at 1.45 GHz. Fig. S8 at 8.0 GHz shows a dip and recovery of |eta| up to 20 dBm and no sign change.

**Literature.** Not applicable.

**Alternatives.** The reversal may lie above the highest power used; the zeroth step has not closed at 20 dBm.

**Standard practice.** A second device supports a claim only for the behaviour it actually shows (P-8).

**Strongest reading.** SQUID-2 reproduces the static diode effect, the adiabatic enhancement and a non-monotonic response; the sign reversal is shown in SQUID-1 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S6-S8
- **Would settle it:** SQUID-2 data at a frequency or power where its zeroth step reaches its first node.
- **Summary:** SQUID-2 repeats the dc and adiabatic behaviour and a dip at 8 GHz, but shows no sign reversal.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
