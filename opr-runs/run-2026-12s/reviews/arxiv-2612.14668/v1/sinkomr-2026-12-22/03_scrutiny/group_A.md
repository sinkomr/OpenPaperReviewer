# Group A: Measurement and rate dependence

### A-01: Simultaneous R and reflectivity

**Check.** Figs. 1a,b and EM1 show the two signals recorded together. The phase fraction is an inference from reflectivity, judged separately in A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Resistance and reflectivity were measured together; p is inferred (see A-02).

### A-02: Reflectivity as phase fraction

**Claim (verbatim).** "As the sample reflectivity (suitably scaled) directly measures the metallic phase fraction p, in (c)–(e) the normalized conductivity σ̃(p, h) is plotted." (Fig. 1 caption, p. 2)

**Internal evidence.** p = scaled reflectivity, with p = 0 and 1 assigned to the loop ends. No calibration, optical model or imaging check is shown. In the 100 nm film the same procedure gives pc = 0.8875 (Fig. S9c), far above the values expected for 2D or 3D percolation, which suggests that reflectivity need not track the conducting volume fraction (that film may also differ in microstructure).

**Literature.** The text cites [17,18,54-56] for a weighted-reflectivity rule; [18] was not reachable. Chang et al. used XRD for the metallic fraction and obtained pc = 0.16 and t = 2.0 for their film [C-006].

**Alternatives.** Thin-film interference on sapphire, domain-shape dependent optical response and a probe depth or spot that differs from the current path can each make R_opt(p) nonlinear; nothing in the paper excludes them.

**Standard practice.** An independent phase fraction (imaging, XRD) or a calculated optical response for the film stack (P-9).

**Strongest reading.** Reflectivity is a monotonic proxy for metallic fraction with the end points fixed by definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1b, Fig. S9; C-006
- **Would settle it:** Calibrate reflectivity against imaged or XRD phase fraction on this film, or compute R_opt(p) for the 40 nm film on sapphire and redo Figs. 2-3.
- **Summary:** Linear reflectivity-to-p mapping is assumed and not tested; every sigma(p) result depends on it.

### A-03: Conductivity ratio

**Check.** Read from Fig. 1a: 17.3 ohm / 3.7e4 ohm = 4.7e-4. This is the end-point ratio; its temperature dependence is assumed away. For an assumed activation energy of 0.15-0.35 eV the insulating conductivity would change by a factor of 1.9-4.3 between 330 and 374 K (calculation, assumed Ea), a caveat for the normalized curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 17 ohm over 37 kohm gives 4.7e-4.

### A-04: Rate-dependent hysteresis in sigma(p)

**Claim (verbatim).** "The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling." (Abstract)

**Internal evidence.** Fig. 2a,b: the split pc2 - pc1 grows from 0.03 at 1 K/min to 0.17 at 15 K/min. This verdict covers the plotted relation only; the words 'nucleation pathways' are judged in A-05.

**Literature.** No outside source needed.

**Alternatives.** See A-05: if the delay hypothesis there is right, most of the plotted gap is between the two channels, not in the film.

**Standard practice.** Repeat cycles are not reported (P-7); optional for the trend, which is monotonic over seven rates.

**Strongest reading.** The measured sigma-versus-p relation depends on sweep rate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c-e, Fig. 2a
- **Summary:** The heating-cooling gap in sigma(p) grows with sweep rate as plotted.

### A-05: Rate dependence attributed to nucleation pathway

**Claim (verbatim).** "The sweep rate dependence is a manifestation of a change in the phase nucleation pathway across the transition." (pp. 2-3, below Fig. 2; Abstract)

**Internal evidence.** From Fig. 1a, the R(T) loop (at 300 ohm) widens from 7.3 K at 1 K/min to 9.3 K at 15 K/min; from Fig. 1b the reflectivity loop (at 0.5) widens from 6.9 to 7.4 K. At R = 100-3000 ohm the R widening is 2.0-2.2 K; at reflectivity 0.3-0.8 the optical widening is 0.2-0.7 K. A fit to Fig. 2b gives pc2 - pc1 = 0.022 + 0.0099 × rate (per K/min), residuals below 0.002.

**Literature.** No source is cited for the attribution itself. The paper calls a small rate-dependent change of loop width "well-known" [6,13] (pp. 1-2). That accounts for a widening common to both probes of one film, not for resistance widening several times more than reflectivity.

**Alternatives (hypothesis).** A relative delay tau between the two channels (lock-in filtering, or thermal lag between the probed spot and the current path) shifts the resistance against p by ±tau × rate on heating and cooling. Half of the differential widening, about 0.8 K, over (15-1) K/min = 0.23 K/s gives tau ≈ 3.5 s (range about 3-4 s from the reading spread). This predicts a split linear in rate, as seen, with about the right slope: 2 × 3.5 s / 60 × dp/dT (about 0.08 per K, Fig. 1b) ≈ 0.009 per K/min. It also leaves Eq. 2 intact where the shift in p is the same at mirrored points: if the slow-ramp curve F obeys F(p)F(1-p) = h, then F(p-d) F(1-p+d) = h for any shift d. Lock-in time constants are not given. A true difference in the way bulk transport and surface optics follow the transition would also fit; the paper does not distinguish them.

**Standard practice.** A time-shift or time-constant test, and extrapolation to zero rate (P-8).

**Strongest reading.** The R-versus-reflectivity relation changes with rate by an amount whose origin is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,b, Fig. 2a,b
- **Would settle it:** Publish lock-in time constants and time stamps; repeat a ramp with swapped or shortened time constants, or stop the ramp mid-transition; test whether one constant time shift removes the rate dependence.
- **Summary:** A delay of a few seconds between resistance and reflectivity reproduces the rate dependence; the paper does not exclude it.

### A-06: dc regime

**Check.** A 9 Hz excitation is far below any electronic relaxation expected here. It does not address the settling time of the detection (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At 9 Hz the electrical response is quasi-dc; this does not address channel delay.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
