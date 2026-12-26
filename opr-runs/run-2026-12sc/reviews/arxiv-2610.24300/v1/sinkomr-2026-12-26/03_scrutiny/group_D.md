# Phase 3: Group D, parasitic microwave loading

### D-01: Analytic leakage estimate

**Check.** [12] could not be reached (see its reference file). The statement is motivation; the paper measures a bound itself.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV
- **Would settle it:** The page of the thesis, or the circuit calculation.
- **Summary:** The cited thesis could not be opened in this run.

### D-02: Phase effect removed with normal-state data

**Claim (verbatim).** "We calibrated this out using measurements taken with the TES biased above its superconducting transition" (Sec. IV, p. 4; Fig. 5 left)

**Internal evidence.** In the normal state dI/dP is about zero, so shifts there come from the readout. Fig. 5 left shows the in-transition and normal points agreeing within their bars at all five settings.

**Alternatives.** A phase shift that depends on the signal current would not cancel; nothing tests this, and the agreement gives no sign of it.

**Standard practice.** A sound null measurement (P-3).

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5 left
- **Summary:** A normal TES has no power response, and the two data sets follow the same curve.

### D-03: Conversion from current to power

**Claim (verbatim).** "converting to power assuming the TES responsivity follows the standard DC relation dI/dP = −1/(I(R − Rp − Rsh))" (Sec. IV, p. 4)

**Internal evidence.** I, R and the device are not stated. Ratios of the Fig. 5 error bars imply about 50 fW per µA (±0.005-0.014 µA against ±0.24-0.69 fW; calculation).

**Literature.** Watkins [C-010] derives the full power-to-current function; the quoted form is its large-loop-gain, DC, low-β limit.

**Alternatives.** At finite loop gain L the magnitude of dI/dP is smaller, so the same ΔI means more power: a fraction (R_L + R(1+β))/(L (R − R_L)) more (from Eq. (2.35) of [C-010] at zero frequency). For R = 60 mΩ, R_L = 10 mΩ, β = 0 this is 14% at L = 10. Also, a positive ΔI (in transition minus normal) is plotted as positive ΔP, although the stated dI/dP is negative; the sign convention is not given.

**Strongest reading.** A first-order conversion, good to perhaps tens of percent if the loop gain is high.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; paper: Sec. IV; Fig. 5
- **Would settle it:** Bias current, resistance and measured loop gain (or an IV-derived responsivity).
- **Summary:** The relation is the large-loop-gain limit; I, R and the loop gain are not given.

### D-04: No power change seen over the sweep

**Claim (verbatim).** "We see no evidence of a changing power due to this attenuation sweep, with uncertainties of ≈1 fW" (Sec. IV, p. 4; Fig. 5 right)

**Internal evidence.** Read from Fig. 5 right, the points are 0.04 to 0.25 fW with bars of 0.24 to 0.69 fW. The difference between the highest and lowest tone power is 0.05 ± 0.88 fW (calculation, bars taken as independent).

**Alternatives.** A load that does not change with tone power would be invisible; the claim is limited to the sweep.

**Standard practice.** The meaning of the bars is not stated (P-2).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5 right
- **Summary:** All five points are consistent with zero and with each other.

### D-05: Readout parasitic load bounded below 1 fW

**Claim (verbatim).** "bound the readout’s contribution to the parasitic TES background load to <1 fW" (Abstract, p. 1)

**Internal evidence.** Sec. IV: one QET channel at 0.1 R_N, with the tone swept over 20 dB. Refitting the five plotted points as offset plus a term linear in tone power gives 0.03 ± 0.59 fW at -75 dBm, a one-sided 95% limit of about 1.0 fW if the bars are 1σ (calculation). Point by point, the highest minus lowest tone power gives a limit of about 1.5 fW. So <1 fW holds only with the linearity assumption and marginally; finite loop gain would raise it by perhaps tens of percent (D-03).

**Literature.** No outside source bears on the number.

**Alternatives.** The sweep does not test load that does not scale with the varied attenuator: flux-ramp line, bias lines, amplifier noise or other tones. Only one channel was measured, and the paper says the twisted pair may be filtering the tones.

**Standard practice.** State the confidence level, the channel, and a second device or a filtered comparison (P-2, P-3, P-5).

**Strongest reading.** In this wiring, the load on one QET channel that follows its probe-tone power is consistent with zero and is at most about 1 fW.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 5 right; Sec. V
- **Would settle it:** The stated confidence level with a model fit, repeated on several channels with all tones on, with lower-noise baselines.
- **Summary:** Shown for the tone-power-dependent load on one QET channel, at a confidence level that is not stated.

### D-06: Leakage sufficiently small in this setup

**Claim (verbatim).** "the total RF leakage-induced loading on the TESs is sufficiently small in our current setup" (Sec. V, p. 4)

**Internal evidence.** Sec. IV calls fW leakage problematic for envisioned ≲fW sensors, and the bound is about 1 fW on one channel.

**Strongest reading.** Not the dominant load in the present setup.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV (≲fW sensors); Fig. 5
- **Would settle it:** A bound several times below the saturation power of the target sensor.
- **Summary:** Small against a 10-100 fW background, not shown small against the ≲fW sensors named as the goal.

### D-07: Uncertainty set by the pulse rate

**Check.** In-transition bars are several times the normal-state ones. TES intrinsic noise also appears only in transition; the paper gives no noise budget to separate the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 left
- **Summary:** Bars are much larger in transition, where pulses register, than in the normal state.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
