# Group D

### D-01: Constant damping run

**Check.** Fig. 4a red curve: zero to 0.75 mA then rising to 0.08 at 1.5 mA, with no turnover. 'Weak change' below 0.75 mA means none visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 4a.

### D-02: Current-dependent damping reproduces BLS

**Claim (verbatim).** "The resulting m⊥,rms shown by the blue curve in Fig. 4 (a) reproduces the non-monotonic current dependence observed experimentally and agrees well with the BLS measurement of the propagating magnon mode in Fig. 3 (d)." (p. 10)

**Internal evidence.** Both curves have a maximum (0.85 against 0.75 mA). The shapes differ: relative to its maximum, the simulation is about 9 % at 0.4 mA and 83 % at 1.0 mA; the BLS amplitude is 23 % and 57 %. BLS intensity scales roughly as m^2 while m_rms is plotted, and no overlay or conversion is given. The blue values (up to 3.2e-7) are about 1e5 times below the constant-damping run, and no noise floor or convergence test is given.

**Literature.** MuMax3 noise floor, for context only [C-009].

**Alternatives.** Speculation, not relied on: numerical effects in a signal this small. Small size alone does not show it: small transverse components keep their relative precision in floating point, the MuMax3 paper puts its single-precision FFT field noise near 1e-8 of saturation in its test [C-009], and the blue curve is smooth.

**Standard practice.** P-11 not met.

**Strongest reading.** A damping that grows quadratically with current can produce a maximum; agreement with BLS is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Fig. 3d; C-009
- **Would settle it:** the parameters and noise floor of the run, and an overlay of m^2 on the BLS data.
- **Summary:** Both have a maximum; agreement is only qualitative in position and shape.

### D-03: Linear term rejected

**Check.** No run with a linear or mixed correction is shown. Would settle it: those runs. Basis: paper: p. 10.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Summary:** Asserted; no data shown.

### D-04: Simulated nonlocal turnover

**Check.** Fig. 4b blue points rise to about 17 ± 5 % at 0.8-0.9 mA and fall to about -1 % at 1.2 mA, so a turnover is visible. The fitted curve peaks near 0.83 mA, not 0.9. The kink at 0.6 mA is built into the piecewise fit; the fit details are in the missing supplement. Would settle it: the Section II fits. Basis: paper: Fig. 4b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Turnover present; its quoted current differs from the plotted fit.

### D-05: Eq. 1 described as amplitude-dependent

**Claim (verbatim).** "Note that this expression phenomenologically represents amplitude-dependent losses, not an intrinsic current dependence of the Gilbert damping." (p. 10)

**Internal evidence.** Eq. 1 makes α a function of gate current alone; no precession amplitude enters. It is switched on at a chosen I_th = 0.6 mA with a chosen α2.

**Literature.** An amplitude-dependent term would be written in terms of the oscillator power (cited ref 37, not opened).

**Alternatives.** The intent may be a proxy for amplitude; the model cannot test that.

**Standard practice.** P-11.

**Strongest reading.** The model is a current-dependent damping introduced by hand.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Would settle it:** a run with damping depending on local precession amplitude.
- **Summary:** The term depends on current, not amplitude.

### D-06: Response reproduced only with the added damping

**Claim (verbatim).** "Micromagnetic simulations reproduce the observed nonmonotonic gate response only when an amplitude-dependent effective damping is included" (Abstract)

**Internal evidence.** Two cases were run: constant α (no turnover) and current-dependent α (turnover). The simulated gain is about 13 % (fit; points up to 17 ± 5 %) near 0.83 mA, against a measured 66-68 % on a plateau at 0.85-1.10 mA. α0 = 0.0015 is used although a Pt-covered LAFO film of related composition has 4.2e-3 [C-003]. Calculation on assumptions: (i) the compensation current is proportional to α, (ii) Eq. 1 applies wherever compensation would occur, (iii) the constant-α onset in Fig. 4a (between 0.75 and 0.80 mA, taken as 0.775) is the threshold at α0. Then the threshold under Eq. 1 is 0.775·(1 + 4 z²) mA with z = I - 0.6 in mA; it stays at least 0.09 mA above I at every I (0.90 mA at I = 0.8 mA), and this holds for any α0 threshold above 0.69 mA. If so, the damped run never reaches compensation. Consistent with this, the blue curve never shows the jump of the red one. The paper shows no under-gate simulated spectrum, so this is not a direct observation.

**Literature.** Heating-driven collapse of transport is reported [C-008] and was not simulated.

**Alternatives.** Speculation: a temperature rise lowering M_s (with α constant) is untested and might also give a turnover.

**Standard practice.** P-3, P-11 not met: two hand-chosen models, one with a free parameter set to produce the turnover.

**Strongest reading.** Of the two models tried, only the one with damping raised by hand above 0.6 mA turns over; this is a demonstration that extra current-dependent loss can do it, not that it must.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; Fig. 4; C-003
- **Would settle it:** runs with heating (M_s(T)) and with amplitude-dependent damping, against the same data.
- **Summary:** Shows that one hand-tuned term can give a turnover, not that it is required.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
