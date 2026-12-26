# Group A: Growth and composition

### A-01: 28Si purity 99.997 % and 29Si "below 30 ppm"

**Claim (verbatim).** "Secondary-ion mass spectrometry (SIMS) confirms an epilayer 28 Si isotopic purity of 99.997%, with 29 Si suppressed below 30 ppm." (Abstract; p. 2; Fig. 1a)

**Internal evidence.** Fig. 1a labels the 29Si level "29 ppm" and 30Si "1 ppm". Digitising the plotted 29Si trace between 10 and 80 nm (log axis, calibrated on the 10^-2 %, 10^-3 %, 10^-4 % gridlines, ±2 px) gives a point-to-point range ≈ 19–130 ppm, log-mean ≈ 37 ppm and arithmetic mean ≈ 39 ppm, with ≈ ±5 ppm from the calibration; the label arrow tip sits at ≈ 45 ppm. The label and the trace therefore differ by ≈ 8–10 ppm, more than the reading uncertainty. The 30Si trace sits on a floor (≈ 0.8–2.5 × 10^-4 %, i.e. 1–2.5 ppm) with the same value repeated over many points, as expected at a detection or counting limit. The text itself says the values are "nominal values calibrated against standard samples; the relative uncertainty increases near the SIMS detection limit", but gives no detection limit, no standard, no uncertainty. The precursor assay (p. 2: 29Si 0.00221 ± 0.00025 % = 22.1 ± 2.5 ppm, 30Si 0.7 ppm) is consistent with a layer in the tens of ppm. 28Si = 100 % − (29Si + 30Si): with 29 ppm and 1 ppm this is 99.997 %; with 39 ppm and 1.5 ppm it is 99.996 %.

**Literature.** The paper compares with laboratory enrichment [7,8,10] but not with the industrial CVD report in its own list (reference [11], whose title gives 99.992 %, C-004, record only). Sabbagh et al. (C-001) report SIMS 29Si of 0.08 % (800 ppm) and state detection limits for C and O, a level of SIMS reporting this paper does not give. A value of tens of ppm is not implausible for a precursor of 22.8 ppm total.

**Alternatives.** SIMS 29Si at tens of ppm is exposed to hydride interference (28SiH+ at mass 29) and to background in the instrument; the paper does not say how these were excluded or whether the level is at the instrument floor.

**Standard practice.** A ppm-level isotope claim normally gives the SIMS conditions, the standard, the detection limit and an uncertainty (P-24); also chemical impurities (P-25); none are given.

**Strongest reading.** The epilayer is highly enriched, with 29Si at the few-tens-of-ppm level (≈ 30–40 ppm as plotted) and 28Si ≈ 99.996–99.997 %. "Below 30 ppm" as an upper bound is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a (trace versus label), p. 2 (uncertainty statement); C-001
- **Would settle it:** a SIMS (or another isotope-ratio) measurement with stated detection limit, calibration standard and uncertainty on the 29Si level, with the mean taken over a stated depth range.
- **Summary:** Highly enriched layer is shown; the plotted 29Si trace reads ≈ 37 ± 5 ppm against the "29 ppm" label and has no stated uncertainty.

### A-02: precursor assay

