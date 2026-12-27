# Group A: Platform, calibration and Fermi-level scale

### A-01: Doping of the patterned sample

**Claim (verbatim).** "the corresponding data cluster close to the iso-doping line of (9.5 ± 0.7) × 1012 cm−2 , with an average tensile strain of (0.18 ± 0.05)%" (Results, p. 6; Fig. 1b; Fig. S1)

**Internal evidence.** Fig. S1a,c show w_G of about 1585-1589 cm^-1 on a map with a stated decomposition (S3.2).

**Literature.** No outside source used for this comparison.

**Alternatives.** The two calibrations may differ in reference frequency or strain handling. Eq. 1 with the 1581.6 cm^-1 origin of Fig. S1c gives, for 1587 cm^-1, E_F = 5.4/42 = 0.13 eV, and n = (E_F/(hbar v_F))^2/pi with hbar v_F = 0.658 eV nm (v_F = 1e6 m/s) = 1.2e12 cm^-2, not 9.5e12. Conversely 9.5e12 gives E_F = 0.36 eV and a 15 cm^-1 shift. The doping lines of Fig. S2 are spaced about 6.8 cm^-1 per 1e13 cm^-2.

**Standard practice.** The paper should reconcile the two scales it uses (P-28). The gated data do not use this map value.

**Strongest reading.** The mapped sample is doped and strained relative to the reference point; the size of the density depends on a calibration not reconciled with Eq. 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. 1, Fig. S1c, Fig. S2
- **Would settle it:** State the G-shift per carrier used in the correlation analysis and compare it with Eq. 1 on the same data.
- **Summary:** The strain-doping map is shown, but the density disagrees about eightfold with what Eq. 1 gives for the mapped G positions.

### A-02: Anti-Stokes signal detected

**Check.** Fig. 1c shows a peak at about -1583 cm^-1 above scatter, drawn twenty times enlarged; the shaded uncertainty is wide but the points define the peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c shows a fitted anti-Stokes G peak above the baseline.

### A-03: Response calibration

**Check.** S2.1 describes the lamp calibration and overlap scaling. The Si mode gives about 300-315 K (Fig. 3a), an independent check of the chain at +/-520 cm^-1; it checks the wider +/-1582 cm^-1 span only indirectly. No calibration curve is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A white-light correction is described, and the Si ratio giving about 305 K checks it near 520 cm-1.

### A-04: Fermi level from G shift

**Claim (verbatim).** "The latter was inferred from the G-band shift using the linear approximation given in Eq. 1." (Results, p. 7; Eq. 1)

**Internal evidence.** Eq. 1 sets the x axis of Figs 2-4 and S6-S7. No uncertainty is given, and strain (Fig. S2 shows positions varying about the isostrain line) also moves w_G.

**Literature.** Ref. 28 could not be opened [C-001]. Calculations for the G frequency against doping show a logarithmic anomaly at |E_F| = hbar w/2, so the shift is not linear there [C-002].

**Alternatives.** Charge inhomogeneity, thermal broadening and strain can each distort the scale below about 100 meV.

**Standard practice.** A capacitance or voltage-based cross-check would normally accompany the low-E_F points (P-27).

**Strongest reading.** A monotonic E_F proxy, reliable in order of magnitude above about 150 meV. The trends survive plotting against voltage; positions of features in meV do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: Eq. 1
- **Would settle it:** Plot the same data against V_G and give E_F from the gate capacitance as a cross-check.
- **Summary:** The linear relation is usable far from neutrality, but not near it or near hbar w/2, and it was not reconciled with the 2D-G calibration.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
