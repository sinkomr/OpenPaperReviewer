# Group E: Ti-doped control

### E-01: Ti doping removes long-range CDW

**Check.** S13b shows no resistance kink to 200 K for one Ti device, while pristine R(T) curves show a kink. Yang et al. find long-range CDW signatures absent at higher Ti content but short-range stripe order persisting (C-007). Ref. [55] was not opened (C-008). The claim as worded says long-range only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S13b; C-007
- **Summary:** Long-range CDW is absent at this doping.

### E-02: No SDE in Ti-doped devices

**Check.** S13 (oxidized) and S14 (etched) show overlapping forward and backward curves; S14 gives five sweeps and one slow sweep, with a bound of about 0.1%. The device labels disagree with the captions (panels say Device 19, #20 and 20; captions say 15 and 16). Measurement temperature of the dV/dI sweeps is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S13, S14
- **Summary:** Two Ti devices show reciprocal sweeps.

### E-03: TRS breaking is tied to CDW order

**Claim (verbatim).** "The result therefore identifies the time-reversal symmetry breaking relevant to the superconducting diode effect as related to the CDW-related electronic orders of the normal states" (Results p.6; Abstract; Discussion p.8)

**Internal evidence.** Two Ti-doped devices. They differ from the CsV3Sb5 devices in more than CDW order: for the oxidized Device 15 a transition near 1.5 K against 3 to 4 K and a critical current near 10 uA (S13); for the etched Device 16 (about 90 uA, no R(T) shown) switching that reproduces from sweep to sweep (S14). Sweep-to-sweep scatter, the source of the zero-field asymmetry, is absent altogether, so the control does not isolate the sign-carrying ingredient. Temperature relative to Tc is not given.

**Literature.** Short-range CDW order persists in Ti-substituted CsV3Sb5 beyond the suppression of long-range order, and Ti also changes the superconducting gap structure (C-007); the Tc reported there for highly substituted bulk crystals (up to 3.7 K at x = 0.27) is well above that of Device 15. So neither 'CDW removed' nor 'only CDW changed' holds.

**Alternatives.** The authors' best point is Device 16: etched, swept at 0.05 uA/s, sharp and reproducible, unlike the CsV3Sb5 etched devices. It is one device, and different disorder, gap, Tc, reduced temperature or switching regime can each remove stochastic switching with no statement about CDW order.

**Standard practice.** A control should change one variable and be matched in T/Tc, geometry and switching regime (P-15), with more than two devices.

**Strongest reading.** Two heavily Ti-substituted devices show no forward/backward difference.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Figs. S13, S14, p.6-8; C-007
- **Would settle it:** Doping or pressure series with switching distributions at matched T/Tc, tracking the mean asymmetry against CDW order.
- **Summary:** The control is confounded and the effect it controls is not established.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
