# Phase 3: Group A, design, wiring and filters

### A-01: Resolution quoted from reference 2

**Check.** The arXiv version of [2] [C-002] reports a r.m.s. baseline energy resolution of 361.5 ± 0.4 meV, calibrated with 3.06 eV photons. It is not a resolution measured at 3.06 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Reword as a baseline resolution.
- **Summary:** 0.361 eV is the baseline (zero-energy) resolution; 3.06 eV is the calibration photon energy.

### A-02: Extended wiring is tolerable

**Check.** Sec. IV gives Rp = 4-7 mΩ, and Fig. 4 shows normal resistances of about 590-690 mΩ and working transitions on five devices wired this way. At 0.1 R_N (about 60 mΩ) the total load Rsh + Rp of 9-12 mΩ still leaves a voltage bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV; Fig. 4 left
- **Summary:** Fitted parasitic resistance of 4-7 mΩ is small against a normal resistance near 0.6 Ω.

### A-03: Probe power at the readout-noise optimum

**Check.** [9] [C-009] interrogated resonators near -73 dBm and calls this near optimal for noise. [13] [C-011] is a simulation of the optimum and was not read closely enough to give a number, so it stays unverified and the verdict does not rest on it. The delivered power is stated as approximate, from about 40 dB of input attenuation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** Dober et al. used about -73 dBm and call it near optimal for noise.

### A-04: LFCN-1800D+ rejection above 20 dB

**Check.** Read from the enlarged Fig. 2 left panel, the highest points between 4 and 8 GHz are about -21 to -25 dB. Text attributes the trace to the LFCN-1800D+.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2 left
- **Summary:** The plotted stop-band maxima stay below about -21 dB.

### A-05: Caption value of 30 dB

**Claim (verbatim).** "The stop band rejection is ≳30 dB, but with oscillations due to radiative coupling to the fridge’s mixing chamber can." (Fig. 2 caption, p. 3)

**Internal evidence.** Between 4 and about 6.5 GHz the envelope is at or below about -30 dB. Between about 6.7 and 8 GHz several peaks reach -21 to -25 dB (reading ±2 dB). The caption value holds typically, not across the band.

**Alternatives.** The peaks may be the radiative coupling the caption names; the shielded test was made at 300 K only, so the shielded 10 mK rejection is not shown.

**Strongest reading.** >20 dB measured at 10 mK across 4-8 GHz; about 30 dB or better over the lower part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 left; Sec. II text
- **Would settle it:** A shielded 10 mK sweep.
- **Summary:** The plotted trace rises to about -21 to -25 dB between 6.7 and 8 GHz; the text itself says >20 dB.

### A-06: LFCN-2850D+ reaches 30 dB

**Check.** No figure, temperature or configuration is given for this part.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; no data shown
- **Would settle it:** The measured 10 mK trace of the LFCN-2850D+.
- **Summary:** No LFCN-2850D+ trace is shown and no other source is given.

### A-07: Filter series resistance is small enough

**Claim (verbatim).** "the measured 4 mΩ series resistance of the 3000D+ is sufficiently small compared to the O(1)Ω TES resistance to maintain stable voltage bias." (Sec. II, p. 3)

**Internal evidence.** Sec. II gives O(0.1) Ω and Fig. 4 shows R_N about 0.6 Ω, so operating resistance near 0.1 R_N is about 60 mΩ. The 4 mΩ value has no stated temperature or method.

**Alternatives.** With one filter per lead the added load could be 8 mΩ; with Rsh = 5 mΩ and Rp = 4-7 mΩ the total is 13-20 mΩ (calculation), still below 60 mΩ.

**Strongest reading.** A few milliohms of filter resistance is compatible with voltage bias at about 60 mΩ; the comparison value in the text is ten times too large.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II (O(0.1)Ω); Fig. 4 left
- **Would settle it:** Correct the value and state how the 4 mΩ was measured.
- **Summary:** The TES resistance is O(0.1) Ω, not O(1) Ω; 4 mΩ is still small against about 60 mΩ.

### A-08: LTCC filters are viable inline filters

**Claim (verbatim).** "These measurements establish LTCC filters as viable options for inline microwave filtering if additional suppression is required." (Sec. II, p. 3)

**Internal evidence.** Fig. 2 shows low-pass transmission of a filter component. No measurement has a filter in the TES loop, so neither reduced loading nor preserved noise and pulses is shown. The right panel (300 K) reads about -22 dB at 2 GHz and -70 to -80 dB in the stop band, against about -2 dB and -40 dB on the left; the paper does not say which part or setup it shows.

**Alternatives.** A transmission measured in a 50 Ω system (assumed for the S21 measurement) need not equal the rejection in a loop whose source is a sub-ohm TES and whose load is the SQUID input coil (P-11, reviewer judgement).

**Standard practice.** An in-circuit test, or a circuit model with the loop impedances.

**Strongest reading.** LTCC parts keep a low-pass response at 10 mK and are candidates for inline filtering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. V
- **Would settle it:** The loading sweep of Fig. 5 repeated with a filter installed, and identification of the Fig. 2 right-panel configuration.
- **Summary:** Bare-component transmission is shown; no filter was tested between the multiplexer and a TES.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
