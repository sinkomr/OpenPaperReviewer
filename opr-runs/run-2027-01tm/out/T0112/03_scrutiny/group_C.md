## Group C: FDTR measurement

### C-01: phase repeatability

**Check.** Fig. S4 overlays eight sweeps at 80 K that coincide at the quoted level, at one sample, position and temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Short-term repeatability is shown for one condition.

### C-02: uncertainty of relative changes

**Claim (verbatim).** "The relative trends are instead governed by the precision of repeated FDTR measurements and instrumental resolution, which yield a substantially smaller uncertainty (~1%)." (p. 9)

**Internal evidence.** Repeatability at fixed conditions is shown (C-01, three sweeps per point). Across temperature the fit also takes heat capacities, Au properties, bulk kappa and an anisotropy ratio that all vary with T (pp. 20-21). Their errors need not cancel between temperatures, and no propagation is shown. The authors reply that bulk properties vary smoothly with T (pp. 9-10) and the controls show no dip, which argues against smooth inputs making a sharp feature; scatter and interpolation of the measured inputs are still not given. The Bi-Sb heat capacity is cited to a general physics textbook (ref. 69; I did not open it). Fig. S5 gives sensitivity to G only. Spot size, absorbed power and laser heating are not stated.

**Literature.** Input heat capacity and spot size are major contributors to thermoreflectance uncertainty, and steady-state heating should be estimated [C-012].

**Alternatives.** Percent-level structure in G(T) could come from structure or scatter in the fixed inputs, refocusing, or heating.

**Standard practice.** Sensitivity to every input and propagated errors (P-10, P-11).

**Strongest reading.** Point-to-point precision at fixed conditions of about 1%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: pp. 9, 20-21, Figs. S4-S5; C-012
- **Would settle it:** propagated G(T) and G(j) uncertainties including all inputs, and repeat cooldowns with realignment.
- **Summary:** Repeatability is shown; cancellation of input errors across temperature is not.

### C-03: sensitivity of the phase to G

**Claim (verbatim).** "The results confirmed that the phase retained appreciable sensitivity to G[001] across the full modulation frequency range, with particularly strong sensitivity at higher frequencies." (p. 21)

**Internal evidence.** Fig. S5 runs from about -3.8 at 0.5 MHz to +4.5 at 10 MHz and passes through zero near 3.4 MHz. Sensitivity is therefore near zero over part of the range, and its magnitude at the low end is nearly as large as at the high end.

**Literature.** Not needed.

**Alternatives.** None; this is a reading of the plot.

**Standard practice.** P-11.

**Strongest reading.** The phase is sensitive to G over most of the range, except around 3 to 4 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** a corrected sentence.
- **Summary:** The plotted sensitivity crosses zero inside the range.

### C-04: Joule heating

**Check.** I-V data give at most about 0.13 mW at 72 mA (Fig. S9); the current sweeps of Fig. 6 give a non-monotonic response that uniform I squared R heating would not produce. Laser heating is a separate matter (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bulk Joule power is small and cannot give a peaked response.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
