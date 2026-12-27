# Phase 3: Group E, Photoluminescence and theory

### E-01: RP emission grows with temperature

**Check.** RP heights from Supp. Fig. 7 (4 meV running median of the vector curve): 0.002, 0.006, 0.009, 0.023, 0.065, 0.35.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** RP/AP height rises from about 0.002 to 0.35 between 8.7 and 80 K.

### E-02: Branch intensities are thermally weighted

**Claim (verbatim).** "the relative intensities of the two branches are determined by their oscillator strengths, weighted by the corresponding thermal occupation factors." (Results, p. 5)

**Internal evidence.** Order of magnitude: (Z_RP/Z_AP)·exp(−ΔE/k_BT) with Z ratio ≈ 4 and ΔE = 31 meV is ≈1×10^-19 at 8.7 K (k_BT = 0.75 meV) and ≈0.04 at 80 K (6.9 meV). Measured RP/AP heights (running median) are 0.002 and 0.35. The paper's own calculated curves in Supp. Fig. 7 give the same shortfall: <10^-4 at 8.7 K, 0.013 against 0.065 at 60 K, 0.05 against 0.35 at 80 K.

**Literature.** Detailed balance holds for a thermalized population [C-004].

**Alternatives.** Incomplete thermalization between branches, which the paper raises for low temperature (p. 6); hot luminescence; background. The paper offers slow thermalization for low temperature (p. 6), which answers only that end: the gap remains at 60–80 K.

**Standard practice.** Compare integrated intensities on the same footing.

**Strongest reading.** The thermal factor gives the direction of the trend, not the measured intensities.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 7; Fig. 3; C-004
- **Would settle it:** Time-resolved PL, or a kinetic model; extract an effective temperature from the measured RP/AP.
- **Summary:** The measured RP exceeds the calculation by about 20 times or more at 8.7–30 K and 5–7 times at 60–80 K (εT = 26 meV).

### E-03: Theory reproduces PL with only n and εT

**Claim (verbatim).** "Using the extracted density and trion binding energy as the only input parameters, the theory reproduces the photoluminescence spectra up to ∼80 K in excellent quantitative agreement with experiments" (Abstract)

**Internal evidence.** The calculation also uses a 10 meV broadening fixed by the low-temperature linewidth (p. 7); Supp. Fig. 7 shifts the calculated spectra at each temperature so that the AP peak coincides with the data; each curve is normalized. Below 10^-2 of the peak the low side disagrees by orders of magnitude at 8.7 and 30 K, and the RP disagrees at all temperatures (E-02).

**Literature.** The theory is that of [C-004].

**Alternatives.** A thermally activated phonon width added to 10 meV would also widen the line; the comparison does not separate it.

**Standard practice.** Residuals and a list of all adjusted quantities (P-20).

**Strongest reading.** With a fixed 10 meV width and an adjusted energy, the model describes the AP line shape near its maximum at 8.7–80 K, including its growth in width at the higher temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; Supp. Fig. 7 and caption
- **Would settle it:** Plot the calculation with one global energy offset and the stated broadening, against unnormalized or integrated intensities, with residuals.
- **Summary:** Holds for the upper part of the AP line; width and energy position are taken from the data, and the RP and low-energy tail disagree.

### E-04: Listed features reproduced

**Claim (verbatim).** "namely, the relative energy between AP and RP peaks, the width of the AP line, its thermal broadening, and the emergence of the weak RP emission from 40 K upwards." (Results, p. 6)

**Internal evidence.** The width at low temperature is the convolution width. RP emission is visible in the data at 8.7 and 30 K where the calculation is below 10^-4; at 40 K the ratio measured/calculated is ≈14 (n = 0.8, εT = 26).

**Literature.** Model from [C-004].

**Alternatives.** None needed; these are direct comparisons.

**Standard practice.** Quantify each listed feature.

**Strongest reading.** Relative energies agree to within a few meV and the thermal broadening is reproduced on top of the input width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; Supp. Fig. 7; Supp. Fig. 3a
- **Would settle it:** A table of measured and calculated peak energies, widths and RP/AP areas at each temperature.
- **Summary:** The low-temperature width is an input, RP emission is measured from 8.7 K, and its height is underpredicted by about 5 to 14 times at 40–80 K.

