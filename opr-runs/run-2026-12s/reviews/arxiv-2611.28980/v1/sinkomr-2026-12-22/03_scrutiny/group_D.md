# Group D: Resonance positions

### D-01: Steps near Delta/5 and Delta/6

**Claim (verbatim).** "Reducing the pump frequency to still lower photon energies produces analogous step-like features in n near ∆/5 and ∆/6, driving the system further into the tunneling regime (Fig. 3d, g)." (p. 4, Fig. 3d,g)

**Check.** Fig. 3d,g and Fig. S10c,d show the yield rising from a floor between 0.40-0.415 eV and 0.34-0.36 eV. Each is a single scan at one field with few points and no error bars; the field calibration across MIR energies is not described (P-10). Whether this is deep in the tunneling regime is judged in C-01 and C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both scans show a clear rise over a flat floor.

### D-02: Resonances blue-shifted

**Claim (verbatim).** "all the multiphoton-like resonances observed in the γK < 1 regime are systematically blue-shifted relative to the exact integer fractions of the equilibrium bandgap (Fig. 3a, d, g)." (p. 4, Fig. 3a,d,g)

**Check.** Half heights read from the panels: about 0.675, 0.41 and 0.358 eV against 0.60, 0.36 and 0.30 eV for Delta/3, /5, /6. The shift is positive for Delta anywhere near 1.8-1.87 eV. Delta is an optical onset given as about 1.8 eV [C-004], so the size of the shift carries that uncertainty. No four-photon scan is shown (the sources leave 0.42-0.56 eV uncovered), so "all" means three.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The three observed rises lie above 1.8 eV/N.

### D-03: Ponderomotive origin

**Claim (verbatim).** "This shift arises from the ponderomotive energy Ep acquired by electrons and holes in a strong electromagnetic field" (p. 4; abstract)

**Check.** E_p is proportional to E^2/omega^2, yet each step is measured at one field, so the scaling with field is not tested. Taking the start of each rise as the threshold (about 0.62-0.65, 0.40 and 0.35 eV), the shifts above 1.8 eV/N are compatible with E_p/N = 18, 41 and 52 meV (recomputed E_p 54, 208, 308 meV), and the two-photon onset sits at Delta/2, where E_p is negligible. Half heights (about 0.675, 0.41, 0.358 eV) would give 75, 50, 58 meV. The agreement therefore depends on the threshold criterion, on Delta (given as about 1.8 eV [C-004]), on b-axis DFT masses and on E_int = E/2. SI Sec. 11 shows the shift in a toy Keldysh model, which is theory, not a test on these data. Established: the shifts are compatible in size with E_p; their ponderomotive origin is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3a,d,g
- **Would settle it:** Each step measured at two or more fields: the position should move as E^2.
- **Summary:** Shifts are compatible in size with E_p, but the field dependence that would identify it was not measured.

### D-04: Quantitative threshold agreement

**Claim (verbatim).** "in quantitative agreement with the experimentally observed thresholds." (p. 5)

**Check.** Predicted 0.618, 0.402, 0.352 eV (recomputed, agrees). SI Sec. 6 gives observed steps near 0.62, 0.4 and 0.35 eV, matching the onsets in Fig. 3, the natural reading of a threshold, although at N = 3 the yield is still low at 0.625 eV and rises mainly above 0.65 eV. No threshold criterion or uncertainty on Delta, m*, E or the thresholds is given. A stated criterion with uncertainties would leave the conclusion standing at the roughly 30 meV level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,d,g
- **Would settle it:** A stated threshold definition with uncertainties, applied also to Fig. 2e.
- **Summary:** Predictions match the onsets of the rises within about 30 meV, but no criterion or uncertainties are given.

### D-05: Temperature data support the assignment

**Claim (verbatim).** "Detailed resonance analysis and temperature-dependent measurements across TN supporting this assignment are presented in Supplementary Text S6." (p. 5; SI Sec. 6)

**Check.** Fig. S13 follows the amplitude at 0.38 eV, 18 MV/cm from 80 to 290 K. It shows the response does not require magnetic order; it does not locate any threshold. The SI itself draws only that narrower conclusion for the measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 6
- **Would settle it:** Photon-energy scan above T_N.
- **Summary:** The temperature series is at one photon energy and field and cannot test a resonance position.

### D-06: Signal persists above T_N

**Check.** Fig. S13b shows a gradual decline (about 0.18 to 0.13 a.u.) with no jump. Error bars are large above 260 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No step at T_N within large error bars.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
