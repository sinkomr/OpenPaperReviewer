# Group D: Timescales

### D-01: Equilibration time 5.4 ± 0.3 s

**Claim (verbatim).** "τeq = 5.4 ± 0.3 s, where the quoted uncertainty is the standard error obtained from the fit and does not account for model uncertainty." (p. 4)

**Internal evidence.** Eq. (1) gives P(left only) = 1 - exp(-aX), P(right only) = exp(-bX), with X = 1/v, a = (Vsym - Vr)/tau and b = (Vsym - Vl)/tau. The dashed curves at X = 2 s/V read 0.169 and 0.612, so a = 0.093 V/s and b = 0.246 V/s; the plotted "both" curve, 0.219, matches exp(-2a) - exp(-2b). Hence tau = (Vr - Vl)/(b - a) = (Vr - Vl)/(0.153 V/s). The text's positions (-4.7 and -5.4 V) give 4.6 s; the dip positions measured from the raw rasters (-4.83 and -5.33 V) give 3.3 s; 5.4 s needs a separation of 0.83 V. With Vsym = -4.6 V, tau = 5.4 s and the text's positions, Eq. (1) predicts left 0.04, right 0.74, both 0.22 at 0.5 V/s, not the 0.17, 0.61, 0.22 of the dashed curves.

**Literature.** Seconds-scale and much slower fluctuator switching in superconducting circuits is reported [C-001, C-002].

**Alternatives.** A switching rate that varies with voltage makes a single tau an average over the interval swept. The paper states that the model ignores this.

**Standard practice.** The fit needs its inputs (branch voltages), exclusive data categories and a goodness of fit. The 'both' point at 0.5 V/s lies about two error bars above the curve. The stated ±0.3 s excludes the branch-voltage and classification uncertainties (P-11).

**Strongest reading.** An effective switching time of a few seconds for TLS-1's fluctuator during these ramps. A rough estimate from the plotted values that does not use the fit, dt/(-ln(1 - p)) with dt = 0.50 V/v and p the fraction switching between the two positions, gives about 1 to 5 s for v of 2 to 0.5 V/s (p = both/(both + right) if 'right' means right only, both/right if it means any appearance).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4; p. 4
- **Would settle it:** Refit with exclusive per-sweep categories and stated branch voltages, or measure switching directly at a fixed gate voltage after a ramp.
- **Summary:** A time of a few seconds is supported; 5.4 s scales with an unstated branch separation and is fitted to inconsistent probabilities.

### D-02: Memory timescales of order seconds

**Claim (verbatim).** "we observe several hysteretic effects in the TLS environment with memory timescales of the order of seconds" (Abstract; Discussion)

**Internal evidence.** At 0.5 V/s the ramp between the two TLS-1 positions lasts about 1 s. The plotted left (0.24) and both (0.36) values put switching at between about a quarter and 60 percent of down sweeps, depending on how they are read, and the rough raster check (Topic 2) gives about half; at 5 to 10 V/s it is rare. This brackets the effective time at a few seconds independently of the fit problems in C-04 and D-01.

**Literature.** Slow fluctuators with switching times from milliseconds to hours are known [C-001, C-002].

**Alternatives.** A voltage-activated rate would make the time depend on where the gate sits; the measured value is the time under a ramp through this region.

**Standard practice.** A hold experiment at fixed voltage would measure the relaxation time directly (P-9); it was not done.

**Strongest reading.** The claim as written, understood as the fluctuator's effective switching time under ramping.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** With about 1 s between the two positions, a quarter to over half of sweeps switch at 0.5 V/s, which implies seconds-scale times under any reasonable reading.

### D-03: Far longer than qubit and resonant TLS coherence

**Check.** 3 s to 5 s divided by the quoted T1 of about 30 µs is (1.0 to 1.7) × 10^5; microsecond TLS coherence gives a larger ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 1, 4
- **Summary:** A few seconds over 30 µs is about 100,000.

### D-04: Far beyond individual TLS lifetimes

**Claim (verbatim).** "far beyond the lifetimes of individual TLS defects." (Abstract)

**Internal evidence.** The paper measures no TLS lifetime; the comparison is with the literature.

**Literature.** Reported values include more than 5 ms [C-005] and more than 50 ms [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Stating the value compared against would help; the reference range used is discussed under E-02.

**Strongest reading.** The claim as written, against the lifetimes reported in the sources read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-007
- **Summary:** Reported TLS lifetimes reach 5 ms with phononic engineering and more than 50 ms for one environment, still well below seconds.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
