# Phase 3: Group B, Room-temperature optics and dynamics

### B-01: Room-temperature spectra

**Check.** Fig. 1(b) shows the two bands at the stated positions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** Fig. 1(b) shows the two bands at the stated positions.

### B-02: Mean ZPL 665 nm

**Check.** The bin-centre mean of Fig. 6(a) is 665.4 nm with n=75.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** The bin-centre mean of Fig. 6(a) is 665.4 nm with n=75.

### B-03: Mean lifetime 2.47 ns

**Check.** The bin-centre mean of Fig. 6(c) is 2.46 ns with n=49.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Summary:** The bin-centre mean of Fig. 6(c) is 2.46 ns with n=49.

### B-04: Solution lifetime 2.6 ns

**Claim (verbatim).** "the excited-state lifetime is 2.6 ns" (p. 4)

**Internal evidence.** Fig. S1(d) is labelled τ = 2,4 ns; the 'lifetime in THF solution' line of Figs. 6 and S9 sits at 2.5 ns; the text says 2.6 ns.

**Literature.** Ref 23 also quotes 2.6 ns [C-001], perhaps from another measurement.

**Alternatives.** Separate measurements with scatter of ±0.1 ns could explain all three; no uncertainty is given.

**Standard practice.** State one value with its uncertainty (P-2, P-6).

**Strongest reading.** The solution lifetime is about 2.4-2.6 ns, and the comparison with hBN is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(d); paper: Fig. 6(c)
- **Would settle it:** One value with uncertainty, used in text and figures.
- **Summary:** Fig. S1(d) prints 2.4 ns and the Fig. 6 reference line is at 2.5 ns.

### B-05: Photostability in air

**Check.** Traces S1 and S2 run for about 300 s in air.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** Traces S1 and S2 run for about 300 s in air.

### B-06: Emission varies on a flake

**Check.** Five traces show different behaviour; flake assignment is not listed per trace.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** Five traces show different behaviour; flake assignment is not listed per trace.

### B-07: Ratio range at 300 K

**Claim (verbatim).** "statistics reveal a wider dispersion ranging from 1.5 to 11, with a median of approximately 5" (p. 5)

**Internal evidence.** Fig. S2, 300 K panel, has two counts between 0 and 1 and two between 1 and 2; n = 42. The median falls in the 4-5 bin, as stated, and the maximum is 10-11.

**Literature.** None.

**Alternatives.** A binning offset could move the lowest bar; the axis starts at 0 and ratios are positive.

**Standard practice.** State range and measure (amplitude, as p. 9 says for 12 K) (P-6, P-10).

**Strongest reading.** The distribution is broader than in PS, with median near 5 and maximum near 11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; paper: Fig. 6(e)
- **Would settle it:** List the minimum value and the measurement definition.
- **Summary:** Two emitters lie in the 0-1 bin, below the stated minimum of 1.5.

### B-08: Near-Poissonian emission

**Claim (verbatim).** "Spots S1, S2 and S3 show an emission close to a Poissonian distribution with Mandel parameters Q=1.7, 2.1 and 1.9, respectively." (p. 5)

**Internal evidence.** With Q = var/mean − 1, Q = 1.7-2.1 gives var/mean = 2.7-3.1. Q depends on the bin width, which is not given with these values (10 ms is mentioned on p. 6). No uncertainty.

**Literature.** None.

**Alternatives.** Excess variance from slow intensity fluctuations (the 1/f noise of S1) or instrument drift.

**Standard practice.** State bin width and compare with the Poisson expectation of Q = 0 (P-2).

**Strongest reading.** S1-S3 fluctuate far less than the blinking spots.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Q as a function of bin width, with uncertainty.
- **Summary:** Q of 1.7-2.1 means 2.7 to 3.1 times the Poisson variance.

### B-09: S1 shows 1/f noise

**Check.** A 1/f term plus white floor fits S1 over 0.1-50 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Summary:** A 1/f term plus white floor fits S1 over 0.1-50 Hz.

### B-10: S4 cut-off near 0.1 Hz

**Claim (verbatim).** "The PSD of emitter S4 shows a sharp f−2 roll-off and appears to reach a plateau at low frequencies with a frequency cut-off of ∼0.1Hz" (p. 6)

**Internal evidence.** The f^-2 slope spans about two decades. Segments of 1024 samples of 10 ms give a lowest non-zero frequency of 0.098 Hz; the fitted fc = 0.09 Hz is below it, and no plateau is visible.

**Literature.** None.

**Alternatives.** A pure f^-2 law over the measured band (fc much lower) fits the same points.

**Standard practice.** The corner should lie well inside the measured band; report parameter uncertainties (P-12). Dwell-time histograms of the on/off trace would give the rates directly.

**Strongest reading.** S4 is telegraph-like with a corner at or below about 0.1 Hz; the trace shows dwell times of seconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); paper: Fig. S5
- **Would settle it:** Longer segments or on/off dwell-time statistics.
- **Summary:** The f^-2 slope is shown; the fitted 0.09 Hz cut-off lies at the lowest measured frequency.

### B-11: S4 blinking not from triplet

**Check.** Off periods of seconds far exceed a triplet lifetime of order 17 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-005
- **Summary:** Off periods of seconds far exceed a triplet lifetime of order 17 µs.

### B-12: S4 coupled to one TLS

**Check.** Stated as a possibility, consistent with two-level switching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 2(a); paper: Fig. 2(b)
- **Summary:** Stated as a possibility, consistent with two-level switching.

### B-13: Contrast with polystyrene

**Claim (verbatim).** "All these observations are in stark contrast to what is observed in the polystyrene matrix, where molecular count rates are far more homogeneous, close to Poissonian statistics, and lack such pronounced blinking." (p. 6)

**Internal evidence.** Fig. S4 shows spectrum, saturation, g2 and decay in PS, but no time traces or Q statistics.

**Literature.** Ref 20 is a thesis without an identifier; it was not opened.

**Alternatives.** PS preparations differ in oxygen access and host, so the contrast would not isolate hBN surface sites alone.

**Standard practice.** Show PS traces and Q at the same intensity (P-3).

**Strongest reading.** Not judgeable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6
- **Would settle it:** PS count-rate traces and Q distribution measured at 0.9 kW/cm2.
- **Summary:** The polystyrene time-trace data are in a thesis that was not opened and are not in the SI.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
