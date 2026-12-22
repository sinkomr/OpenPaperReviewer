# Group D

### D-01: negative differential conductance

**Check.** Fig. 4b shows the negative slope at 0.25Φ0 with up and down sweeps nearly overlapping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** visible in the data

### D-02: RCSJ current bias gives no NDR

**Claim (verbatim).** "Negative differential resistance is not a feature of a current-biased SQUID within the RCSJ model…" (p. 4)

**Internal evidence.** Argument: lead inductance isolates the SQUID from Rs at the Josephson frequency. No inductance is estimated.

**Literature.** Ref. 6 makes the same impedance argument for external shunts [C-002]. Ref. 39 was not opened beyond its record [C-009].

**Alternatives.** Lead or package resonances can produce features RCSJ omits; Dayem bridges are not RCSJ junctions.

**Standard practice.** A circuit estimate or simulation.

**Strongest reading.** Simple current-biased RCSJ does not explain the negative slope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Summary:** standard behaviour of the model under the stated bias

### D-03: NDR from self-heating

**Claim (verbatim).** "…the regime of negative differential conductance results from self-heating rather than the intrinsic nonlinearity of junctions" (abstract)

**Internal evidence.** Fig. 4c: in the voltage state It overshoots and relaxes in several µs; current-state steps do not. Fig. 4d,e: curves at 7.5 µs have no negative slope, and higher-temperature transients cross the steady curve. One sensor, one flux, 1.59 K, in exchange gas.

**Literature.** Thermal hot-spot models of weak links give negative-resistance branches [C-010].

**Alternatives.** Slow electrical settling is unlikely since the current-state step shows no relaxation. Non-equilibrium quasiparticles are not separated, but they also arise from dissipation.

**Standard practice.** A second device or flux, and a thermal model (P-3, P-12).

**Strongest reading.** For the sensor and conditions measured, the negative slope develops on the slow, thermal time scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c–e; C-010
- **Summary:** transient curves lack the negative slope that the steady curve shows

### D-04: 250 mK heating

**Claim (verbatim).** "the tip heats by as much as 250 mK under typical operating conditions." (p. 5)

**Internal evidence.** Reading Fig. 4d, the steady curve meets transient contours up to about 1.83 K from 1.59 K, about 240 mK. At 7.5 µs the highest-bias trace of Fig. 4c has already relaxed somewhat, so the "isothermal" curves may include some heating.

**Literature.** Not needed.

**Alternatives.** Heating already present at 7.5 µs would make the true rise larger. Vacuum operation would differ.

**Standard practice.** An uncertainty and more than one bias (P-2).

**Strongest reading.** About 0.25 K at this flux and bias, in exchange gas at 1.59 K, possibly an underestimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Curves at several sampling delays extrapolated to zero delay.
- **Summary:** one condition only; "typical" and the maximum are not shown

### D-05: slow relaxation causes hysteresis

**Claim (verbatim).** "self-heating should induce additional hysteresis … due to slow thermal relaxation of the tip. This may be responsible for the weakly hysteretic behavior" (p. 5)

**Internal evidence.** No model or rate dependence is shown. The hysteresis at 0.15Φ0 (Fig. 4a) comes where the paper says the slope approaches −1/Rs and the working point is unstable.

**Literature.** Self-heating hysteresis in weak links is described as coexistence of thermal states at the same current [C-010].

**Alternatives.** The load-line instability alone gives hysteresis and jumps. Quasi-static sweeps are far slower than microsecond relaxation, so slowness as such cannot keep the two branches apart.

**Standard practice.** Sweep-rate dependence or an electrothermal stability analysis (P-12).

**Defence considered.** The claim is hedged ("should", "may be responsible", p. 5) and nothing depends on it. p. 4 gives the instability as the slope approaches −1/Rs, so the summary's "induces hysteresis" stands by that route; only the "slow relaxation" wording needs correction.

**Strongest reading.** Heating, through the steady-state negative slope, can lead to the instability and so to hysteresis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5, Fig. 4a,b; C-010
- **Would settle it:** Sweep-rate dependence of the hysteresis and a static electrothermal load-line analysis.
- **Summary:** mechanism by slowness not shown; the paper's own instability explains it

### D-06: kHz roll-off

**Claim (verbatim).** "We observe pronounced roll-off in the transfer function with a 3 dB point of a few kHz, far below the bandwidth of our readout electronics." (p. 5)

**Internal evidence.** Fig. 4f,g show transfer function and current noise falling together. Reading the panel, the points where each curve is 0.71 of its plateau are about 1.2, 2.1–3 and 4.7 kHz, while the "3 dB" arrows are at about 2.4, 5.4 and 7.3 kHz. The curves fall more gently than a single pole. The electronics bandwidth is given only as about 50 kHz (p. 4).

**Literature.** Not needed.

**Alternatives.** A frequency dependence of the drive wire is unlikely since the noise falls too.

**Standard practice.** Show the readout response and define the 3 dB point.

**Strongest reading.** The response at these working points falls within 1–5 kHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,g
- **Summary:** roll-off of a few kHz is visible; arrow positions look misplaced

### D-07: self-heating limits bandwidth

**Claim (verbatim).** "leading to dramatically reduced measurement bandwidth" (abstract)

**Internal evidence.** The roll-off (D-06) is measured only at working points in the negative-slope regime and in vacuum. The step response, in gas, relaxes with a time constant of about 2–6 µs (Fig. 4c), which alone would give a corner f = 1/(2πτ) of roughly 27–80 kHz, against 1–5 kHz observed.

**Literature.** Not needed.

**Alternatives.** Slower cooling without exchange gas could close the gap (τ would need to be about 30–160 µs), or another slow process contributes. Neither is measured.

**Standard practice.** A control outside the negative-slope regime, and a step response in vacuum (P-3, P-11).

**Defence considered.** p. 5 expects stronger heating in vacuum and hedges ("can reduce"). The step in Fig. 4c is also at another flux and bias, where electrothermal feedback could differ; neither point is measured.

**Strongest reading.** These working points, in the negative-slope regime in vacuum, have a few-kHz response; heating is a plausible cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,f; p. 5
- **Would settle it:** Step response and ac transfer function at the same gas pressure, plus one working point without negative slope.
- **Summary:** roll-off shown; thermal cause not tested and time scales differ

### D-08: flux noise independent of working point

**Check.** Fig. 4h traces agree within about 20 % while Fig. 4f transfer functions differ about threefold, which favours noise entering as flux over output noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,h
- **Summary:** three traces overlap

### D-09: motivation for low dissipation

**Check.** Follows from the heating observed in D-03; "may be severely limiting" at millikelvin temperatures is offered as motivation, not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** a reasonable outlook from the heating result

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06
- Registry changes made in this phase: none
