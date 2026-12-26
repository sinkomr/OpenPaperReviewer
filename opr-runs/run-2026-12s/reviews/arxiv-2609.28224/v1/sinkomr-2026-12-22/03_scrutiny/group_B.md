# Group B: Transmitted signal, processing and controls

### B-01: Gate-sensitive transmission

**Check.** The gate-dependent part is small beside the background but reproducible, and Fig. S13 removes it by depleting the mesa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d inset; paper: Fig. S13
- **Summary:** Gate dependence, removed by depleting the path, shows transmission through the 2DEG.

### B-02: Derivative removes background

**Check.** A gate-independent contribution cancels in a gate derivative. Wu et al. use the same gate-modulation idea [C-001]. The derivative keeps only the gate-sensitive part, so it is not the full waveform.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S13c; C-001
- **Summary:** Gate-independent background cancels, as in published gate-modulation work.

### B-03: Depletion-gate control

**Check.** With V_D = -2.5 V no DC path exists and the dI/dV_L map shows no fringes, which excludes coupling that bypasses the 2DEG. It does not by itself say where along the path the fringes form (see C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S13b,c
- **Summary:** Fringes vanish when the mesa is pinched off, excluding bypass coupling.

### B-04: Pump-power dependence

**Check.** Fig. S14 shows the fringe amplitude falling from 2.2 to 1.2 mW.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S14
- **Summary:** Signal falls with pump power as expected for pulse-driven response.

### B-05: Cavity resonance

**Check.** The FFT ridge softens as V_D becomes more negative, as in [C-001]. The calculation needs a density 18% above nominal, which the text states. The cavity length used is not given, and Eq. (1) prints k in the denominator although Eq. (8) has the correct form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S12c; C-001
- **Summary:** Resonance softens with gate voltage as gated-plasmon theory and prior work show.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
