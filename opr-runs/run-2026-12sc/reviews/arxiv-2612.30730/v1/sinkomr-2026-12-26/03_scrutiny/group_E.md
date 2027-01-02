# Group E: Amplitude mode and damping

### E-01: Coherent 0.5 THz amplitude mode

**Claim (verbatim).** "Ultrafast spectroscopy on the same crystal exhibiting enhanced shielding reveals a coherent 0.5 THz CDW amplitude mode" (Abstract; Sec. 2.5; Fig. 5a,c)

**Internal evidence.** Fig. 5a shows clear damped oscillations up to 50 K and Fig. 5c a Fourier peak near 0.5 THz that softens and weakens.

**Literature.** The parent amplitude mode is at 0.47 THz in pump-probe data [C-002].

**Alternatives.** An acoustic or unrelated optical mode would not soften toward T_CDW.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,c; C-002
- **Summary:** Direct in the data and matches the parent mode.

### E-02: Softening ratio and quality factor

**Claim (verbatim).** "On warming from 9 to 50 K, the mode softens from 0.504 to 0.390 THz, a ratio of 0.77 ± 0.06, while its damping rate Γ increases from 0.30 to 0.68 ps−1 and its quality factor Q decreases from 5.4 to 1.9" (Sec. 2.5; Fig. 5d,e)

**Internal evidence.** Fig. 5d plots the 50 K point at f/f0 = 0.716 ± 0.01 reading (f about 0.36 THz with f0 = 0.501) and prints 'f(50K)/f(9K)=0.71', while the text and caption give 0.390 THz and 0.77. Fig. 5e plots Q about 1.75 at 50 K, which with Γ = 0.68 ps^-1 implies f about 0.36 THz, not 0.39. Panels d and e agree with each other and disagree with the text (Q = ω0/2Γ with ω0² = (2πf)² + Γ² gives 1.87 for 0.390 THz and 1.74 for 0.360 THz). The fitted T* and the abstract do not depend on which 50 K value is right in any stated way.

**Standard practice.** The figure and the text must give the same number.

**Strongest reading.** The mode softens by roughly a quarter to 30% and Q falls to below 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d,e; Sec. 2.5
- **Would settle it:** The fit output at 50 K, and which value is correct.
- **Summary:** The paper's own figure shows 0.71 and Q about 1.75.

### E-03: Downshift at 35 and 40 K

**Claim (verbatim).** "At 35 and 40 K, by contrast, the normalized frequency lies below that of the parent by more than its uncertainty" (Sec. 2.5; Fig. 5d)

**Internal evidence.** Read from Fig. 5d: 0.867 ± 0.03 and 0.800 ± 0.023 for this crystal. Fig. 5d draws the parent points without error bars.

**Literature.** The source figure of Yue et al. [C-002] gives frequencies from Fourier peak positions with uncertainties of about ±0.03 THz: normalized about 0.94 ± 0.07 (35 K) and 0.90 ± 0.07 (40 K). Taken as one standard deviation, they make the differences about 1.0 and 1.4 combined standard deviations. The source does not define the bars, and its points scatter about a mean-field curve by only 0.003 THz, so they probably overstate the statistical error.

**Alternatives.** Different probe polarization, fluence (about 60 against 2.1 µJ/cm2) and extraction method (Fourier peak against damped-cosine fit).

**Standard practice.** Comparisons across setups need both uncertainties (P-17).

**Strongest reading.** This crystal's points lie below the parent's; setup, fluence and analysis differences, which Sec. 2.5 partly states, are not controlled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-002
- **Would settle it:** A parent crystal measured in the same setup, fluence and polarization.
- **Summary:** Parent error bars are omitted and undefined; the shift is not controlled for setup differences.

### E-04: Softening temperature lowered by about 10%

**Claim (verbatim).** "a coherent 0.5 THz CDW amplitude mode whose characteristic softening temperature decreases by only approximately 10%" (Abstract)

**Internal evidence.** T* = 59 ± 2 K against 67 K (no uncertainty given for the parent); ratio quoted 0.88 ± 0.03. A refit in this review of values read from Fig. 5d and from the source figure gives 59 ± 2 K and, taking the source bars as standard deviations, 68 ± 4 K (ratio 0.87 ± 0.05). The parent points scatter far less than those bars (0.003 THz); from the scatter the parent T* uncertainty is below 1 K, so statistics is not the main limit. The ratio also matches the resistive CDW temperatures, 55/63 (Sec. 2.5). The f(T) points up to 30 K do not differ. The form with p = 1/2 gives a ratio 0.90, as the paper says.

**Literature.** Parent data [C-002] were taken by a different group with another probe polarization labelled in that figure (E parallel to b), much higher fluence and Fourier-peak extraction; the paper does not state its own polarization.

**Alternatives.** Setup differences, photo-induced suppression at different fluence. The parent transition is 63 K, and a like-for-like parent was not measured.

**Standard practice.** A same-setup parent (P-3, P-17).

**Strongest reading.** A small lowering of the softening scale relative to published parent data. The figure of 10% rests on a cross-laboratory comparison: Sec. 2.5 states the different setup and fluence, but the abstract gives the number without that caveat.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-002
- **Would settle it:** Temperature series on a parent crystal under identical conditions.
- **Summary:** The 10% rests on a cross-laboratory comparison with no same-setup parent.

