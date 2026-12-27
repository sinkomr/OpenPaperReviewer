# Phase 3: Group C, NMR

### C-01: PFG diffusion coefficients

**Claim (verbatim).** "a rise in the Li+ self-diffusion coeﬀicient from 5.15 × 10-11 to 8.1 × 10-11 m2 s-1 near the transition temperature." (Abstract; Sec. 2.7)

**Internal evidence.** The numbers appear in the abstract, Sec. 2.7 and SI (dotted lines in Fig. S17) only. SI 1.3 says experiments 'were carried out at 10 °C', which is not near 75 °C. Sec. 2.6 calls them coefficients 'measured by NMR linewidth analysis', against PFG in the methods.

**Literature.** Not applicable.

**Alternatives.** The difference (×1.6) is what ordinary heating would give over a few tens of kelvin, so it cannot be tied to the transition without temperatures.

**Standard practice.** P-11: echo attenuation curves, temperatures, errors, and which composition.

**Strongest reading.** Two Li+ diffusion values of order 1e-10 m2/s were obtained at unstated conditions.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI 1.3, Sec. 2.7
- **Would settle it:** A D(T) plot across Tss with attenuation fits.
- **Summary:** The two values have no temperatures, data or uncertainties anywhere, and the methods give 10 °C for the diffusion runs.

### C-02: Static line shape change

**Claim (verbatim).** "Upon heating to ~72 °C, where the molecular crystal undergoes a solid–solid phase transition, the broad dipolar background is progressively averaged by lithium hopping, allowing the underlying quadrupolar interaction to emerge as a well-defined quadrupolar powder pattern (Figure 3d)." (Sec. 2.4, p. 10)

**Internal evidence.** Fig. 3d (3:1, 62 and 72 °C) and Fig. S5a show satellite shoulders only above the transition. S5a is captioned (Adpn)2LiI while the text calls it (Adpn)3LiI.

**Literature.** Motional narrowing of this kind is standard 7Li NMR.

**Alternatives.** A changed EFG in the new structure could produce resolved satellites even without faster hopping.

**Standard practice.** P-6: fit parameters for the simulation in Fig. S5b.

**Strongest reading.** The line shape changes at the transition in a way consistent with more motion and a more uniform environment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. S5a
- **Summary:** A quadrupolar pattern appears above the transition in both spectra series.

### C-03: T1 shortening

**Claim (verbatim).** "The enhanced mobility is also manifest in a reduction of the longitudinal relaxation time (T1 ≈ 14 s at 72 °C) of the broad component." (Sec. 2.4, p. 10)

**Internal evidence.** Text gives 26 s at 52 °C and 14 s at 72 °C; SI 1.3 says T1 was measured at 50 and 85 °C. The 5 s recycle delay of the static spectra is short against these T1 values.

**Literature.** None.

**Alternatives.** Temperature alone shortens T1 in this regime.

**Standard practice.** P-2.

**Strongest reading.** Two T1 values are quoted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 1.3
- **Would settle it:** Recovery curves at stated temperatures.
- **Summary:** No recovery curves are shown and the methods list 50 and 85 °C, not 52 and 72 °C.

### C-04: Grain-boundary population and jump rate

**Claim (verbatim).** "These results indicate that the solid-solid phase transition does not notably increase the concentration of Li+ within the grain boundaries but does substantially increase the Li+ jump rate." (Sec. 2.4, p. 10)

**Internal evidence.** SI Fig. S5 has panels (a)-(c) only. The jump-rate half rests on T2 (C-05).

**Literature.** None.

**Alternatives.** Intensity changes with T1 and T2 weighting in a CPMG train with a 5 s-scale delay.

**Standard practice.** P-6.

**Strongest reading.** T2 of the narrow component changes slope at the transition.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, SI 6
- **Would settle it:** Supply Fig. S5d with T2- and T1-corrected integrals.
- **Summary:** The integration data cited as Fig. S5d are not in the paper.

### C-05: T2 behaviour

**Claim (verbatim).** "At temperatures below the solid-solid phase transition, T2 values are nearly temperature independent. Above the transition, the T2 values show a strong correlation with temperature." (Sec. 2.4, p. 10; Fig. 3e)

**Internal evidence.** Read from Fig. 3e: 0.072 s at 22 °C to 0.108 s at 62 °C (0.9 ms/K, +50 %), then 0.145 to 0.21 s from 72 to 92 °C (3.3 ms/K).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-2: no error bars.

**Strongest reading.** The temperature dependence of T2 steepens about 3-4 fold across the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Error bars and two-segment fit.
- **Summary:** T2 already rises by about half below the transition; the slope steepens above it.

### C-06: Static and mobile environments

**Check.** The spectra show a broad component and a narrow central feature; the CPMG method isolates the latter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. S5
- **Summary:** Broad and narrow components are visible.

### C-07: NMR places the effect in boundaries

**Claim (verbatim).** "NMR spectroscopic studies of (Adpn)n LiI samples support the conclusion that the major effect of the thermal structural reorganization is to increase Li+ ion mobility within the grain boundaries." (Sec. 2.4, p. 9)

**Internal evidence.** The broad (grain) component also changes (C-02). Assigning the narrow line to boundaries rests on excess-Adpn behaviour and the earlier study. No amplitude comparison shows which change matters more for conduction.

**Literature.** The boundary picture follows the group's earlier work [C-001], [C-002].

**Alternatives.** Mobile defects in the grains.

**Standard practice.** P-7.

**Strongest reading.** The mobile 7Li species responds to the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3d, Fig. 3e
- **Would settle it:** Quantified populations and diffusion of each component on both sides of Tss.
- **Summary:** A mobility change in the narrow component is shown; that it is the major effect, rather than a change in grain channels, is not.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