### E-05: Excellent agreement with both branches at high T

**Claim (verbatim).** "yields excellent agreement with both the AP and RP resonances at the highest temperatures." (Introduction, p. 2)

**Internal evidence.** Supp. Fig. 7, read from the vector curves: at 60 K RP/AP is 0.065 measured (running median) and 0.013–0.018 calculated (εT = 26, 24); at 80 K 0.35 and 0.05–0.08. Fig. 3 draws the 80 K spectra without magnification on a linear scale, where the difference lies within the noise band.

**Literature.** Not a literature question.

**Alternatives.** A linear background subtraction and noise affect weak features. The running median removes spikes; the residual between the branches at 80 K (≈0.03) is small against 0.35, and at 60 K 0.008 against 0.065. The gap is 4–7 times across εT = 24–26 meV.

**Standard practice.** Show residuals.

**Strongest reading.** The RP appears near the calculated energy at high temperature; its intensity does not agree.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 7
- **Would settle it:** Overlay on a logarithmic scale with the RP ratio stated.
- **Summary:** At 60 and 80 K the measured RP is about five to seven times the calculated one at εT = 26 meV (about four at 24 meV).

### E-06: Lorentzian convolution of the PL

**Claim (verbatim).** "P (ω) is then convolved with a Lorentzian with full width at half maximum of 10 meV, fixed by the low-temperature experimental linewidth" (Methods, p. 7)

**Internal evidence.** From the vector paths of Supp. Fig. 7a at 8.7 K (26 meV curve), at −18 meV from the peak log10 = −3.96; a Gaussian of 10 meV FWHM gives −3.92; a Lorentzian gives −1.15. The same holds at ±5, ±11 and ±14 meV. A thermally weighted sharp AP convolved with a Lorentzian cannot fall faster than the Lorentzian.

**Literature.** The source theory prescribes a Lorentzian convolution after the detailed-balance factor [C-004].

**Alternatives.** A Gaussian convolution matches; a Lorentzian η applied before the Boltzmann factor would not give a parabola on the low side [C-004]. The caption's 'η = 5 meV' is, in the source's notation, a Lorentzian of 10 meV.

**Standard practice.** State the kernel actually used (P-19).

**Strongest reading.** The curves were broadened with a Gaussian and the Methods word is wrong. On the high-energy side the data follow the Gaussian (at +11 meV, log10: data −1.45, Gaussian −1.46, Lorentzian −0.77), so correcting the word leaves the plotted comparison and its conclusions unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 7a,b at 8.7 K; C-004
- **Would settle it:** Release the code, or recompute Fig. 3 and Supp. Fig. 7 with the stated Lorentzian.
- **Summary:** The plotted 8.7 K curves are Gaussian of 10 meV width to within 0.1 in log10, and differ from a Lorentzian by 2.6 decades in the tails.

### E-07: Low-energy tail assigned to disorder

**Claim (verbatim).** "This broadening can be attributed to a low-energy disorder tail induced by the SiNx encapsulation, which is not accounted for in the model." (Results, p. 6)

**Internal evidence.** At 8.7 K, 18 meV below the peak the data are ≈4×10^-2 of maximum and the plotted calculation 1×10^-4; 18 meV above the peak the data are near 10^-5. The measured line is strongly asymmetric, so the excess is real for any symmetric kernel that fits the high side. A 10 meV Lorentzian (the kernel Methods state, E-06) would cover the low side but overshoots the high side about five times at +11 meV. The hBN stack in Fig. 1d also has weight on the low side of its lines.

**Literature.** No source read ties this tail to nitride disorder.

**Alternatives.** Phonon sidebands; localized states; instrument response. None is tested.

**Standard practice.** Test the assignment against the reference stack (P-7).

**Strongest reading.** The measured line has a low-energy tail that the calculation lacks; disorder is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Supp. Fig. 7
- **Would settle it:** Compare the tail with the hBN stack on the same set-up, with higher signal and a measured instrument response.
- **Summary:** The tail is real, but its assignment to nitride disorder is not tested; it is worded as a possibility and no conclusion rests on it.

