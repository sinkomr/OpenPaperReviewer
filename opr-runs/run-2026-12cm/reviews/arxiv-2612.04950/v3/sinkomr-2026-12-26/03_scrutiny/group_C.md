# Group C: Mechanochemical-route EPR and simulation

### C-01: a 59Co octet is resolved

**Claim (verbatim).** "Room-temperature (295 K) continuous-wave X-band electron paramagnetic resonance (EPR) spectroscopy confirms solid-state spin capture by resolving a characteristic 59Co (I = 7/2) hyperfine octet" (Abstract)

**Internal evidence.** Fig. 3 shows a clear multiline pattern in the dry product: maxima at 3450.5, 3471, 3486, 3504 and 3520 G, then 3562.5 and 3579.5 G, spaced 15 to 20 G where adjacent. Between 3520 and 3562 G there are only shoulders. The wet product is less clear (B-04).

**Literature.** 59Co splittings of 28 G and 32 MHz (about 11 G) are reported for Co(III)-superoxo species [C-001, C-002], and isotropic couplings below 45 MHz are given as typical of end-on superoxides [C-001]; the fitted mean here, about 30 MHz, fits that. An authors' reply that seven maxima and a shoulder near 3535 G make up an eight-line envelope is reasonable for the coupling, but does not make the octet "resolved".

**Alternatives.** Another cobalt-centred or cobalt-coupled S = 1/2 species would also give 59Co lines. Pattern and spacing point to coupling to one I = 7/2 nucleus but not to which ligand holds the spin.

**Standard practice.** Second-frequency spectrum to separate g from A (P-6).

**Strongest reading.** The dry product contains a paramagnetic species with resolved structure consistent with coupling to one 59Co nucleus.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 1
- **Would settle it:** Q-band spectrum simulated jointly with X band.
- **Summary:** Cobalt-like multiline structure is clear in the dry product only, and not all eight lines are resolved.

### C-02: a pristine, standalone spectrum

**Claim (verbatim).** "eliminates the secondary matrix defects observed in the wet synthesis, yielding a pristine, standalone eight-line spectrum directly out of the mortar" (Sec. III.B)

**Internal evidence.** The 6 G sharp line of Fig. 1 is indeed absent from Fig. 3. "Pristine" and "completely" free of other components are not tested: the simulation leaves visible differences (C-04) that are not examined. One preparation is shown.

**Alternatives.** A broad second component would not be noticed by eye.

**Standard practice.** Residuals and replicate preparations (P-8, P-12); a ground-reagent blank (P-3).

**Strongest reading.** The dry product shows no narrow defect line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3
- **Would settle it:** residual analysis and spectra of independently prepared batches.
- **Summary:** The narrow line is absent; purity beyond that is not shown.

### C-03: higher integrated intensity

**Claim (verbatim).** "with substantially higher integrated EPR signal intensity" (Sec. III.B)

**Internal evidence.** No double integral, spin count, sample mass, gain or standard is given. Figs. 1 and 3 have no y-axis values and different plot software and field ranges, so their heights cannot be compared.

**Alternatives.** Differences of sample mass, packing, tube position, gain or power.

**Standard practice.** Double integration per unit mass against a standard under identical settings (P-9).

**Strongest reading.** Nothing about relative intensity can be read from the paper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1, 3; no intensity values
- **Would settle it:** spins per gram for both products.
- **Summary:** No intensity is reported for either route.

### C-04: simulation confirms the species

**Claim (verbatim).** "The close agreement between the experimental spectrum and the simulated profile confirms a highly immobilized, anisotropic S = 1/2 superoxide configuration completely free of overlapping defect features" (Sec. III.B)

**Internal evidence.** Calculation: a first-order powder simulation written for this review from the printed parameters (Lorentzian 5 G linewidth, Gaussian strains) reproduces the plotted simulation to 2.5 % rms of its peak-to-peak height, so the plot and parameters agree. Against the digitized experiment the same calculation leaves 7.6 %. The simulation has maxima near 3536 and 3556 G where the experiment has none resolved. The fit needs a g-strain of 0.05 on gzz, which is about 88 G at this field, to suppress structure.

**Alternatives.** Other parameter sets describe the data as well or better (C-05). An envelope fit cannot tell which molecule carries the spin.

**Standard practice.** Residuals, parameter uncertainties and alternative models (P-12).

**Strongest reading.** An S = 1/2 model with one 59Co and large anisotropic broadening reproduces the overall envelope and part of the structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3; Sec. III.B parameters
- **Would settle it:** a multifrequency global fit with residuals and error estimates.
- **Summary:** The model gives the envelope; it does not establish the species or exclude others.

### C-05: fitted spin-Hamiltonian parameters

**Claim (verbatim).** "The best-fit spin-Hamiltonian parameters yield a rhombic g-tensor (gxx = 2.0043, gyy = 2.0002, gzz = 2.0001) coupled to an axial 59Co (I = 7/2) nuclear hyperfine tensor" (Sec. III.B)

**Internal evidence.** No uncertainties, fit method or field calibration. Calculation (same simulation, one parameter changed at a time): changing gzz by ±0.01 changes the misfit with experiment only from 7.6 % to 8.4–8.9 %, although gyy and gzz are quoted as differing by 0.0001. Setting Axx = Azz = 10 MHz instead of 20 lowers it to 5.7 %. The gzz strain (0.05) is about twelve times the whole spread of the g values.

**Literature.** Kumar et al. report g = 2.084, 2.007, 1.957 and call g values clustered near 2.0 with a small 59Co coupling distinctive of Co(III)-superoxo species [C-002]; Schneider et al. report an isotropic g = 2.03 for a side-on complex and give below 45 MHz as typical for end-on ones [C-001]. The fitted values (mean g 2.0015, mean A about 30 MHz) are therefore broadly compatible with such species. The mean g is lower than in the two examples (2.016 and 2.03).

**Alternatives.** A different species with g near 2.00 and cobalt coupling, or a field calibration offset, is not excluded.

**Standard practice.** Field standard, uncertainties, correlations (P-2, P-11, P-12).

**Strongest reading.** The spectrum is centred near g = 2.00 and has one hyperfine component near 50 MHz in this parameterization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; C-001; C-002
- **Would settle it:** Q-band or higher-field spectrum with a calibrated field.
- **Summary:** The values are not constrained at the quoted precision, although their general size is compatible with Co(III)-superoxo species.

### C-06: strain reflects equatorial confinement

**Claim (verbatim).** "the minimal in-plane g-strain (gxx, gyy) relative to the out-of-plane gzz component reflects tight equatorial confinement imposed by the surrounding bidentate acetylacetonate ligands" (Sec. III.B)

**Internal evidence.** Calculation: setting both in-plane g-strains to zero, or multiplying them by four, leaves the misfit essentially unchanged (7.6 %, 7.6 %, 7.4 %). The data as fitted do not determine them. No link between molecular axes and g axes is established.

**Alternatives.** The values are fit choices.

**Standard practice.** Sensitivity of the fit to each parameter (P-12).

**Strongest reading.** A large gzz strain was used in the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B
- **Would settle it:** confidence intervals on the strain parameters.
- **Summary:** The in-plane strains do not affect the fit, so nothing can be read from them.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
