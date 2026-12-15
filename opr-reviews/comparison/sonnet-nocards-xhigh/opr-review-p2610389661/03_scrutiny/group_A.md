# Group A: Samples, pressure calibration and measurement conditions

Passages re-read before judging: Methods pp. 6-7; SI Notes 1 and 2; Tables S1 and S2; Fig. 2 and Fig. S2 captions. Numerical checks (volumes, equivalent pressures) are in the Phase 5 file and the verification log.

### A-01: Sample characterization and same-batch statement

**Claim (verbatim).** "Phase purity was confirmed by powder x-ray diffraction, and the chemical composition was verified by energy-dispersive x-ray spectroscopy (SEM/EDX) and scanning transmission electron microscopy (STEM/EDX). All measurements reported here were performed on samples from the same synthesis batch." (Methods, Sample synthesis, p. 6)

**Internal evidence.** Asserted. The paper shows no powder pattern, no EDX or STEM spectrum, no refined Fe content, and no ambient-pressure resistivity, Neel temperature or moment of the crystals used. The Introduction quotes TN of about 120 K and 1.3-1.5 muB from ref. [16], not measured on these samples. The ambient-pressure point in Fig. 3b (about 1.3 muB at 0 GPa) has no stated source. The neutron samples are powders ground from crystals (SI Note 2), the XRD and XES samples are single crystals, the transport samples are "crystals", so "same batch" does not mean same pieces.

**Literature.** The only support is ref. [23], by the same group; its abstract [C-021] reports TS = 130 K, TN = 95 K and a non-collinear monoclinic magnetic structure, so the ambient-pressure TN of this batch may differ from the 120 K quoted in the Introduction. Full text of [23] was not opened. Sample dependence matters here: Fe deficiency or excess and other details decide whether BaFe2S3 becomes superconducting [C-001, C-007, C-024].

**Alternatives.** Sample-to-sample variation in Fe content, vacancies or disorder could shift the pressure of the insulator-metal transition and the presence of superconductivity; nothing in the paper excludes it except the statement of a common batch.

**Standard practice.** Show composition and ambient-pressure transport and ordering temperature for the crystals actually used, and say how many independent crystals underlie each result (P-1, P-5, P-19). None is shown here.

**Strongest reading.** The crystals were grown by one stated self-flux recipe and the group reports their characterization elsewhere.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Methods, Sample synthesis; C-021
- **Would settle it:** the powder pattern, EDX composition and the ambient resistivity and TN of the specific crystals, from ref. [23] or from this paper's own samples.

### A-02: Pressure by ruby with gold cross-check (XRD cell)

**Check.** Ruby fluorescence on the IPPS-Ruby2020 scale [39] with a stated relative accuracy of 5% (about 0.3 GPa at 5.5 GPa, 0.5 GPa at 10 GPa) and a gold cross-check is standard for a helium-medium DAC. The gold values are not shown, so the agreement is taken as stated. The temperature at which the ruby was read is not given. The 5% accuracy is carried into no later quantity, but it is far smaller than the cross-experiment differences discussed under A-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Pressure uncertainty below 0.3 GPa (neutron cell)

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa" (Results, p. 2; SI Note 2)

**Internal evidence.** Pressure comes from the refined Pb lattice parameter and its equation of state [40]; SI Note 2 quotes 2 +/- 0.3, 5.5 +/- 0.3, 7.7 +/- 0.2, 9.9 +/- 0.2 GPa without the Pb parameters or the temperature of the reading. Tables S1 and S2 allow a cross-check. Recomputed: neutron cell volumes (a*b*c, Table S2) are 493.3, 468.3, 447.8 and 429.8 cubic angstrom, which on the XRD volume-pressure curve (Table S1) correspond to 1.7, 3.9, 6.2 and 10.2 GPa. With a volume uncertainty of 3.7 cubic angstrom (about +/-0.3 GPa) at 5.5 GPa, the 1.6 GPa difference is about five standard deviations; at 7.7 GPa it is about 1.5 GPa. It is not a simple offset: at the nominal 7.7 GPa a and b match XRD pressures of 7.2 and 8.2 GPa, but c matches 3.6 GPa, and the neutron c at 9.9 GPa (5.1176) is 1.6% larger than the XRD c at 10 GPa (5.0366).

