# Phase 3: Group G, Poisson calibration (Appendix C)

### G-01: Poisson-based resolutions

**Claim (verbatim).** "The linear fits shown in Fig. 8 imply a resolution of (5.75 ± 0.09) eV in the film state and (2.80±0.05) eV in the bulk state, in substantial tension with the results of Sec. III B." (App. C, p. 8)

√3.32/0.971 × 3.06 = 5.74 eV and √3.70/2.103 × 3.06 = 2.80 eV reproduce. The eV axes of Fig. 8, however, correspond to about 3.43 and 1.59 eV/nA rather than 3.06/slope = 3.15 and 1.46, a 9 % mismatch (read from tick positions).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Fit values reproduce; the secondary axes are off by about 9 %.

### G-02: Tension from position dependence

**Claim (verbatim).** "We interpret this tension as resulting from the wet PPD’s unusually high position dependence and low phonon collection" (App. C, p. 8)

**Literature.** [45] shows position dependence with low collection inflates the slope; its intercept is the readout noise variance [C-004].

**Internal evidence.** Position dependence was not measured. Film and bulk have nearly the same pulse shapes and ECE, yet the inferred inflation is 10.2 and 21.3.

**Alternatives.** Fewer photons when wet gives the same means and variances to second order; a different noise level in the two data sets (G-03).

**Strongest reading.** A plausible explanation, given that the transferred calibration is right. The paper words it as an interpretation, marks the Fig. 8 values as incorrect (caption), and draws no abstract or Sec. V conclusion from it, so a caveat suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C; Fig. 8; C-004
- **Would settle it:** A position-resolved or independently flux-monitored calibration.
- **Summary:** Plausible but not isolated from other causes.

### G-03: Values of δ

**Claim (verbatim).** "we measure δ = 9.2 ± 0.1 for the film state and δ = 20.3 ± 0.2 for the bulk state" (App. C, p. 8)

**Recomputed.** 1.67/0.164 = 10.18 and 3.37/0.158 = 21.33, giving 9.2 and 20.3.

**Consistency.** The paper says resolutions should be low by 1 + δ. They are low by 69.8/5.75 = 12.1 and 75.5/2.80 = 27.0. Equivalently, converting the laser-off widths with the Fig. 4 gain gives noise variances of 4.7 and 5.9 nA², against Fig. 8 intercepts of 3.32 and 3.70 nA²; some Fig. 8 points with signal lie below the laser-off variance, which added signal cannot produce if the noise is the same. The digitized 61 eV widths (about 74 and 90 eV) agree with the Fig. 8 lines and not with laser-off noise plus a linear term (82 and 98 eV).

**Strongest reading.** δ as a ratio of two ECE estimates, conditional on the Fig. 4 calibration; the uncertainties are statistical only and the noise mismatch is unexplained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 8
- **Would settle it:** Laser-off variance for the Fig. 8 data sets, processed identically.
- **Summary:** Ratios reproduce, but the noise levels behind the two methods disagree.

### G-04: Unambiguous demonstration

**Claim (verbatim).** "it serves as an unambiguous demonstration of the limits of Poisson-based calibration" (App. C, p. 8)

The two calibrations disagree by an order of magnitude, which is clearly shown. Which one is wrong rests on the assumption of unchanged photon number, physically likely (C-01) but unmonitored, so 'unambiguous' is stronger than the evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-02
- **Basis:** paper: III B; App. C
- **Would settle it:** A third calibration independent of both, such as an X-ray line or monitored flux.
- **Summary:** A clear disagreement, not an independently verified failure.

### G-05: Position dependence as a qubit advantage

**Claim (verbatim).** "This demonstration of increased position dependence is thus another potential advantage of immersing superconducting qubits in superfluid helium." (App. C, p. 8)

Position dependence is inferred rather than demonstrated (G-02), and its effect on spatially correlated qubit errors is not analysed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-02
- **Basis:** paper: App. C
- **Would settle it:** Spatially resolved phonon arrival measurement or simulation for a wetted qubit chip.
- **Summary:** Rests on an unmeasured property carried to another system.

## Group G summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
