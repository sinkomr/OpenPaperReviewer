# Group B: Dielectric response

### B-01: Trilayer permittivity 6.83

**Claim (verbatim).** "the 0.5 wt% cellulose-FPI-3L composite exhibits excellent dielectric performance with a εr of 6.83 at the measured frequency, significantly higher than that of pristine FPI film (2.05)" (Sec. 2, Fig. 3a)

**Internal evidence.** Fig. 3a shows 6.83 (3L) and 2.05 (FPI). Test 1, D-E: εr = 2 Ud/(ε0 E^2). 3L at 200 °C: 2 x 2.98e6/(8.854e-12 x (4.0e8)^2) = 4.2 at 400 MV/m; 150 °C, 9.93e6 at 680 MV/m: 4.85; RT: 4.9. Fig. 5e, D = 0.84 µC/cm2 at 200 MV/m: εr = D/(ε0 E) = 4.7. A linear film with εr 6.83 would store 12.5 J/cm3 at 644 MV/m, not 7.76. Test 2, series layers: εeff <= εouter/(1 - fcore), even for infinite core permittivity. With εouter = 4.1 (0.5 L) and fcore = 0.31 (Fig. 2c) the bound is 5.9; 6.83 needs fcore >= 0.40. For FPI the D-E values are 3.1 (200 °C) to 4.5 (150 °C), against 2.05 from impedance.

**Literature.** A different 6FDA polyimide gives 2.7 at 10 to 60 GHz (C-003).

**Alternatives.** A geometry error (area or thickness) in the impedance values; a different specimen; interfacial polarization. The latter would show dispersion and loss, but εr is flat from 10^2 to 10^5 Hz with tanδ below 0.01.

**Standard practice.** Permittivity should agree between impedance and low-field D-E slope, with stated electrode area and thickness (P-10).

**Strongest reading.** The D-E data show the 3L film has a somewhat higher effective permittivity than the FPI and L films at 200 °C, about 4.2 against 3.1 to 3.6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3a, 5c, 5e
- **Would settle it:** Impedance and low-field D-E on the same electrodes, with measured area and thickness, and a KNbO3-FPI single layer.
- **Summary:** The paper's D-E data give about 4.2 to 4.9, and layers in series cannot reach 6.83 with the drawn thicknesses.

### B-02: Permittivity rise attributed to hydroxyl orientation

**Claim (verbatim).** "the enhancement of the dielectric constant is mainly attributed to the abundant polar hydroxyl groups on the linear β-1,4-glycosidic backbone of cellulose" (Sec. 2)

**Internal evidence.** 0.5 wt% cellulose gives Δεr = 4.1 - 2.05 = 2.1. Estimate for freely rotating O-H dipoles (1.7 D, a generous assumption for bonded groups in a glass): N = 8e25 m^-3 (density 1.45 g/cm3 assumed); Δε = N p^2/(3 ε0 kT) = 0.02, about 0.1 with a local-field factor.

**Literature.** References 26 and 29 are cited for orientational polarization; neither was needed for the estimate.

**Alternatives.** Residual solvent or water, incomplete imidization, ionic impurities from activation, or an error in area or thickness. None is excluded.

**Standard practice.** A mechanism claim needs a size estimate or a control (P-3, P-5).

**Severity.** The attribution appears only in Sec. 2; the abstract and conclusion attribute the polarization gain to KNbO3, so no conclusion rests on it.

**Strongest reading.** The measured permittivity differs between films with and without cellulose; hydroxyl orientation cannot by itself account for a change of that size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; paper: Fig. 3a
- **Would settle it:** Confirm the permittivities (B-01), then measure with capped hydroxyls and after rigorous drying.
- **Summary:** An order-of-magnitude estimate gives a rise about twenty or more times smaller than measured.

### B-03: Low loss of single layers

**Check.** At 10^3 Hz the FPI trace reads 0.0055 ± 0.001; the L films are below 0.005.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Tabulated tanδ.
- **Summary:** The cellulose films are below 0.005; pristine FPI reads about 0.0055.

### B-04: Multilayer loss from interfacial relaxation

**Check.** At 10^3 Hz 2L is about 0.002 and 3L about 0.004; the 3L loss rises toward high frequency, to 0.008 at 10^5 Hz. Interlayer relaxation normally strengthens toward low frequency. No fit or circuit model is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Loss spectra down to 1 Hz with a layered-capacitor model.
- **Summary:** The stated value does not match at 1 kHz, and the rise with frequency is not the usual interfacial signature.

### B-05: Thermal stability of permittivity and loss

**Check.** Fig. 3b: permittivities nearly flat; 3L tanδ rises from about 0.003 to 0.008. Its legend labels the multilayers 0.25 2L and 0.25 3L, against 0.5 elsewhere, which needs correcting. The absolute values are questioned in B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The plotted values vary little up to 200 °C.

### B-06: Low loss attributed to hydrogen bonds

**Check.** At most about 2 % of FPI carbonyls can accept a bond from the cellulose present (estimate in A-10). The multilayers with cellulose have no lower loss than several other films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Loss against temperature with a non-bonding filler control.
- **Summary:** No measurement isolates hydrogen bonding, and 0.5 wt% cellulose offers few bonding sites.

### B-07: KNbO3 enhances polarization

**Claim (verbatim).** "the KNbO3 platelets enhance dielectric polarization" (Abstract; Conclusion)

**Internal evidence.** At 200 °C and 400 MV/m Ud is about 2.4 (0.5 L), 2.6 (2L) and 3.0 J/cm3 (3L), so effective permittivity rises from about 3.4 to 4.2. The impedance series 4.1, 4.8, 6.83 overstates this (B-01). The KNbO3 content is never stated, there is no KNbO3-FPI single layer, and no non-platelet control.

**Literature.** KNbO3 is a ferroelectric with high permittivity (textbook knowledge; no source opened).

**Alternatives.** Thickness, processing and layer number also differ between these films.

**Standard practice.** Needs a single KNbO3-FPI layer at stated loading (P-3).

**Strongest reading.** The multilayer films that include KNbO3 show modestly higher discharged energy at equal field than the 0.5 L film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 5c
- **Would settle it:** Permittivity and D-E of KNbO3-FPI single layers at several loadings.
- **Summary:** Films containing the KNbO3 layer store somewhat more at equal field; platelet shape, loading and size of the effect are not isolated.

### B-08: Platelets aligned

**Check.** Fig. 1 is a drawing. XRD texture or cross-sectional imaging of the film is not presented; the sentence may be meant as a design hypothesis, in which case it should say so.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Film XRD or cross-sectional SEM with an orientation distribution.
- **Summary:** Only a schematic is shown; no orientation measurement is offered in the main text.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07
- Registry changes made in this phase: none
