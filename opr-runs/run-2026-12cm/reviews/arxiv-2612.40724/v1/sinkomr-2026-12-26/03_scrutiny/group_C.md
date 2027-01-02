# Phase 3: Group C, Two-magnon response and fit

### C-01: Two-magnon band in all configurations

**Claim (verbatim).** "The excitation is observed at and below 100 K in all measured polarization configurations on both planes and depends weakly on the excitation wavelength (457–561 nm, Fig. S3)." (Results, p. 2)

**Internal evidence.** On the a-b* plane the band is seen at 15-100 K in four polarizations. On the b*-c plane only 15 and 330 K are shown, and a(cc)a appears only in Fig. 4. Fig. S3 shows the weak wavelength dependence.

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** Show every configuration claimed (P-8). (P-8)

**Strongest reading.** Seen at 15 K in all six configurations and at up to 100 K on the a-b* plane.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption and panels (e), (f)
- **Would settle it:** b*-c spectra at 50 and 100 K.
- **Summary:** No 50 or 100 K data are shown for the b*-c plane.

### C-02: Two-magnon excitations explained by spin-wave theory

**Claim (verbatim).** "The two-magnon excitations are readily explained by spin-wave theory." (Abstract)

**Internal evidence.** Exchange constants are taken from neutron scattering and not adjusted. The calculated maximum lies near 530 cm⁻¹ against 521-535 cm⁻¹ measured, and near 555 cm⁻¹ in a(b*c)a against 535-560 cm⁻¹. Twice the M and L zone-boundary energies (33, 35 meV) gives 66-70 meV (530-565 cm⁻¹). Intensities are less well reproduced: the model needs γ1 ≈ 0.70, with γ1 = 0 nearly as good (stated by the paper), and gives equal a(aa) and a(b*b*) strengths where the data differ (5.6 and 8.3).

**Literature.** The exchange constants match the neutron fit [C-009].

**Alternatives.** An electronic or luminescence origin would not keep a fixed Raman shift over 457-561 nm (Fig. S3).

**Standard practice.** Energies from independent constants, temperature dependence and polarization: energies and temperature pass; intensities partly. (P-12)

**Strongest reading.** The assignment and energy of the band follow from linear spin-wave theory with no energy adjustment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-009
- **Summary:** Band energy follows from neutron exchange constants without adjustment.

### C-03: Theory reproduces energies and polarization dependence

**Claim (verbatim).** "The calculated spectra reproduce the experimental peak energies and their polarization dependence (Fig. 4)." (Results, p. 3)

**Internal evidence.** Peak energies agree within about 20 cm⁻¹. Digitized maxima (data / theory): two-magnon c(aa)c 5.6/6.8, a(b*b*)a 8.3/6.8, a(cc)a 7.0/6.9, a(b*c)a 2.5/1.9; 377 cm⁻¹ peak 6.0/3.7, 9.6/3.7, 3.3/1.4, 0.8/0.2. The strong suppression in a(b*c)a is reproduced; the factor of 1.5 between c(aa)c and a(b*b*)a is not, and cannot be, after domain averaging.

**Literature.** Not needed.

**Alternatives.** The two surfaces have different optics and laser power, and one shared intensity prefactor is used with no stated cross-calibration.

**Standard practice.** Report residuals per configuration and the normalization between surfaces. (P-12, P-14)

**Strongest reading.** The model reproduces peak positions and the ordering of weak and strong configurations, not relative intensities to better than about a factor of 1.5-2.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Per-polarization residuals and a stated normalization between the two surfaces.
- **Summary:** Energies agree; several intensities differ by factors of 1.5 to 2.6.

### C-04: Stated backgrounds and Fig. 4

**Claim (verbatim).** "The experimental background in each polarization is approximated by a linear function," (SM, p. 14, Table V)

**Internal evidence.** Subtracting the Fig. 4(a) data from the raw c(aa)c spectrum of Fig. 2 (both vector curves) gives a straight background of 20.39 − 0.01365ν (scatter 0.17 counts). Table V gives XX = 15.6667 − 0.0119ν, lower by 3.9 counts at 400 cm⁻¹ and 4.2 at 525 cm⁻¹, comparable to the peaks. The YY and YZ rows are consistent with Fig. 3(e), (f). Using Table V would leave a residual that is incompatible with the quoted RMS of 0.9961, so the table row is more likely wrong than the plot. The a(cc)a raw spectrum is not shown, so the ZZ row cannot be checked.

**Literature.** Not needed.

**Alternatives.** The background of Fig. 4(a) was taken from a different c(aa)c data set; nothing says so.

**Standard practice.** Table values should regenerate the plotted data (P-5). (P-5, P-8)

**Strongest reading.** A linear background was subtracted; the XX coefficients printed are not the ones plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table V, Figs. 2, 4(a)
- **Would settle it:** Corrected XX coefficients, or the raw data and fit script.
- **Summary:** Table V XX coefficients miss the background used in Fig. 4(a) by about 4 counts.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: none
- Registry changes made in this phase: none
