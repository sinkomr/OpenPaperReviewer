# Phase 3: Group E, Tight-binding simulation

### E-01: Qualitative agreement

**Check.** Deposited large-loss output, 2000 configurations: negative fraction 0.29 (ν = 1) and 0.35 (ν = 2); ν = 2 spin-up and mirrored spin-down agree within a few per cent in scale [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-011
- **Summary:** All three features are in the deposited simulation output.

### E-02: Simulated ν = 1 and ν = 2

**Claim (verbatim).** "As noted for the experiment, the distributions for ν = 1 and ν = 2 are nearly identical in this regime." (p. 5; Fig. 4d)

**Internal evidence.** Figure4allplot.m in the data deposit plots the ν = 1 histogram as plot(centers_up1*2, ...), while the ν = 2 histograms are not rescaled [C-010]. Redrawing the stored data with that factor matches the published panel (visual match of marker spacing and positions); without it ν = 1 lies well inside ν = 2 (figures/fig4d_scaling_check.png). Stored values: mean positive Peh 0.0228 (ν = 1) against 0.0291 (ν = 2), ratio 0.78 (0.71–0.87); mean negative 0.0075 against 0.0164, ratio 0.46 (0.39–0.54) [C-010], [C-011]. The arrays are identical to the large-loss files of the simulation deposit, whose own plotting.py applies no factor [C-011].

**Literature.** No outside source bears on it.

**Alternatives.** A physical normalization would need the paper to say so; the simulation outputs are already probabilities per incoming electron, and neither caption nor text mentions a factor.

**Standard practice.** State any rescaling on the axis and in the caption (P-5). (P-5, P-12)

**Strongest reading.** Simulated ν = 1 and ν = 2 are both bipolar, with ν = 1 narrower, especially on the hole side.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-010; C-011
- **Would settle it:** Replot Fig. 4d without the factor, or state and justify it.
- **Summary:** The plotted ν = 1 values are multiplied by 2; the stored values are narrower than ν = 2.

### E-03: Simulated correlation

**Check.** Recomputed r = 0.05 from the deposited ν = 2 output [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-011
- **Summary:** Simulated correlation is r = 0.05.

### E-04: Loss calibration

**Check.** The experiment reports only differences Pe − Ph. The stored simulation gives total outgoing weight 0.076 (ν = 2) and 0.026 (ν = 1) per incoming electron [C-011]; the paper gives no experimental value to set beside them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 18
- **Would settle it:** Tabulate the compared quantities.
- **Summary:** No survival probabilities, experimental or simulated, are given to compare.

### E-05: Simulation parameters

**Check.** The metadata of the files identical to the figure data give t_SC = 0.14 eV and mu_SC = 0.07 eV, so t̃ = 2.8/20 eV; transport_run.py sets scaling_factor = 20. The same metadata give delta_interface = 0.35 eV, drawn by the code as ±2.5 t̃ (text: ±3t̃), and alpha = 14 meV, a value the paper never states. The script's current defaults (zeeman = 7.5 meV, alpha = 7.5 meV) do not match the stored files (3.75 and 14 meV) [C-011].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 18; C-011
- **Would settle it:** Deposit the script and parameters that produced the plotted files and correct the text.
- **Summary:** The stored output behind the figures records a scale factor of 20, not 10.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: none
- Registry changes made in this phase: none
