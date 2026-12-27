# Group C: Raman spectroscopy of CrPS4

Calculations used below. In Eq. [1] the thermal factor is n₂(T) = 2/(exp(hcω/2k_BT) − 1), with hc/k_B = 1.4388 cm K. Values "read" come from Figs. 2, 3, S5 and S6.

### C-01: modes soften with increasing temperature through anharmonicity

**Claim (verbatim).** "We observed softening of the Raman modes with increasing temperature, which is attributed to phonon anharmonicity [44]." (Section 3B, p. 5)

**Internal evidence.** Figs. 2 and S5 show softening above about 120 K for all modes plotted. Below 100 K B1 and B3 do the opposite: they harden on warming (B1 85.59 → 85.98 cm⁻¹, B3 156.03 → 156.67 cm⁻¹ from 4 to 100 K), and B2 also rises.

**Literature.** Softening from anharmonic decay is standard [C-005].

**Alternatives.** Not an issue above 120 K.

**Standard practice.** Adequate.

**Strongest reading.** Above about 120 K the modes soften as expected; over the whole 4-300 K range some do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(b); Fig. S5
- **Would settle it:** restricting the statement to the temperature range and modes where it holds.
- **Summary:** True at high temperature; B1 and B3 harden on warming below 100 K.

### C-02: no new peaks, so no structural transition

**Check.** Fig. S4 shows no new peak from 4 to 300 K. This agrees with the absence of a reported structural transition; it cannot exclude small distortions that split no mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stacked spectra show no new modes.

### C-03: the anharmonic fit holds to 130 K and fails below

**Claim (verbatim).** "The fit matches well up to 130 K, while a significant deviation from the anharmonic behaviour is observed below ~130 K" (Section 3B, p. 5)

**Internal evidence.** Above 140 K the red curves follow the data. No fit window, ω(0), A or Γ0 is given.

**Recomputation (calculation).** Several curves in Fig. 2 do not have the shape of Eq. [1] with the mode's own wavenumber. For B1 (85.6 cm⁻¹), n₂(120 K) = 2.98 and n₂(300 K) = 8.78, so a curve falling 0.32 cm⁻¹ by 300 K (85.90 → 85.58) has A = 0.036 cm⁻¹ and must already be 0.11 cm⁻¹ below its low-temperature value at 120 K. The plotted curve is flat at 85.90 up to 120 K. Reproducing it needs an effective wavenumber near 1360 cm⁻¹, above every phonon of this material (highest listed 607.6 cm⁻¹, Table S1; calculated modes below 600 cm⁻¹ [C-018]); B3 (155.7 cm⁻¹) needs about 800 cm⁻¹, B4 about 330 and A8 about 570, while the A3 and A9 curves are consistent with Eq. [1] to within reading error. Refitting Eq. [1] with each mode's own wavenumber to the data at 140 K and above (points read from the figure) leaves deviations at 5 K of −0.56 (B1), −1.07 (B3), −0.41 (B4) and +0.26 cm⁻¹ (A8), clear below 80-100 K. At 120 K they are 0.06-0.13 cm⁻¹ (fit rms 0.04-0.05) and depend on the window (B3: 0.13 for a 140 K start, 0.29 for 200 K).

The Fig. 3 curves also need a constant offset that Eq. [2] does not contain (B1: Γ ≈ 0.47 + 0.10 × bracket).

**Literature.** The three-phonon form is Balkanski's, who also found four-phonon terms necessary in silicon at high temperature [C-005].

**Alternatives.** The curves may have been fitted with the exponent wavenumber left free and the equation not updated; the paper does not say.

**Standard practice.** State the fit window and parameters, fix the daughter-phonon energies physically, and test the onset against the window (P-23).

**Strongest reading.** Below roughly 80-100 K several modes depart clearly from any high-temperature anharmonic extrapolation. B1 and B3, being non-monotonic, show this without any model. Neither 130 K nor 120 K is established as the onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3; Eqs. [1], [2]; C-005; C-018
- **Would settle it:** refits of Eqs. [1] and [2] with each mode's wavenumber, over two or three high-temperature windows, with residuals and parameters.
- **Summary:** A low-temperature departure is real, but the plotted baselines do not follow Eq. [1] and the 130 K onset is not established.

### C-04: a sudden change at TN from long-range order

**Claim (verbatim).** "along with a sudden change at TN (40 K). The observed anomalies at TN is similar to the earlier reports and signify the presence of strong phonon modulation due to the setting in of long-range magnetic ordering [28]." (Section 3B, p. 5)

**Internal evidence.** A8 and A9 turn up near 40 K (Fig. 2(e),(f)), and A8, A9 residuals in Fig. S6 are zero above about 50 K. B1, A3, B4 and most modes in Fig. S5 pass through TN smoothly.

