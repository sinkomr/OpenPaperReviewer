# Scrutiny, group A: System and readout

### A-01: Readout of a resonator with Q near 2e6

**Claim (verbatim).** "We demonstrate the readout of a superconducting LC resonator, with Q ≈ 2 × 106 at ≈ 250 kHz, using a dc SQUID followed by a SQUID series-array amplifier readout chain." (Abstract; Sec. IV)

**Internal evidence.** Fig. 3 gives Q from 1.51e6 to 1.99e6 over one flux period from ringdowns; Fig. 5 gives fitted Q of 2.0e6 and 1.6e6 from separate noise-peak measurements. f = 1/(2π sqrt(L0 C0)) = 248.55 kHz from Table I, as measured.

**Literature.** No outside source is needed for the demonstration.

**Alternatives.** Direct pickup of the injection by the electronics would not give a 0.14 Hz wide line whose height and width follow the flux bias; the noise peak needs no injection.

**Standard practice.** Two independent methods (P-7) agree within 4 % at matched bias (1.54e6 ringdown against 1.6e6 noise fit at the steep slope; 1.99e6 against 2.0e6 at the shallow slope). Per-point uncertainties on Q are not given (P-2), which does not affect this claim.

**Strongest reading.** The SQUID chain reads out the resonator with Q between 1.5e6 and 2.0e6; 2e6 is reached near the shallow-slope point, not throughout.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 5
- **Summary:** Ringdown and noise peak both show Q of 1.5-2.0e6 near 248.55 kHz read through the SQUID chain.

### A-02: SQUID-unbiased circuit parameters

**Check.** sqrt(L0/C0) = 1171 Ω; divided by R0 = 0.65 mΩ gives 1.80e6, matching Q0 = (1.79 ± 0.09)e6, and the dashed line of Fig. 3 matches. The value is measured through a separate room-temperature loop (Fig. 1 caption), which matters for C-01, not for the number itself (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Q0, R0, L0 and C0 are mutually consistent; Q0 carries a 5 % uncertainty.

### A-03: Two axes of the noise spectrum

**Claim (verbatim).** "Noise amplitude spectrum of the SQUID+SA, referred to the SQUID input at the shallow-slope flux-bias point of V (Φ) in flux units (left axis) and to the LNA input in voltage units (right axis)." (Fig. 2b caption, p. 3)

**Internal evidence.** A voltage axis obtained from a flux axis by one gain factor must have the same length per decade on a log scale. Rendered at 600 dpi, a decade is 276 ± 3 px on the left axis and 303 ± 3 px on the right. The implied conversion is therefore about 6.7 nV per µΦ0 at the 250 kHz spike, 8.8 at the noise band and 10 at the 0.1 µΦ0 level.

**Literature.** Not applicable.

**Alternatives.** Independently chosen limits for a twin plotting axis would produce exactly this; nothing in the caption states a frequency-dependent or nonlinear conversion.

**Standard practice.** Dual axes should be one transform of the other (P-8).

**Strongest reading.** The left (flux) axis agrees with the floor quoted in Fig. 5 (0.39 µΦ0/√Hz at the same bias); the right axis cannot be relied on to better than about 30 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Replot Fig. 2b with the right axis computed from the left by the stated |dV/dΦ|, and quote that value in V per Φ0.
- **Summary:** The two logarithmic axes have decade lengths differing by 10 %, so they cannot both be a linear rescaling of one trace.

### A-04: Readout without significant noise contamination

**Check.** Fig. 2b shows a flat floor with a few narrow spurs, which establishes a clean wideband readout. It cannot show what enters inside the 0.14 Hz resonance: Sec. III B finds Teff of 5–7 K against 0.307 K and attributes part of it to EMI. The narrower statement, that the off-resonance floor is free of broad interference, holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Sec. III B
- **Would settle it:** State the claim for the off-resonance floor only.
- **Summary:** The wideband floor is clean, but the noise inside the resonance is 16-23 times the bath-temperature expectation and partly EMI.

### A-05: Ringdown and noise-fit Q agree

**Check.** Read from Fig. 3 at the two maxima of |dV/dΦ|: 1.99e6 and 1.54e6, against 2.0e6 and 1.6e6 in Fig. 5; differences of at most 4 %, with no uncertainties quoted on either.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2.0e6 and 1.6e6 from noise fits against 1.99e6 and 1.54e6 from ringdown.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
