# Group A: Cavity and optical resonances

### A-01: The OD-FMR line gives Q about 15,000; the transmission line in the same panel about 13,000.

**Claim (verbatim).** "we construct a Fabry-Pérot cavity with an optical quality factor of 15,000, enabled by the naturally polished and parallel surfaces of the sample" (Introduction, p.2)

**Internal evidence.** Fig. 3c, read from a 600 dpi crop: the OD-FMR fit curve has FWHM 0.104 ± 0.005 nm (Q = 1545.32/0.104 = 14,900), the OR (transmission) fit curve 0.11-0.13 nm depending on baseline (Q about 12,000-14,000; 12,900 at 0.12 nm). The cavity's own quality factor is the transmission one.

**Literature.** Not needed.

**Alternatives.** The OD-FMR line is a product of input-polarization and cross-polarized cavity responses, so its width need not equal the cavity linewidth.

**Standard practice.** A fitted width with uncertainty for the transmission peak (P-2).

**Strongest reading.** The cavity has Q of about 1.2-1.3 × 10⁴ on this resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** The fitted transmission FWHM with its uncertainty.
- **Summary:** The OD-FMR line gives Q about 15,000; the transmission line in the same panel about 13,000.

### A-02: The arithmetic reproduces (150.9 GHz, 1.21 nm).

**Check.** nL = 2.19×11 + 1.94×500 = 994.1 µm; c/(2nL) = 150.9 GHz; times λ²/c = 1.21 nm. The formula uses phase indices; a group index would move the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** The arithmetic reproduces (150.9 GHz, 1.21 nm).

### A-03: Fig. 5b gives 1.125 nm; 7% below the estimate.