**Literature.** The cited study reports spin-phonon coupling below the magnetic ordering temperature (TN = 36 K) [C-001].

**Alternatives.** None needed for the modes that do change at TN.

**Standard practice.** Adequate for A8, A9.

**Strongest reading.** Some modes, notably A8 and A9, acquire an additional shift at TN; it is not a sudden change in all modes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. S5; Fig. S6; C-001
- **Would settle it:** dense temperature points from 30 to 50 K with the derivative dω/dT for each mode.
- **Summary:** A change at TN is visible in some modes only.

### C-05: CrS6 modes deviate at T*, PS4 modes at TN

**Claim (verbatim).** "Raman modes related to CrS6 octahedra showed deviation from anharmonic behaviour at T*, whereas modes related to PS4 tetrahedra (A8, A9) showed deviation at TN." (Section 3B, p. 5)

**Internal evidence.** Against the drawn curves, B1, B3, A3 and B4 leave them near or below 100-120 K, and A8, A9 follow them almost to TN. The division does not survive the rest of the paper's data. A10, which Table S1 labels as PS4 tetrahedra breathing, falls below its curve from about 90 K (by about 0.22 cm⁻¹ at 4 K), and the P-S modes A4 and B5 from about 100 K (0.36 and 0.26 cm⁻¹) (Fig. S5). The Cr-S breathing modes A5 and B6 follow their curves to within about 0.1 cm⁻¹. With Eq. [1] applied with its own wavenumber, A8 also departs between 40 and 120 K (by 0.1-0.3 cm⁻¹). The paper's later statement that "only phonon modes involving CrS6 octahedral vibration showed strong changes at T*" (p. 14) is not consistent with Fig. S5.

**Literature.** The study from which the mode assignments are taken reports spin-phonon coupling in a P-S rocking mode [C-001].

**Alternatives.** Sulphur atoms belong to both CrS6 and PS4 units, so most modes move Cr-S-Cr exchange paths to some degree. That weakens any selectivity argument based on the labels.

**Standard practice.** Report every mode's residual with one baseline procedure, then compare by eigenvector (P-23, P-6).

**Strongest reading.** Four modes assigned to Cr-S motion depart from their drawn curves well above TN, and A8 and A9 follow theirs. A general split between CrS6 and PS4 modes is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5; Fig. 2; Table S1; p. 14; C-001
- **Would settle it:** residuals for all 19 modes from one stated baseline, set against calculated Cr-S bond-length participation of each eigenvector.
- **Summary:** Fig. S5 shows PS-type modes deviating near 100 K and Cr-S breathing modes not deviating.

### C-06: linewidths deviate at T* for CrS6 modes, near TN for PS4 modes

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*. In contrast, the Raman modes corresponding to PS4 tetrahedra deviate only in the vicinity of TN" (Section 3B, p. 6)

**Internal evidence.** Fig. 3: B1 and B3 lie above their curves and B4 below below about 100 K, by 0.1-0.2 cm⁻¹. The A3 linewidth scatters by ±2 cm⁻¹ around its line down to about 70 K and narrows from there to 0.8 cm⁻¹ at 4 K. A8 (PS4) lies below its curve by about 0.1-0.2 cm⁻¹ over 0-90 K, not only near TN; A9 follows its curve. Several widths (0.56-0.9 cm⁻¹) are below the stated resolution of about 1 cm⁻¹ and no deconvolution is described.

**Literature.** Not needed.

**Alternatives.** Instrumental width and fit baseline can move 0.1 cm⁻¹ values.

**Standard practice.** Deconvolve the instrument response; show residuals (P-22).

**Strongest reading.** Some CrS6-related widths leave their curves below about 100 K; the contrast with PS4 modes holds for A9, not clearly for A8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; section 2, p. 3
- **Would settle it:** instrument-deconvolved widths with residuals against a fit of Eq. [2] plus a stated constant.
- **Summary:** Small deviations exist, but A8 also departs well above TN and widths sit near or below the resolution.

### C-07: the phonon data imply a CrS6 distortion around T*

**Claim (verbatim).** "This suggests an isostructural distortion in CrS6 octahedra around T*." (Section 3B, p. 5)

**Internal evidence.** The only evidence in this section is the phonon anomalies and their mode selectivity. The selectivity does not hold (C-05), the onset at 120 K is not fixed (C-03), no new mode or splitting appears, and no bond length or angle is measured.

**Literature.** The cited diffraction work shows an anomaly in the average b lattice parameter and attributes it to magnetostriction, lattice dynamics and/or crystal-field effects [C-002].

**Alternatives.** Spin-phonon coupling through exchange modulation shifts phonons with no static distortion [C-014]. Anisotropic thermal expansion, which the b-axis anomaly shows to be non-monotonic, also shifts phonons. Neither is excluded. The paper argues (p. 14) that a local probe is needed and that Raman is one; Raman gives phonon frequencies and widths, not bond lengths or angles.

