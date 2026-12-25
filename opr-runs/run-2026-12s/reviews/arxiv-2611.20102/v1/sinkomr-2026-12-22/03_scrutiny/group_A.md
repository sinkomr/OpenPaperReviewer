# Phase 3: Group A, Measurement and basic observations

### A-01: Coverage of the measurement

**Check.** Figs. 1-3 and Supp. Fig. 1 show both orientations from 1.5-1.6 to 301 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra shown over the stated range for two orientations.

### A-02: Two absorption bands persist above TN

**Claim (verbatim).** "We observe absorption bands at 0.6–0.8 and 1.3–2.4 THz that persist into the paramagnetic phase." (Abstract; Fig. 1b,c)

**Internal evidence.** Fig. 1b,c shows both bands at 120, 140 and 300 K. Fig. 3 gives 0.59-0.76 THz and 1.35-2.36 THz, within the stated windows.

**Literature.** Published infrared data start at 40 cm-1 (1.2 THz) and do not report the upper band [C-006]; the paper discusses this (Supp. Note 4).

**Alternatives.** Set-up artefact: the sample-free reference does not exclude aperture or standing-wave features, but the strong temperature and orientation dependence points to the sample.

**Standard practice.** A second thickness would show a bulk origin (P-12); optional for the observation itself.

**Strongest reading.** As written, for this crystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c
- **Summary:** Visible in transmittance at 120-300 K in the paper's own spectra.

### A-03: Lower band anisotropic at 300 K

**Check.** Fig. 3a: about 0.66 and 0.595 THz at 300 K. Linewidths and strengths are nearly equal there, as p. 7 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two orientations give frequencies differing by about 65 GHz at 300 K.

### A-04: No earlier data below 1.2 THz

**Check.** The sentence is prefaced 'To our knowledge'. Panda et al. report data from 40 cm-1 upward [C-006], consistent with the claim. One web search found no earlier THz-TDS report below 1.2 THz; this is not an exhaustive search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A limited search found no earlier report.

### A-05: Conductivity retrieval

**Claim (verbatim).** "The complex optical conductivity, σ(ν) = σ1(ν) + iσ2(ν), was subsequently retrieved by inverting the Fresnel transmission of a planeparallel slab" (Methods, p. 8)

**Internal evidence.** Supp. Fig. 2 (field series) shows periodic ripples spaced about 0.2 THz; Supp. Fig. 1 (temperature series) is smooth below 0.6 THz. For d = 298 um and n = 2.65 (both from the paper) the echo delay is 2nd/c = 5.3 ps and the fringe period c/2nd = 0.19 THz. The ripple spacing matches, which suggests (inference) that echoes are treated differently in the two series. A Lorentzian of FWHM 0.047 THz has a field decay time 1/(pi*gamma) = 6.8 ps, longer than one echo delay.

**Literature.** The cited processing method offers either truncation or apodization, chosen case by case [C-009]; 'followed Ref. [67]' therefore does not fix the window.

**Alternatives.** The ripples could also be standing waves in the optics; the paper gives nothing to decide.

**Standard practice.** Time traces, window, echo handling, refractive index and frequency-dependent dynamic range are needed here (P-9, P-10).

**Strongest reading.** Band positions and broad trends are retrieved; narrow linewidths and small series-to-series differences are not shown to be independent of processing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods; Supp. Figs. 1, 2; C-009
- **Would settle it:** Raw waveforms, with both series reprocessed using one window and the fits repeated for several window lengths.
- **Summary:** Window, echo treatment and noise floor are not given, and the two series show different fine structure.

### A-06: Data availability

**Claim (verbatim).** "All data generated or analyzed during this study are included in this published article and its supplementary information file." (Data Availability, p. 9)

**Internal evidence.** Only the θ = 0°, 1.6 K field series is tabulated (Supp. Table 3). Temperature-series parameters, θ = 90° field parameters, the two-component parameters and the waveforms are not.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** A repository with waveforms and fitted values (P-1).

**Strongest reading.** The paper contains plots of the processed spectra and model parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Tables 1-6
- **Would settle it:** Deposit waveforms, spectra and fit tables.
- **Summary:** Waveforms, spectra and most fitted values appear only as plots or not at all.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