**Check.** The precursor assay (28Si 99.99772 ± 0.00025 %, 29Si 22.1 ± 2.5 ppm) is given with uncertainties and its components sum correctly (99.99772 + 0.00221 + 0.00007 = 100.00000). Method, instrument and spectra are not given, but this is a routine assay and the value is consistent with the SIMS level (A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine gas assay with uncertainties, internally consistent and consistent with the layer.

### A-03: transition width at the substrate interface

**Claim (verbatim).** "This sharp concentration gradient reflects a well-defined, diffusion-limited interface formed during growth." (p. 2; Fig. 1a)

**Internal evidence.** In Fig. 1a the 29Si level rises from ≈ 10^-2 % to ≈ 4.7 % between ≈ 83 and ≈ 92 nm, a ≈ 9–12 nm transition. The observation stands. "Diffusion-limited … formed during growth" is an interpretation: the transition width of a SIMS profile is the sum of sputter-induced mixing, crater roughness, and the actual interface; the paper separates none of them and gives no depth resolution (the as-grown superlattice in Fig. 1b shows the same kind of broadening, which the paper itself attributes "mainly to instrumental cascade mixing").

**Alternatives.** Instrumental mixing and roughness; growth-start transients at the FZ/epi interface; interdiffusion at 650 °C (probably small).

**Standard practice.** Interface width from SIMS is quoted as an upper bound unless depth resolution is measured (P-26).

**Strongest reading.** The enriched layer is ≈ 83–90 nm thick and the transition to natural silicon is ≲ 10 nm wide by SIMS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; Sec. II.A p. 3 (instrumental mixing statement)
- **Would settle it:** SIMS depth-resolution calibration or cross-section TEM/EDS of the interface.
- **Summary:** The transition is observed; its "diffusion-limited interface formed during growth" origin cannot be separated from SIMS broadening.

### A-04: "atomically abrupt interfaces"

**Claim (verbatim).** "the high-contrast compositional modulation confirms atomically abrupt interfaces and excellent growth-control precision [12]" (p. 3; Fig. 1b)

**Internal evidence.** Fig. 1b shows the topmost 10 nm layer at 99.99 % 28Si but the embedded 10 nm layers at only 98.96 % and 98.95 % (29Si minima ≈ 0.6 %, 30Si ≈ 0.4 %, about two orders of magnitude above the top layer), and rounded peaks. The text attributes the smoothing "mainly to instrumental cascade mixing during SIMS sputtering and to weak thermal interdiffusion". A profile whose 10 nm layers are smoothed by instrumental mixing cannot confirm atomic-scale abruptness; it gives an upper bound on interface width of order the layer thickness. The layers are also not at the nominal isotopic composition. Reference [12] (Klos et al.; not on the Phase 4 reading list, opened in Phase 7 as C-007) studies Si/SiGe wells and reports that ToF-SIMS interface widths (> 1.5 nm, dominated by 3.2 nm crater roughness) exceed atom-probe widths (≈ 0.3–1 nm); this agrees with the point made here, and is not a measurement on this stack.

**Alternatives.** Any interface width up to several nm gives the same SIMS profile at 10 nm periodicity.

**Standard practice.** Interface abruptness at the atomic scale requires atom-probe, high-resolution STEM-EELS, or a depth-resolution calibration, not SIMS of 10 nm layers (P-26).

**Strongest reading.** The superlattice shows periodic isotope modulation at 10 nm with interface broadening of at most a few nm, dominated by the instrument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; p. 3 (the paper's own instrumental-mixing statement); C-007
- **Would settle it:** cross-sectional STEM or atom-probe composition profile of the superlattice.
- **Summary:** SIMS of 10 nm layers with stated instrumental smoothing cannot show atomic abruptness.

### A-05: surface roughness

**Check.** AFM insets in Fig. 1a (0.07 nm) and Fig. 1b (0.08 nm), 10 µm scans, and the as-grown reference in Fig. 3a (0.08 nm) agree with each other and with the text. Colour scales (±0.3 nm) are consistent with RMS ≈ 0.1 nm. Fig. 3a and the Fig. 1b inset are different images of the same nominal value; they are not the same data (different noise pattern).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The AFM images show a smooth surface with RMS 0.07–0.08 nm, consistent across Fig. 1 and Fig. 3.

### A-06: "strain-free, defect-free"

**Claim (verbatim).** "The atomically flat, strain-free, defect-free interfaces revealed by AFM and HRTEM confirm that isotopic engineering at this purity does not compromise crystalline perfection" (Discussion p. 7; Sec. II.A; Fig. 2)

**Internal evidence.** Fig. 2b–d are lattice images with fields of view of a few nm (1 nm scale bars) at three places, with FFT insets. They show an ordered diamond lattice in those fields. A few-nm field of view cannot establish the absence of dislocations or point defects at levels relevant to devices, nor "strain-free" at the 10^-3–10^-4 level (spot splitting in an FFT of a few-nm image is insensitive to that). Fig. 2b has a dark band across ≈ 40 % of the field, not discussed. The panel (a) schematic shows a single 28Si layer, while the caption says "28Si/natSi epitaxial heterostructure" and the text speaks of the "superlattice"; which sample was imaged is unclear. No cross-section is shown at the 28Si/natSi interface, and the paper offers no defect density measurement. Isotopic strain between 28Si and natSi is expected to be negligible by lattice-constant considerations, so the "no strain" finding tests nothing the physics left open.

**Alternatives.** Defects elsewhere on the sample, in the thermal oxide region, or at the 83 nm interface would not be seen.

**Standard practice.** Comparable work reports large-area cross-section TEM or defect-etch counts; Sabbagh et al. (C-001) report TEM showing no visible dislocations or stacking faults in their epilayer.

**Strongest reading.** HRTEM at three places shows ordered lattice without visible defects in the imaged nm-scale fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (1 nm scale bars; sample ambiguity); C-001
- **Would settle it:** low-magnification cross-section TEM over microns, plus XRD rocking curves, on the wafer used for the devices.
- **Summary:** Lattice images show order at nm scale only; "strain-free, defect-free" over the layer is not shown.

### A-07: industrial RPCVD growth on FZ-Si

**Check.** The Methods and Sec. II.A give the substrate (FZ-Si, > 10,000 Ω·cm), growth temperature (650 °C), precursor, and thicknesses; the Fig. 1a inset photo is labelled "200 mm" while the caption says "8-inch" (consistent). "Industrial" describes the reactor type; reactor model, pressure, growth rate and wafer-uniformity data are not given (the Discussion acknowledges uniformity and thickness control are not demonstrated). The growth itself is reported with data. Purity depends on A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The growth of the described layers on FZ-Si by RPCVD is reported with conditions and data; "high-purity" rests on A-01.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05, A-07
- Registry changes made in this phase: none