**Standard practice.** A local-structure claim needs a structural probe: temperature-dependent refinement, pair distribution function or EXAFS (P-7, P-12).

**Strongest reading.** Phonons of CrPS4 show non-anharmonic behaviour below about 100 K. Whether any octahedral distortion accompanies it is not tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S4, S5; C-002; C-014
- **Would settle it:** Cr-S bond lengths and angles against temperature from a local structural probe.
- **Summary:** A distortion is inferred from phonon shifts that spin-phonon coupling or lattice expansion explain without it.

### C-08: spin-phonon coupling constants from Eq. [3]

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode; the fitting by equation 3 is shown in supplementary Figure S6." (Section 3B, p. 6)

**Internal evidence.** Table 1 gives no units, uncertainties, γ or TN. Eq. [3] contains φ(T) = (1 − T/TN)^γ, which is not defined above TN ≈ 40 K, yet the fitted curves in Fig. S6 run to about 100 K for most modes. Fig. S6 shows only residuals of eight modes, and A6 and A11 are not plotted against temperature elsewhere.

**Recomputation (calculation).** At low T, Eq. [3] gives |λ| = |Δω|/S² = |Δω|/2.25. From the 4 K residuals in Fig. S6: B1 0.31/2.25 = 0.14 (table 0.105); B3 0.61/2.25 = 0.27 (0.25); A3 about 3.8/2.25 = 1.7 (1.375); B4 0.19/2.25 = 0.08 (0.06); A6 0.75/2.25 = 0.33 (0.49); A8 0.65/2.25 = 0.29 (0.26); A9 0.67/2.25 = 0.30 (0.32); A11 about 2.1/2.25 = 0.93 (0.75). B1, A3, B4, A6 and A11 differ by about 20-45%, beyond reading error; φ below 1 at 4 K would widen the gap for all of these but A6.

**Literature.** Estimates of this kind come from exchange-modulation theory [C-014, C-015] and assume Δω ∝ ⟨Si·Sj⟩, as the paper writes; the correlation function is not measured here.

**Alternatives.** The residuals inherit the baseline problem of C-03, so λ changes with the baseline.

**Standard practice.** λ in cm⁻¹ with uncertainty, baseline stated, φ(T) from a measured order parameter (P-24, P-4).

**Strongest reading.** The table ranks the size of the low-temperature residuals; its numbers are not reproducible from the stated procedure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Eq. [3]; Fig. S6
- **Would settle it:** the fit function, γ, TN, fit ranges and the Δω(0) used for each mode.
- **Summary:** Eq. [3] cannot produce curves above TN, and several λ values do not follow from the plotted residuals.

### C-09: A3 has the largest coupling constant

**Check.** Table 1 gives A3 |λ| = 1.375, the next largest 0.75 (A11). The A3 residual (about 4 cm⁻¹) is also the largest in Fig. S6, and its curve is consistent with Eq. [1] at its own wavenumber, so the ranking does not depend on the baseline problem of C-03. The text's explanation, that breathing modulates Cr-S bonds, sits uneasily with the Cr-S breathing modes A5 and B6 showing almost no anomaly (Fig. S5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A3 has the largest tabulated value and the largest residual.

### C-10: spin-phonon coupling persists up to T* ~120 K

**Claim (verbatim).** "Raman spectroscopy reveals spin-phonon coupling persisting up to T* (~120 K)" (Abstract, p. 1)

**Internal evidence.** The non-monotonic B1 and B3 wavenumbers, with turning points near 100 K, and the departures of A3 and B4 show behaviour that anharmonic decay alone does not give, to about 90-100 K. The attribution to spin is by analogy with the changes below TN; no correlation with magnetisation or a spin correlation function is shown.

**Literature.** Short intrachain ferromagnetic correlations up to 100 K have been found by magnetic pair distribution function analysis [C-006], which makes a spin origin plausible. Earlier Raman work reports spin-phonon coupling at the ordering temperature [C-001].

**Alternatives.** Non-monotonic thermal expansion (the b-axis anomaly [C-002]) and laser heating at 3-4 mW (which would move the apparent temperatures) are not tested.

**Standard practice.** Follow the residual against the magnetisation or ⟨Si·Sj⟩ and fix the baseline (P-24, P-25).

**Strongest reading.** Phonon anomalies consistent with spin-phonon coupling to short-range correlations extend well above TN, to roughly 100 K. An onset at 120 K is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, S5; C-002; C-006
- **Would settle it:** residuals from a justified baseline plotted against the measured short-range spin correlation from 10 to 200 K.
- **Summary:** Anomalies reach well above TN, but the 120 K onset and their spin origin are not fully established.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07, C-10
- Registry changes made in this phase: C-10 was narrowed to its first assertion; "concomitant with local lattice distortion" is judged under C-07.
