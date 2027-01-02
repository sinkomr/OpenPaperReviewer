# Group E: Field, spacer and temperature dependence

### E-01: field dependence of the trion

**Check.** Fig. 4(c) shows the signal ending near -0.05 V/nm and growing toward +0.04 V/nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in the map.

### E-02: field controls interlayer binding

**Claim (verbatim).** "This behavior indicates that a negative electric field inhibits the binding of electrons in the WSe2 monolayer with the vacancylike holes in the moiré layer." (p. 9)

**Internal evidence.** The trend of Fig. 4(c). Equilibrium gating alone does not explain it: by Fig. 3(i) WSe2 takes gate electrons only beyond about -0.08 V/nm (more at lower density), while the trion is lost near -0.05 V/nm.

**Literature.** None cited.

**Alternatives.** The field changes the interlayer energy difference, so it should help or hinder optically driven charge separation of any kind, including plain transfer into MoSe2, without binding to vacancy-like sites. The sign is the same.

**Standard practice.** A control separating interlayer energetics from binding, for instance a moiré-free region (P-4, P-5).

**Strongest reading.** Negative field disfavours and positive field favours the light-induced hole accumulation in WSe2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(i), Fig. 4(c)
- **Would settle it:** the field dependence of the trion in a moiré-free region of the same device.
- **Summary:** The field trend is real; it does not single out binding to vacancy-like sites.

### E-03: suppressed response in Device 3

**Check.** Fig. S14(b) shows no discrete positive-trion features at positive gate voltage in one 6 nm device, without pump. In that device WSe2 is electron-doped there (strong negative trions from about +1 V), which bears on E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No discrete features in the one device shown.

### E-04: 6 nm spacer smooths the potential below threshold

**Claim (verbatim).** "the 6 nm spacer spatially smooths the moiré scale electrostatic modulation below the level required to produce a clear filling-selective positive trion response." (SM Note 14)

**Internal evidence.** Fig. S14 shows Device 3 is not in the regime of the other devices: its WSe2 carries strong negative trions from about Vt = Vb = +1 V upward, across the range where the moiré layer fills (nu_m = 1 at about 2.5 V, 2 at 4.1 V). Gate-doped electrons in WSe2 would by themselves preclude a positive trion, at any spacer. Also: one device, no 2s data, no pumped spectra, and the level of modulation required is not determined.

**Literature.** Exponential decay of a periodic potential is textbook electrostatics.

**Alternatives.** Electron doping of WSe2 by the gates (above); poorer moiré order or more disorder (fractional states are not shown); weaker interlayer transfer.

**Standard practice.** A thick-spacer control with WSe2 neutral over the fractional fillings, shown by 2s data (P-4, P-11).

**Strongest reading.** One thick-spacer device shows no positive trion where its WSe2 is electron-doped; it does not test smoothing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S14, Note 14
- **Would settle it:** a 6 nm device held with WSe2 neutral across the fractional fillings (independent gates), with 2s data and pumping.
- **Summary:** The 6 nm device's WSe2 is electron-doped over the moiré filling range, so it cannot test smoothing.

### E-05: 2.5 nm device behaves similarly

**Check.** Fig. S16 shows filling-selective features persisting to 15-20 K with pump, comparable to Fig. S13; pump powers differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Similar features and temperature range.

### E-06: smoothing factors

**Claim (verbatim).** "the relative amplitude 𝑒−𝐺frac𝑑 is about 0.27 for a 2.5 nm spacer, 0.17 for a 3.4 nm spacer, and 0.043 for a 6 nm spacer" (SM Note 14)

**Internal evidence.** Arithmetic is right for a_M = 8 nm (G = 0.524 nm^-1). The paper's measured n0 = 2.7e12 cm^-2 implies a_M = sqrt(2/(sqrt(3) n0)) = 6.5 nm, giving G = 0.640 nm^-1 and 0.20, 0.11, 0.021. The note calls 8 nm conservative.

**Literature.** Textbook Laplace solution [S7, S8], not opened.

**Alternatives.** hBN anisotropy would also change the decay.

**Standard practice.** Use the measured period (P-3).

**Strongest reading.** Upper estimates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note 2, Note 14
- **Would settle it:** the factors at the measured period.
- **Summary:** Correct for 8 nm; smaller at the measured density.

### E-07: feature up to 22 K

**Claim (verbatim).** "The laser enhanced positive trion feature remains observable up to 𝑇 = 22 K (Fig. S13 [39]), indicating an enhanced characteristic temperature scale for the optically induced response." (p. 8)

**Internal evidence.** A faint feature at Vt = Vb ≈ 3.0 V is visible at 22 K and 3.72 nW. SM Note 13 ties it to the Mott filling, but Fig. S13 has no filling marks and nu_m = 1 is at about 2.7 V in Figs. S9 and S10.

**Literature.** None.

**Alternatives.** A stronger signal stays above noise to higher temperature with no change of energy scale.

**Standard practice.** Normalized contrast against temperature at several powers (P-12).

**Strongest reading.** Something remains visible at 22 K under pumping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S13
- **Would settle it:** integrated weight against temperature with filling marks.
- **Summary:** Visibility is shown; a higher energy scale is not.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04, E-06
- Registry changes made in this phase: none
