# Group A: Samples, film and basic measurements

### A-01: Film buried in the front-end-of-line

**Check.** Fig. 1 is a schematic and Ref. 8 (opened) shows the same TiN under doped polysilicon on shallow-trench isolation [C-002]. No cross-section image is given; for a commercial process this is ordinary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the layer description in the cited superinductor paper; process geometry is not independently shown.

### A-02: Cited superinductor work

**Check.** Ref. 8, read as arXiv v4, reports LK about 1.07 (0.94) nH per square and an integrated rf single-electron transistor [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 8 reports about 1 nH per square TiN superinductors reading out a quantum-dot circuit.

### A-03: Film parameters Tc, thickness, sheet resistance

**Claim (verbatim).** "The wires studied here have Tc = 1.2 K and an assumed film thickness t = 3 nm." (p. 2-3)

**Internal evidence.** Neither an R(T) curve nor the criterion for Tc is shown, and the poly-resistor variant is not named. R_sq = 492 ohm/sq is likewise given without uncertainty or method. The thickness is openly an assumption.

**Literature.** The companion paper [C-002] studies two TiN variants, with Tc = 0.75 K and 1.1 K, and assumes t = 6 nm; the thesis analysis quoted in this paper assumes 5 nm. None gives 1.2 K. That preprint may concern other dies.

**Alternatives.** A different variant, die or Tc criterion would explain the difference; the paper does not say which applies.

**Standard practice.** R(T), the Tc definition and the device variant are normally given (P-27). Tc matters here because the fitted Ths is compared with it and the Tc-fixed alternative uses it (C-08).

**Strongest reading.** The wires are superconducting with a transition near 1.2 K; the fit of Ir(Tb) itself does not use Tc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002
- **Would settle it:** An R(T) curve of these two wires with the variant named, and a thickness from TEM or process data.
- **Summary:** Tc is stated without data or variant; the cited companion paper reports 0.75 K and 1.1 K and assumes 6 nm.

### A-04: Reproducibility of retrapping current

**Claim (verbatim).** "Ir is reproducible sweep to sweep. Isw is not" (p. 3)

**Internal evidence.** Asserted only. No sweep count, spread or distribution is given. The smooth Ir(Tb) data in Fig. 3, with steps of about 1.6 % (apparently the current resolution), are compatible with it but do not test sweep-to-sweep spread.

**Literature.** Retrapping is normally less stochastic than switching; this is not a substitute for numbers.

**Alternatives.** Current-step quantization could hide small scatter.

**Standard practice.** Number of sweeps and spread (P-20, P-3).

**Strongest reading.** Ir varies smoothly with Tb from point to point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Repeated-sweep histograms of Ir and Isw with the number of sweeps and the current step.
- **Summary:** No repeat-sweep statistics are shown.

### A-05: Strong hysteresis sustaining a normal hot spot

**Claim (verbatim).** "The wires are strongly hysteretic, with switching-to-retrapping current ratios Isw /Ir of 7.4-9.8, sustaining a normal hot spot." (Abstract; Fig. 2)

**Internal evidence.** Ratios recompute: 1.065/0.109 = 9.77 and 1.615/0.219 = 7.37. The normal branch has slope close to R_sq l/W (49.2 and 24.6 kilohm), read from Fig. 2 to about 5 %, and stays near that value down to Ir, where the voltage collapses. So the normal domain covers most of the 50 um wire down to retrapping. The caption's single-trace Isw (1.055, 1.590 uA) differs from the plateau maxima and the caption says why.

**Literature.** Self-heating hysteresis of this kind is established (Ref. 20, not opened).

**Alternatives.** Phase-slip or proximity hysteresis would not give a normal branch at the full wire resistance.

**Standard practice.** Four-point measurement and both sweep directions are reported.

**Strongest reading.** As written. The Isw values are maxima over an unstated number of sweeps at Tb <= 0.6 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; p. 3
- **Summary:** Fig. 2 shows the hysteresis; ratios and normal-branch resistance check out.

### A-06: Linear width scaling

**Check.** From the Fig. 3 markers scaled by the 0.15 K currents the mean ratio is 2.032 with sample standard deviation 0.034. The paper says correctly that it does not discriminate between the models.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the vector markers: 2.032 with standard deviation 0.034.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
