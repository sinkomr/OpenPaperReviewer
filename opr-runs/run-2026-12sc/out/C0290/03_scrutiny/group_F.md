### F-01: Photon loss dominates SPAM infidelity

**Check.** No error budget is given. In Fig. 2D the |0⟩ errors (median 5×10^-3, mean 1.3×10^-2), which have no photon to lose, are a sizeable fraction of the |1⟩ errors (2.4×10^-2, 4.0×10^-2), and preparation Landau-Zener errors are not separated (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D, Appendix C
- **Would settle it:** A per-device budget from Γ1(α) and ramp-time dependence.
- **Summary:** The dominance of loss is argued from estimates, not measured across the devices.

### F-02: Dielectric-loss floor of 1E-3

**Check.** Calculation: Q = 2×10^5 at 5 GHz gives T1 = Q/(2πf) ≈ 6 µs and 10 ns/T1 ≈ 1.6×10^-3, so the arithmetic is consistent. The Q data and distribution behind 'around 200k' and 'median' are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix C
- **Would settle it:** The distribution of FQ quality factors.
- **Summary:** The arithmetic holds; the Q measurements are not shown.

### F-03: TLS infidelity estimate

**Check.** Derivation: for coupling g (Hz) and sweep rate ν (Hz/s), Landau-Zener transfer is 1 - exp(-2π(h g)^2/(ħ h ν)) = 1 - exp(-4π^2 g^2/ν). Appendix C writes π^2 g^2/ν, which is right only if g is the full splitting. Its 10 MHz → 10^-3 implies ν ≈ 1 GHz/ns, and the standard form then gives about 4×10^-3 (P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix C; derivation in this block
- **Would settle it:** A definition of g and the value of ν.
- **Summary:** The order of magnitude holds; a factor of four depends on an undefined g.

### F-04: TLS density in line with literature

**Check.** Martinis et al. report a fitted density parameter of 0.5 per µm^2 per GHz [C-008], 2.3 times the paper's 0.22. Zanuz et al. fit defect density per GHz against junction area with slopes of 8.5 per µm^2 per GHz (splittings g/2π ≥ 0.5 MHz) down to 3.3 at their highest counting threshold [C-009]. Taking the paper's σ as σ ln(g_max/g_min), with g_max of 74-300 MHz, gives about 0.9-1.4, several times lower. Processes and counting methods differ. The paper's own junction study is not shown or cited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix C; C-008, C-009
- **Would settle it:** The junction study data and the areas used.
- **Summary:** Lower than two published values by a factor of two or more; the paper's own measurement is not shown.

### F-05: Decay peaks are strongly coupled TLS

**Check.** Fig. S3 shows a few-fold to tenfold peaks between α = 0.5 and 0.7 Φ0. TLS are a likely cause, but no anticrossing, time or field dependence identifies them, and the >5 MHz coupling estimate has no shown method (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** Swap spectroscopy resolving each peak's coupling.
- **Summary:** The attribution is plausible but not tested.

### F-06: Simulated S-curve without fitting

**Check.** Fig. S2A data and simulation overlap, including shoulders near 0.09 and 0.91. Check: at 130 mK and 6.77 GHz, hf/kT ≈ 2.50 and the thermal excited fraction e^(-2.50) ≈ 0.082, matching the shoulder height within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2A
- **Summary:** The simulation and an independent Boltzmann estimate agree with the data.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