**Literature.** The Pb equation of state [40] covers 80-298 K and up to 8.9 GPa [C-014]; the 9.9 GPa point and 10 K readings lie outside it.

**Alternatives.** (i) The Pb and ruby/gold scales differ by 1-2 GPa. (ii) Anisotropic stress in the frozen alcohol medium stretches c. (iii) Powder and crystals differ in composition. None is addressed.

**Standard practice.** Report gauge parameters and reading temperature; use a second gauge (P-3, P-4, P-5, P-16, P-26, P-27).

**Strongest reading.** The Pb reading may be precise to about 0.3 GPa; agreement with the XRD or ruby scale is not shown to better than about 1.5 GPa, which matters because the coexistence argument compares pressure windows.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Table S1, SI Table S2, SI Note 2; C-014
- **Would settle it:** a second gauge in the neutron cell at the measurement temperature, or compression curves of the same crystals in both cells.

### A-04: Daphne 7373 quasi-hydrostatic into the GPa range

**Claim (verbatim).** "Although Daphne 7373 undergoes a liquid-to-solid transition near 2.2 GPa at room temperature, it maintains a quasi-hydrostatic environment well into the GPa range." (Methods, Electrical resistivity, p. 7)

**Internal evidence.** Asserted. No pressure gradient, ruby linewidth or multi-ruby spread is given; pressure was read at ambient temperature only; the transport pressures are 5.5-12 GPa, well above solidification. The paper itself says non-hydrostaticity can suppress the superconducting volume fraction in this compound.

**Literature.** The 2.2 GPa solidification at room temperature is supported [C-016]. A rheology study finds plastic deformation of embedded spheres in solid Daphne 7373 above about 1.8 GPa, so measurable shear stress exists in the solid [C-017]. The cited review [44] lists Daphne 7474, not 7373, in its abstract [C-015]; its full text was not opened (Cloudflare block), so what it says of 7373 is unverified. Takahashi et al. report that DAC measurements in a solid medium could not reach zero resistance and relate this to non-hydrostatic conditions [C-001].

**Alternatives.** A pressure gradient of a few tenths of GPa across a 300 micrometre chamber at 8 GPa would smear any sharp feature and broaden the apparent window of superconductivity; a partial volume fraction could explain small resistive drops.

**Standard practice.** State the pressure spread at each pressure and at low temperature (P-25, P-27). Not done.

**Strongest reading.** Daphne 7373 is a commonly used medium that is solid but of low shear strength above 2.2 GPa; the quality at 7-12 GPa and low temperature is not measured here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Electrical resistivity; C-016; C-017
- **Would settle it:** ruby R1-R2 linewidths or several rubies in the transport cell at each pressure, at low temperature.

### A-05: Data deposits

**Claim (verbatim).** "The crystallographic data supporting this study (CIF files at all six pressures) have been deposited in the Cambridge Structural Database under deposition numbers CCDC 2543119–2543124 and are publicly available free of charge" (Additional information, p. 9; SI Note 1)

**Check.** Six deposits are listed for six pressures, which matches Table S1, and two ILL DOIs for the neutron data. The CCDC and DOI hosts were not reachable from this environment, so the existence and content of the deposits were not checked (P-1, P-9). XES spectra and resistivity curves are available only "upon reasonable request", although they carry the headline claims. The SI says there is more XES detail in the SI; it has none.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Additional information, Data availability
- **Would settle it:** opening the CCDC entries and ILL DOIs, and depositing the XES spectra and resistivity data.

### A-06: Base temperatures of the neutron patterns

**Claim (verbatim).** "reaching base temperatures of 20 K at 2 GPa and 10 K at higher pressures" (Results, p. 2)

**Check.** The main text and SI Note 2 give 10 K for the 5.5 GPa pattern ("20 K for 2 GPa and 10 K for the rest"); the Fig. 2 and Fig. S2 captions say "10 K (20 K for 2 and 5.5 GPa)". The temperature matters little for an order that sets in near 100 K or above [C-001, C-006] but the inconsistency is unexplained (P-15). No conclusion depends on it.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption; SI Fig. S2 caption; SI Note 2
- **Would settle it:** a table of the temperature of each pattern.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-03 (F-01), A-01 (E-02 to E-04, F-02, via sample quality), A-04 (E-02 to E-04)
- Registry changes made in this phase: none