### E-05: Softening scale tracks T_CDW, not the gap

**Claim (verbatim).** "The softening scale of the mode thus tracks the ordering temperature of the CDW, which is lowered by about one tenth at this composition, rather than the mean-field equivalent of its gap, 120 to 340 K." (Sec. 2.5)

**Internal evidence.** T* near 59 K is far below 120 K, so the second half holds regardless of E-04.

**Literature.** Resistive T_CDW 63 K and about 45 K at x = 0.01 [C-001]; 55 K at x = 0.015 from [C-005] (not verified in the abstract).

**Strongest reading.** The softening scale is of the order of the ordering temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-001
- **Summary:** Order-of-magnitude separation is clear.

### E-06: CDW-related interval of 50 to 60 K

**Claim (verbatim).** "Three changes define a CDW-related interval of 50 to 60 K." (Sec. 2.5; Fig. 5b,c)

**Internal evidence.** ΔR crosses zero near 60 K (Fig. 5b); the mode is unresolved above 50 K; the d step is weak (D-04). The paper states that visibility alone is limited and that a thermodynamic transition is not established. The scans at 60 K and above are separate (Fig. 5c dashed line).

**Literature.** Agrees with the 55 K anomaly reported in [C-005] (not in its abstract).

**Alternatives.** Loss of visibility by damping (stated); a sign change of total ΔR need not mark ordering.

**Standard practice.** Diffraction, as the paper says.

**Strongest reading.** A CDW-related change somewhere around 50 to 65 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c; Sec. 2.5
- **Would settle it:** Temperature-dependent diffraction on this crystal.
- **Summary:** The three markers are individually weak; the paper partly says so.

### E-07: No pump-density dependence

**Claim (verbatim).** "Within the measured range, the frequency does not depend on the excitation density" (Sec. 2.5)

**Internal evidence.** Values are quoted (0.490 to 0.502 THz over a sevenfold range) but the data are in the SI.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5
- **Would settle it:** The pump-power series.
- **Summary:** Data in missing SI.

### E-08: Optically accessible collective mode

**Claim (verbatim).** "retaining optically accessible collective excitations of a competing electronic order" (Abstract)

**Internal evidence.** The mode is observed. The paper states that each pulse is estimated to heat the excited volume above Tc, so it was excited and detected in a photoexcited, non-superconducting state.

**Strongest reading.** The substituted crystal keeps an optically excitable CDW mode; coexistence with the condensate under excitation is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.5; Fig. 5
- **Summary:** The mode is accessible; the heating caveat is stated.

### E-09: Thermal damping negligible in the superconducting state

**Claim (verbatim).** "the thermal contribution to the damping of the mode is negligible below about 15 K, and thus throughout the superconducting state" (Sec. 2.6)

**Internal evidence.** With E = 6.6 meV, exp(-E/kBT) at 15 K is 0.006. Holds for the fitted form and, in Fig. 5e, Γ is flat between 9 and 15 K.

**Alternatives.** The Bose form gives the same conclusion.

**Strongest reading.** As written for equilibrium widths.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Summary:** Follows from the fit and the flat low-temperature data.

### E-10: A common activation energy

**Claim (verbatim).** "The widths of the amplitude mode, d and f follow an activated form w0 + A exp(−E/kB T ) with a common activation energy E = 6.6 ± 0.7 meV." (Sec. 2.6; Fig. 5f; Sec. 3)

**Internal evidence.** Separate energies are 5.3 ± 1.8, 8.6 ± 2.4 and 6.4 ± 0.8 meV; an F test does not reject a common value (p = 0.57). Headline flag no: the abstract does not use it.

**Alternatives.** A Bose form with 5.5 meV fits equally well (stated); failure to reject is not evidence of equality.

**Strongest reading.** The data are compatible with one scale of roughly 5 to 9 meV; h shows none.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6; Fig. 5f
- **Summary:** A compatible joint fit, with alternatives stated.

### E-11: Shared scale belongs to CDW-coupled excitations

**Claim (verbatim).** "share one energy scale, which h does not show: the scale belongs to the excitations that couple to the CDW" (Sec. 2.6)

**Internal evidence.** The contrast with h is clear. That three widths 'share' a scale rests on a non-rejection with large errors for two of them. The paper says it does not establish a common channel.

**Alternatives.** Ordinary anharmonic or electronic broadening with similar temperature dependence.

**Strongest reading.** A thermally activated broadening common in order of magnitude to the CDW-coupled modes and absent in h.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6
- **Would settle it:** Narrower uncertainties or an independent measure of the low-energy excitation.
- **Summary:** Common value is allowed by the data, not demonstrated.

### E-12: Parent-only previous characterisation

**Claim (verbatim).** "the amplitude mode has previously been characterized only in the pristine compound [13]" (Introduction)

**Internal evidence.** A novelty statement.

**Literature.** A search in this run found no earlier time-resolved study of the mode in Se-substituted ZrTe3; Zhu et al. report other CDW-induced Raman modes in doped crystals [C-001]. A search cannot prove absence.

**Strongest reading.** No earlier study was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001; C-002
- **Summary:** No counter-example found.

## Group E summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04, E-10
- Registry changes made in this phase: none
