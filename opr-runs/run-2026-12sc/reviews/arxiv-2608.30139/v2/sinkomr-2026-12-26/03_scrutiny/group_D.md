# Group D: Critical field and coherence length

### D-01: Slope 0.22 T/K

**Check.** A least-squares line through the four points read from Fig. 3 gives -0.220 T/K. No uncertainty or onset criterion is stated (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the figure.

### D-02: WHH estimate

**Check.** 0.69 × 0.22 T/K × 91 K = 13.8 T. The formula as printed has μ0Hc2(T) on the left where μ0Hc2(0) is meant. The data cover only T/Tc ≥ 0.76.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic correct for the stated model.

### D-03: GL fit 11.2 T

**Check.** At 69.5 K, 4.8 T / (1 - (69.5/91)²) = 11.5 T, consistent with the fitted 11.2 T. The expression is an empirical interpolation, and "μ0Hc2(0) data" should read μ0Hc2(T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit reproduced; comparable to 13.8 T.

### D-04: Coherence length 54 Å

**Claim (verbatim).** "Analysis of the SC behavior at magnetic fields yielded a Ginzburg Landau (GL) coherence length of approximately ξ ~ 54 Å." (Abstract)

**Internal evidence.** ξ = [2.067×10⁻¹⁵ Wb / (2π × 11.2 T)]^½ = 5.42×10⁻⁹ m = 54 Å. With the WHH value 13.8 T it is 49 Å. Unit printed as "Web" for Wb.

**Literature.** Extrapolating Hc2 from fields far below Hc2(0) is common in hydride work [C-004].

**Alternatives.** The model choice moves ξ by about 10 %. It describes the 91 K onset of Cell #1, so it inherits the reservation on B-04: if that onset is superconducting, the estimate follows.

**Standard practice.** An uncertainty or model range would be normal (P-11); "approximately" signals an estimate.

**Strongest reading.** As written, as an estimate for the onset in Cell #1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct estimate, model dependent at about 10 %.

### D-05: Orbital limit dominates

**Check.** 1.86 × 91 = 169 T, far above 11-14 T, so orbital pair breaking sets the limit under these estimates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the two numbers.

### D-06: Cell #2 slope 0.31 T/K

**Claim (verbatim).** "Figure 4(b) plots the upper critical magnetic field as a function of temperature for sample Cell #2. The data can be well described by a linear fit, yielding a slope of -0.31 T/K." (Results)

**Internal evidence.** A least-squares line through the six points gives -0.315 T/K; the zero-field point lies below the line. The points are the onsets of the weak feature of C-02, not of the main transition. The half-value of the main drop moves about 3.7 K/T (Fig. 4a), roughly 0.27 T/K.

**Alternatives.** Onset scatter from spikes of comparable size to the feature (Fig. 4a inset).

**Standard practice.** State the criterion (P-9).

**Strongest reading.** The 82 K feature shifts at about 0.3 T/K; this is not the Hc2 of the bulk of the cell's transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Hc2(T) at 50 % and 90 % of normal resistance for the main drop.
- **Summary:** The fit is right but describes a weak onset feature.

### D-07: Pressure explains the slope difference

**Claim (verbatim).** "This phenomenon originates intrinsically from high-pressure effects. Applied compression broadens electronic bandwidths, suppressing both the Fermi-surface density of states N(EF) and the normal-state resistivity ρn." (Results)

**Internal evidence.** Two separately synthesized cells. Neither N(EF) nor ρn is measured: resistances are reported, without sample geometry (0.11 Ω and 0.49 Ω).

**Alternatives.** Different phases, composition or disorder between cells; different onset features (D-06). None excluded.

**Standard practice.** One sample at several pressures, or calculated N(EF) for one phase (P-10).

**Strongest reading.** The slopes differ; band broadening is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** Hc2 slope and resistivity on one sample at two pressures.
- **Summary:** An intrinsic pressure mechanism is asserted from two unlike samples.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
