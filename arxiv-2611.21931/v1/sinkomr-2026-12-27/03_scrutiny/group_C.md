# Phase 3: Group C, Temperature-dependent reflectance and density

### C-01: Both resonances redshift together

**Check.** Supp. Fig. 4a gives 10 and 11 meV shifts between 8 and 90 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1.660→1.650 and 1.629→1.618 eV.

### C-02: Shift follows the MoSe2 gap (cited)

**Claim (verbatim).** "following the temperature dependence of the band gap of MoSe2" (Results, p. 4)

**Internal evidence.** The shift has the usual semiconductor shape; no fit is shown.

**Literature.** Viña et al. is an ellipsometry study of germanium [C-007]; it supplies a functional form only. Ross et al. show the MoSe2 temperature dependence [C-005].

**Alternatives.** None affects the measurement.

**Standard practice.** Cite a MoSe2 source.

**Strongest reading.** The shift is consistent with a typical gap temperature dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Cite a MoSe2 measurement or show a fit of the gap formula.
- **Summary:** Ref. [34] measured germanium, not MoSe2.

### C-03: Splitting nearly constant

**Check.** Read from Fig. 2c: 30.9, 31.1, 31.2, 32.0, 31.2, 32.4 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Six points between 30.9 and 32.4 meV.

### C-04: AP weight fluctuates without trend

**Check.** Values read: 0.19, 0.245, 0.11, 0.258, 0.089, 0.144. No monotonic trend. The means of the first and last three are 0.18 and 0.16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated as measured; the scatter is far larger than the error bars (see C-05).

### C-05: Error bars from Monte Carlo

**Claim (verbatim).** "The uncertainties of ∆EAP-RP and ZAP,RP reflect the choice of baseline and of the integration limits of the two resonances." (Methods, p. 7)

**Internal evidence.** A constant Z_AP fitted to the six plotted values with their bars gives χ² ≈ 150 for 5 degrees of freedom (this review, from values read off Fig. 2b and Supp. Fig. 4b). The 60 and 75 K points differ by 0.17 with bars of 0.01. The calculated model does not vary by more than 0.04 over the whole range.

**Literature.** No external source is needed.

**Alternatives.** Real changes of density with temperature; spot drift in the open-loop cryostat; reference-spectrum drift; the dispersive line shape the paper reports (Note 4). None is tested.

**Standard practice.** Include repeatability and line-shape systematics (P-13, P-16).

**Strongest reading.** The bars describe the analysis-window choice only; the real uncertainty on Z_AP is about ±0.07 unless the variation is physical.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Supp. Fig. 4b
- **Would settle it:** Repeated spectra at one temperature (and reference positions), and a transfer-matrix line-shape fit of the stack.
- **Summary:** The bars cannot be the full uncertainty: Z_AP scatters about five times beyond the typical bar.

### C-06: Electron density and trion energy

**Claim (verbatim).** "we obtain n = (0.8–0.9) × 1012 cm−2 and εT ≃ 26 meV." (Results, p. 4; abstract)

**Internal evidence.** No fit statistic or region is given. Fig. 2c shows only εT = 26 meV lines inside 24–28 meV bands that are far wider than the 0.8/0.9 difference. This review re-implemented Eq. (1) (m_e = 0.6, m_X = 1.2 m0 assumed, η = 5 meV); it reproduces the paper's curves to within about 0.5–1 meV and 0.01 in Z_AP. In it the splitting changes by ≈1 meV per meV of εT and ≈4–5 meV per 10^12 cm^-2, so ±1 meV in εT moves n by ∓0.2–0.25×10^12.

**Literature.** The model is that of Tiene et al. [C-004].

**Alternatives.** The density then rests on Z_AP, whose six values scatter from 0.09 to 0.26. Fitting both observables with the Z_AP error set to the observed scatter (0.07) gives n ≈ 0.9 with a 95 % range of about 0.8–1.1×10^12 and εT 25.4–27.5 meV (statistical only; mass assumptions add about ±0.1).

**Standard practice.** Give the fit, its goodness and the correlation (P-14, P-20).

**Strongest reading.** n of order 10^12 cm^-2 (about 0.8–1.1), conditional on the model and on εT near 26 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-004
- **Would settle it:** A two-parameter fit with stated statistic and a joint n–εT confidence region, or an independent density (gate, transport, or magneto-optics).
- **Summary:** The size of n is plausible; the narrow interval is not an uncertainty, since n and εT trade off and the weights scatter widely.

### C-07: One density explains both observables

**Claim (verbatim).** "a single, temperature-independent density accounts for both observables (splitting and relative area) up to 90 K." (Results, p. 5)

**Internal evidence.** The splitting follows the model. Z_AP does not: at the paper's parameters this review's calculation gives χ² ≈ 190 over six weight points with the plotted bars. The measured mean falls from 0.215 (8, 30 K) to 0.12 (75, 90 K) if only the end pairs are compared, and is 0.18 against 0.16 by thirds.

**Literature.** Model from [C-004].

**Alternatives.** A partial loss or gain of carriers with temperature, up to several tens of per cent, lies within the scatter; the paper's argument against thermal release therefore excludes only a large loss.

**Standard practice.** State what density change the data can exclude.

**Strongest reading.** No evidence for a strong temperature dependence of the density; the splitting is consistent with a constant one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** Repeat the temperature series with enough spectra to hold Z_AP to about ±0.02.
- **Summary:** It accounts for the splitting and the average weight, not for the individual weights within their error bars; density loss is not excluded.

### C-08: Doping comparable with other substrates

**Check.** Shan et al. use 0.7×10^12 cm^-2 for GaInP/MoSe2 [C-009]; Wu et al. obtain E_F ≈ 5 and 9 meV in WS2 [C-010], of the same order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** GaInP gives 0.7×10^12; the polymer/metasurface study works at E_F of 5–9 meV.

### C-09: εT close to the hBN separation

**Check.** The numbers are close. The window for εT was chosen around this value (Note 5), so the agreement is not an independent check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 26 against 25–26 meV; the prior window was centred on this value.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07
- Registry changes made in this phase: none