### E-08: PL model supports the reflectance parameters

**Claim (verbatim).** "The PL model therefore supports the parameter set obtained from reflectance." (Results, p. 6)

**Internal evidence.** The paper says the spectra differ mainly in the weak RP branch. The energy of each curve is re-aligned to the data, removing the main parameter-dependent quantity. In the RP, the calculated positions for εT = 24–26 meV lie within a few meV of the data (24 closest at 80 K), which does not single out the reflectance set while the heights differ four times or more.

**Literature.** Not a literature question.

**Alternatives.** Any n or εT near these values would give the same AP line.

**Standard practice.** An independent check must be able to fail.

**Strongest reading.** The PL data do not contradict the reflectance values through the AP line shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 7; p. 6
- **Would settle it:** Show a range of n and εT wide enough for the AP line to discriminate, or state that PL only checks consistency.
- **Summary:** The AP line is the same for all parameter sets tried, so it cannot select one; the RP that does differ disagrees by large factors.

### E-09: PL corroborates the polaron description

**Claim (verbatim).** "thus corroborating the Fermi-polaron description of the observed excitonic response." (Abstract)

**Internal evidence.** Two resonances, their separation and mean weight agree with the model (C-07). The PL agreement is limited to the AP line with fitted width and position (E-03, E-08).

**Literature.** Fermi-polaron theory is well established for gated MoSe2 [C-014, C-015].

**Alternatives.** A trion-plus-exciton description at this density (E_F ≪ εT) gives the same two lines; no measurement here separates them.

**Standard practice.** Vary the density.

**Strongest reading.** The response is consistent with the Fermi-polaron description.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Supp. Fig. 7; C-004
- **Would settle it:** A doping series (gate) showing the model's density dependence of weights and energies.
- **Summary:** A polaron picture fits the resonance energies and average weights; the PL comparison does not test it strongly and fails for the RP intensity.

### E-10: AP width and intensity with temperature

**Check.** Supp. Fig. 4e: 7.2×10^4 to 1.15×10^3, ratio 63.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read values: 10→22 ± 5 meV and a ratio of about 63.

### E-11: Fermi energy and crossover temperature

**Check.** With m_e = 0.6 m0, E_F = πħ²n/m_e = 3.19–3.59 meV; T = E_F/(0.7 k_B) = 53–60 K. The criterion E_F ≈ 0.7 k_BT is in [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 3.19–3.59 meV and 53–60 K.

### E-12: Regime changes across the series

**Check.** From 8 to 90 K, E_F/k_BT goes from about 5 to 0.4, crossing 0.7 [C-004]. It is a statement of the model, not a separate observation (see E-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** This follows from the cited theory for E_F between 3 and 4 meV.

### E-13: Broadening is a signature of the crossover

**Claim (verbatim).** "both the thermal broadening of the PL line reproduced in Fig. 3 and the observed onset of the AP broadening above 50 K (Supplementary Fig. 4) are direct signatures of the polaron-to-trion crossover." (Results, p. 6)

**Internal evidence.** The width is flat at 10–11 meV to 50 K, then 14 and 22 ± 5 meV: two points above the onset. The calculation shows a growing low-energy side with temperature but no comparison separates its causes.

**Literature.** Exciton–phonon scattering gives strongly temperature-dependent widths in MoSe2 [C-013]; in gated or doped MoSe2 the trion line shape is set by electron recoil and, above about 70 K, by homogeneous broadening [C-005].

**Alternatives.** Phonon broadening; trion recoil; a 10 meV fixed width hides any smaller growth below 50 K.

**Standard practice.** A density dependence is the discriminating test (P-18).

**Strongest reading.** The broadening is compatible with the crossover picture, not a direct signature of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 4f; C-005; C-013
- **Would settle it:** The same temperature series on the hBN stack or at several densities; show that the onset moves with E_F.
- **Summary:** Phonon broadening and trion recoil also widen the line with temperature, and neither is separated.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
