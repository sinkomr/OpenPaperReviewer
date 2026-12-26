# Group A: Platform

### A-01: NV membranes

**Check.** Fabrication is described in SS I.1-2 (implantation energy and dose, etch steps). The 70 nm depth is the stated implantation depth, not measured; nothing depends on its exact value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard fabrication, described.

### A-02: Imaging by ESR contrast

**Check.** Figs. 1E, 2 and 4 show periodic contrast from interference of spin-wave and drive fields, a method with precedent [C-001]. The sign of k is not fixed by such a static map; that is judged under D-01 (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1E; C-001
- **Summary:** Established method, visibly working in the maps.

### A-03: Wave vectors by 2D FFT

**Claim (verbatim).** "We extract the spin-wave vectors shown in Fig. 2 to Fig. 5 of the main text from the spatial NV ESR contrast maps using a two-dimensional Fourier analysis." (SS 2, p. 11)

**Internal evidence.** Figs. S1 and S9 show FFTs with fitted peaks for Figs. 2 and 4. Fig. S9 B-H show several peaks in the covered region, some as strong as the one marked (E, F: a second peak near k_x ≈ 0). SS 2 says the refracted mode is chosen "by following the gradual evolution". No FFT is shown for Figs. 3 or 5; the arrows in Fig. 5 are not said to be fits.

**Literature.** Borst et al. use the same interference-plus-FFT approach [C-001].

**Alternatives.** A different peak choice would change k_perp at several fields; nothing quantitative excludes this.

**Standard practice.** A stated selection rule and all peak positions (P-7, P-8). The uncertainty rule ("FWHM scaled by SNR") has no formula.

**Strongest reading.** FFT extraction is shown for Figs. 2 and 4; the choice among peaks rests on a judgement, and Fig. 5 is not shown to use it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SS 2; Fig. S9
- **Would settle it:** Publish the peak-selection rule, the FFTs for Figs. 3 and 5, and the maps as data.
- **Summary:** Shown for Figs. 2 and 4; mode choice is judgement; no FFT shown for Fig. 5.

### A-04: Field calibration 0.3 mT

**Check.** The fit procedure is described in SS 1 but no residuals, spectra or fitted geometry are shown, so the number cannot be judged from the material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SS 1
- **Would settle it:** Show fitted against measured ESR spectra and residuals.
- **Summary:** No calibration data shown to support 0.3 mT.

### A-05: Laser-power threshold

**Claim (verbatim).** "we observe that laser powers above approximately 6 mW lead to noticeable changes in the refraction patterns compared to lower powers" (SS 6, p. 15)

**Internal evidence.** Fig. S5 shows 1.70 mW and 3.70 mW only. No map at or above 6 mW is shown, although the threshold is stated as observed.

**Literature.** No outside support is cited.

**Alternatives.** Not applicable; the data for the statement are absent from the paper.

**Standard practice.** A power series through the claimed threshold (P-12).

**Strongest reading.** Two maps at 1.7 and 3.7 mW look broadly alike; the 6 mW threshold is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; SS 6
- **Would settle it:** Show the maps above 6 mW.
- **Summary:** Fig. S5 contains no power near or above 6 mW.

### A-06: Microwave-power control

**Claim (verbatim).** "We find that reducing the MW power by 12 dB does not lead to observable changes in the spin-wave maps" (SS 6, p. 15)

**Internal evidence.** Fig. S6 compares 12 and 0 dBm. The contrast falls strongly, as expected; the main stripes keep their positions, while the weaker structure in the covered region is hard to compare in C. No wave vectors are extracted for the pair.

**Literature.** None cited.

**Alternatives.** Power-dependent heating or nonlinearity would shift the wavelength; the visible stripes argue against a large shift.

**Standard practice.** Extract k at both powers (P-5).

**Strongest reading.** No large change of the visible wavefront geometry with 12 dB less power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Would settle it:** Quote k at both powers with uncertainties.
- **Summary:** Contrast changes; wavefront geometry looks similar but is not quantified.

### A-07: 2 K thermometry offset

**Claim (verbatim).** "we expect the sample temperature in our measurements to deviate by approximately 2 K from the cryostat set temperature. This offset does not affect our analysis." (SS 5, p. 15)

**Internal evidence.** Fig. S4 compares a 150 nm bowtie on the PCB-mounted sample (Tc 9.1 K) with a ~4 µm film on another chip without PCB (11.5 K). The two differ in thickness and probably growth, so the whole difference need not be thermal.

**Literature.** None cited.

**Alternatives.** A real Tc difference between the two films would give the same observation.

**Standard practice.** Same film measured in both mountings (P-4).

**Strongest reading.** The apparent Tc of the imaged sample is 9.1 K, which is the relevant reference on the set-temperature scale. Refraction trends versus Tset are unaffected; any λ_L(T) comparison would be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SS 5, Fig. S4
- **Would settle it:** Measure one film in both mountings.
- **Summary:** Trends versus set temperature stand; the 2 K offset is not isolated.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