**Check.** Nine peaks in Fig. 5b span 1545.3-1554.3 nm, 1.125 nm per period. Fig. 2 peaks are spaced about 1.13-1.17 nm (±0.03). The 7% gap to 1.21 nm is plausibly group index or thickness (speculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** Fig. 5b gives 1.125 nm; 7% below the estimate.

### A-04: The same page gives 1.13 nm, and Fig. 2a peaks are not spaced 1.21 nm.

**Claim (verbatim).** "Both groups have the same FSR of ∆λ = 1.21 nm, with a relative offset close to ∆λ/2." (Results, p.4)

**Internal evidence.** The preceding paragraph states ∆λ = 1.13 nm was found for all three samples. Fig. 2a: strong peaks at 1546.15 and 1549.65 nm give 1.17 nm per period; weak peaks at 1545.6 and 1549.05 nm give 1.15 nm (each ±0.03). 1.21 nm is the calculated value. The half-period offset is as described.

**Literature.** Not needed.

**Alternatives.** Coarse sampling (0.05 nm) could move a single peak, not a three-period average by 0.04-0.06 nm.

**Standard practice.** One measured value with uncertainty (P-7).

**Strongest reading.** Both ladders have the same spacing, about 1.15 nm, offset by about half of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4 (1.13 nm for all three samples); Fig. 2a
- **Would settle it:** Fitted peak positions of Fig. 2a.
- **Summary:** The same page gives 1.13 nm, and Fig. 2a peaks are not spaced 1.21 nm.

### A-05: The YIG/GGG interface reflects only 0.4%, and no model shows two comparable ladders.

**Claim (verbatim).** "These two sets of peaks arise from optical reflections at the YIG/GGG and YIG/air interfaces." (Results, p.4)

**Internal evidence.** Only a verbal argument from nYIG > nGGG > nair. With the paper's indices the power reflectance is 0.37% at YIG/GGG, 13.9% at YIG/air and 10.2% at GGG/air. For an uncoated lossless slab between the outer faces, R = (0.139×0.102)^½ = 0.119, so transmission varies only between 1 and (0.881/1.119)² = 0.62 (Airy form [C-001]). Fig. 2a lower panel varies from about 0.13-0.2 to 0.37-0.72.

**Literature.** [C-001] gives the Airy distribution used.

**Alternatives.** The panel may show magneto-optical amplitude rather than transmission (see A-08); transmission through other elements in the beam path; two spatial or polarization modes. Nothing excludes these.

**Standard practice.** A transfer-matrix calculation of the three-layer stack compared with the measured spectrum, which the paper does not give.

**Strongest reading.** Two interleaved ladders are seen without Au; their origin is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; Fig. 2a; C-001
- **Would settle it:** A transfer-matrix calculation of air/YIG/GGG/air against a measured transmission spectrum in linear units.
- **Summary:** The YIG/GGG interface reflects only 0.4%, and no model shows two comparable ladders.

### A-06: Finesse uses the calculated 1.21 nm, not the measured 1.13 nm; the values are about 7% high.

**Claim (verbatim).** "For tAu = 0, 10 nm, and 25 nm, the measured linewidths are 0.33 nm, 0.25 nm and 0.10 nm, corresponding to a finesse of 3.7, 4.8 and 12.1, respectively." (Results, p.4)

**Internal evidence.** 1.21/0.33, 1.21/0.25, 1.21/0.10 reproduce 3.7, 4.8, 12.1, so the calculated FSR was used. With the measured 1.13 nm: 3.4, 4.5, 11.3; with the 0.12 nm transmission width of Fig. 3c the third is 9.4. No uncertainties; Fig. 2 is sampled every 0.05 nm, half the narrowest linewidth.

**Literature.** An uncoated slab with R = 0.12 has too little contrast to have a half-maximum width at all [C-001], so 0.33 nm and 3.7 do not describe a transmission finesse of that slab.

**Alternatives.** See A-08 for what the Fig. 2 panel may show.

**Standard practice.** Fitted widths with uncertainties (P-2).

**Strongest reading.** Lines narrow with thicker Au, from about 0.33 to about 0.10-0.12 nm; finesse rises from about 3 to about 9-11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp.3-4; Fig. 3c; C-001
- **Would settle it:** Fitted linewidths with uncertainties and the measured FSR.
- **Summary:** Finesse uses the calculated 1.21 nm, not the measured 1.13 nm; the values are about 7% high.

### A-07: Peaks visibly narrow and the second ladder fades from panel a to c.

**Check.** Fig. 2 lower panels show the main peaks narrowing with 10 and 25 nm Au and the second ladder fading, as higher mirror reflectance predicts. One sample per thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Peaks visibly narrow and the second ladder fades from panel a to c.

### A-08: The panel is annotated as magneto-optical signal, so what it plots is unclear.

**Claim (verbatim).** "The corresponding OR spectra are shown in the lower panel." (Results, p.3; Fig. 2 caption)

**Internal evidence.** The lower panel of Fig. 2a is annotated "cavity-enhanced MO" and "generic MO", and its ordinate is "Amp (arb. unit)", not volts as in Figs. 3c and 5b. Its peaks and dips follow the OD-FMR row at 750 Oe in the upper panel.

**Literature.** Not applicable.

**Alternatives.** It is transmission with a mislabelled annotation (transmission peaks would also organise the OD-FMR map); or it is a cut through the OD-FMR map. The figure does not decide.

**Standard practice.** Label the measured quantity and its units (P-8).

**Strongest reading.** The lower panels show resonances at the wavelengths where the OD-FMR signal peaks.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a annotation and axes
- **Would settle it:** The raw photodiode spectra in volts for the three samples.
- **Summary:** The panel is annotated as magneto-optical signal, so what it plots is unclear.

### A-09: Dynamic signal is about 14 µV against 29 mV.

**Check.** Fig. 3c: 14 µV against 0.029 V, a ratio of 5×10⁻⁴ (detectors differ in gain, which is not stated). No field-dependence data are shown; the argument covers the dynamic part.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Dynamic signal is about 14 µV against 29 mV.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
