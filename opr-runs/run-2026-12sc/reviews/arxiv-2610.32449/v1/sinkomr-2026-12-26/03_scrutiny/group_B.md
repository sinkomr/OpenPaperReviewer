# Phase 3: Group B: Transport, magnetization and critical fields

### B-01: Tc and type-II

**Check.** Resistive onset 7.81 K, ZFC onset 7.51 K, a specific-heat jump, and κ ≈ 22 from two critical fields agree. The bulk transition is lower than the resistive onset (heat-capacity midpoint about 7.2 K), which the word onset allows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bulk type-II superconductivity is shown by three probes.

### B-02: disorder scattering

**Check.** ρ(10 K) ≈ 70 and ρ(300 K) ≈ 91 µΩ cm give RRR ≈ 1.3, so most of the resistivity is temperature independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** RRR recomputes and indicates strong static scattering.

### B-03: electron-phonon dominates transport

**Claim (verbatim).** "The BG model best fitted using n=3, showing that electron-phonon scattering dominates the normal state electrical transport on this sample" (p.5; Fig. 3a)

**Internal evidence.** The BG curve (Fig. 3a) follows the data over the whole range. But ρ0 ≈ 69 of ≈ 91 µΩ cm at 300 K, so static disorder, not phonons, dominates the resistivity. Fits with other n are not shown.

**Literature.** [50], [51] not opened.

**Alternatives.** Other n, or a parallel-resistor or s–d form, may fit as well given scatter of about ±1.5 µΩ cm.

**Standard practice.** Show residuals for n = 2, 3, 5 (P-8).

**Strongest reading.** Phonon scattering can account for the temperature-dependent part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Residuals for alternative n.
- **Summary:** Phonons describe the T-dependence; disorder dominates the total.

### B-04: Hc2(0) = 7.14 T

**Claim (verbatim).** "The estimated upper critical field µ0 Hc2 (0) is 7.14 T by extrapolating the GL fit." (p.6; Fig. 4c; Conclusion)

**Internal evidence.** Data reach t ≈ 0.33 (about 5.5 T), so Hc2(0) is an extrapolation. The GL form (Eq. 3) is an empirical interpolation here and passes above the lowest-temperature point (at t = 0.33 it gives 5.74 T against ≈5.5 T read). The same data give 5.61 and 6.43 T by WHH, and the orbital estimate from the quoted slope is 0.693×1.11×7.7 = 5.92 T. The conclusion quotes ±0.08 T and Table II ±0.09 T, which can only be fit errors. Fig. 4b shows fields only to 5 T, while Fig. 4c has a point at about 5.5 T.

**Literature.** The paper's own WHH analysis disagrees with its adopted value.

**Alternatives.** Model choice accounts for a spread of about 1.5 T; the criterion (midpoint, onset) is not stated.

**Standard practice.** Quote a model range and criterion; show the 5.5 T trace (P-9).

**Strongest reading.** Hc2(0) is about 6–7 T by extrapolation from data down to t ≈ 0.33.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; p.6-8
- **Would settle it:** Measurement to lower temperature or higher field.
- **Summary:** The ±0.08 T omits a model spread from 5.6 to 7.1 T.

### B-05: WHH fit values

**Claim (verbatim).** "The WHH fit yields µ0 Hc2 (0) = 5.61 T without spin–orbit effect (λso = 0 and µ0 Hc2 (0) = 6.43 T by considering spin–orbit effect (λso = 2.4)." (p.8; Fig. 4c)

**Internal evidence.** With the quoted slope −1.11 T/K and Tc = 7.7 K the orbital limit is 5.92 T. Spin paramagnetism is a second pair-breaking mechanism (the paper's p.6), which adds to orbital breaking and cannot raise Hc2 above the orbital value; yet 6.43 T is quoted, so the fit must use a different slope that is not stated. Fig. 4c gives αM = 0.66 in the legend; the text gives 0.59. Eq. 8 as printed lacks Tc in the definition of h.

**Literature.** No outside source needed: the comparison is with the paper's own Eq. 5.

**Alternatives.** A free slope in the fit (about 1.2 T/K or more) would explain 6.43 T.

**Standard practice.** State fit parameters (P-2).

**Strongest reading.** WHH-type curves give roughly 5.6–6.4 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6 slope; p.8; Fig. 4c
- **Would settle it:** The slope and αM used in each curve.
- **Summary:** 6.43 T exceeds the orbital limit implied by the stated slope; αM disagrees.

### B-06: orbital limiting

**Check.** √2×5.92/14.25 = 0.59, and Hc2 lies far below the Pauli estimate of 14 T, so the orbital effect dominates. Fig. 4c uses 0.66; the conclusion is unchanged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Orbital limitation follows from either αM.

### B-07: Table II WHH entry

**Claim (verbatim).** "µ0 Hc2 (0) (WHH)T 7.14(9)" (Table II)

**Internal evidence.** Table II lists 7.14(9) T as the WHH value; the text gives 5.61 and 6.43 T by WHH and 7.14 T from the GL fit. Table II also lists Pauli 14.33 T against 14.25 T in the text, and β2 with units mJ mol⁻¹ K⁻⁴ instead of µJ mol⁻¹ K⁻⁶.

**Literature.** None needed.

**Alternatives.** Transcription error.

**Standard practice.** Correct the table (P-2).

**Strongest reading.** The GL value is 7.14 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; p.8
- **Summary:** The table's WHH value is the GL value.

### B-08: Hc1(0) and demagnetization

**Claim (verbatim).** "The estimated µ0 Hc1 (0) is 0.023 T, using the Ginzburg-Landau approximation" (p.8; Fig. 4a)

**Internal evidence.** ZFC χ ≈ −3.15 emu/mol (Fig. 3b), and the initial M–H slope (Fig. 4a inset) agrees. With a = 3.3257 Å the molar volume is a³NA/2 = 11.08 cm³/mol, so ideal diamagnetism is −11.08/4π = −0.88 emu mol⁻¹ Oe⁻¹. The data are 3.6 times that: either a demagnetizing factor N ≈ 0.72 that is nowhere mentioned, or a normalization error. Hc1 is read from "deviation from Meissner state" with no criterion and no correction.

**Literature.** Standard magnetostatics.

**Alternatives.** A flat sample with field normal to it gives large N; surface or geometric barriers also raise the deviation field.

**Standard practice.** State geometry, N and criterion (P-7, P-8).

**Strongest reading.** A first deviation from linearity occurs near 0.023 T at T → 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 3b, 4a; p.4 lattice constant
- **Would settle it:** Sample shape, field direction and a demagnetization-corrected Hc1.
- **Summary:** No demagnetization treatment, and the susceptibility is 3.6× the ideal value.

### B-09: irreversibility

**Check.** ZFC and FC curves separate strongly (Fig. 3b), which shows flux trapping and pinning; "strong" is not quantified by this alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ZFC–FC splitting is the usual sign of pinning.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
