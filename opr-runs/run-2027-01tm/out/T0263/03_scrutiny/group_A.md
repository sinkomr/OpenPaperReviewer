# Phase 3: Group A, Growth and structure

### A-01: Minimal defects and accurate thickness

**Claim (verbatim).** "achieving minimal defects and accurate layer thickness control" (Abstract, p. 1)

**Internal evidence.** XRD of 4-6 SL films shows no resolved split (Fig. 2b); STEM is shown only for a Bi-excess film (Fig. 1c,d); no 7 SL XRD. Table 1 thicknesses are 52, 64, 84, 94 Å; with 1 SL = 13.6 Å [C-001] these are 3.82, 4.71, 6.18, 6.91 SL, so the deviations (-0.18, -0.29, +0.18, -0.09 SL) exceed the films' own fitted roughness for 4 and 5 SL (about 0.07 SL each); they lie within the 0.07-0.3 SL range of the four films.

**Literature.** Lapano et al. report single-phase MnBi2Te4 XRD for 2.0 < Bi:Mn < 2.6 at 225 °C [C-003], which supports the recipe but is on thicker films.

**Alternatives.** Broad finite-size peaks can hide a dilute intergrowth (A-07); antisites do not split 00l peaks at all.

**Standard practice.** P-9 (intergrowth limit), P-7 (thickness uncertainty): neither gives a defect bound for the measured films.

**Strongest reading.** The stoichiometric 4-6 SL films show no resolved intergrowth splitting, and XRR thickness is within 0.3 SL of the integer target.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 2b
- **Would settle it:** STEM or a quantitative XRD intergrowth/antisite fit on the transport films, and per-film XRR thickness with fit uncertainty.
- **Summary:** Phase purity is shown qualitatively by XRD; defect levels of the transport films are not measured, and thickness is within about 0.3 SL of integer.

### A-02: Self-doping minimized

**Claim (verbatim).** "By optimizing Mn-Bi-Te ratios and growth temperatures, we minimize detrimental self-doping effects" (Abstract, p. 1)

**Internal evidence.** The paper says what it means by self-doping on p. 2: the adjustment of ratios and temperature "minimizes deleterious self-doping effects that give rise to ferromagnetism well below TN". That is defect ferromagnetism, and p. 5 reports that Bi:Mn was reduced until the 006 peak was single (Fig. 2b), which removes the resolved intergrowth splitting. Soft components remain in the odd-layer loops (p. 7), and no transport comparison across growth conditions is shown. Carrier self-doping, the other common reading of the abstract sentence, is not measured: no n, no sheet resistance table. A rough single-slope estimate from Fig. S3 (linear background = symmetrized minus anomalous Rxy at 9 T: 1.7-0.56 = 1.14 kΩ for 4 SL, 1.25-0.95 = 0.30 kΩ for 5 SL; n = B/(eR)) gives about 5e12 and 2e13 cm^-2, both far from compensation and differing by about 4 (reading ±0.05 kΩ; single-carrier assumption).

**Literature.** Zhao et al. find MBE MnBi2Te4 films heavily electron doped [C-001].

**Alternatives.** Multi-band transport would change the slope-based numbers; it does not supply the missing evidence.

**Standard practice.** P-6, P-10: Hall density should be reported for each film.

**Strongest reading.** Bi:Mn was tuned until XRD showed no resolved intergrowth splitting; how much this reduces the defect ferromagnetism, and any effect on carrier density, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: p. 5; paper: Fig. 2b; paper: Fig. S3
- **Would settle it:** Loop decomposition and carrier density versus Mn:Bi ratio and growth temperature.
- **Summary:** XRD-guided tuning removes resolved intergrowth splitting; reduced defect ferromagnetism or carrier doping is not measured across growth conditions.

### A-03: XRD and XRR are quantitative probes

**Claim (verbatim).** "X-ray diffraction and reflectivity provide quantitative measures of film quality and thickness." (Abstract, p. 1)

**Internal evidence.** Fig. 2c fits follow the oscillations; Fig. S2 shows ±0.5 SL offsets fit visibly worse; simulations predict the split seen in the Bi-excess film. Quality from XRD is semi-quantitative (no intergrowth fraction is extracted).

**Literature.** XRR fitting with GenX is a standard procedure (paper ref. [23]).

**Alternatives.** Fit correlations between film and cap are not reported; this affects precision, not the capability.

**Standard practice.** P-7, P-9: uncertainties would strengthen the numbers.

**Strongest reading.** As written, for thickness; quality is assessed mostly by peak shape.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Table 1
- **Summary:** XRR gives film thickness and roughness; XRD with a kinematic model flags intergrowths.

### A-04: Growth temperature window

**Check.** Lapano et al. report Bi2Te3-like peaks at low temperature and MnTe at 250 °C [C-003]. Reference [23] in the list is the GenX reflectivity program, so it is a mis-numbered citation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 5; paper: ref. [23]; C-003
- **Would settle it:** Correct the reference number.
- **Summary:** The window is reported by [19]; [23] is the GenX software paper and does not belong here.

### A-05: Defect types seen by STEM

**Check.** Fig. 1c shows QL layers and Fig. 1d marks bright contrast on Mn sites. No image feature or analysis for vacancies is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d
- **Would settle it:** Mark vacancy contrast or drop the word.
- **Summary:** Intergrowths and antisite contrast are shown; no vacancies are identified.

### A-06: 3 SL simulated splitting

**Check.** In Fig. 2a the 3 SL curve has two maxima near 11.7° and 13.8° (2.1 ± 0.3°, read from the enlarged panel). The decrease of splitting with thickness is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Quote peak positions from the calculation.
- **Summary:** The plotted 3 SL maxima are about 2° apart, not 3°.

### A-07: Single peaks indicate high quality

**Check.** The 4-6 SL 006 peaks are about 2° or more wide, while the simulated single-QL splitting at 6 SL is about 1° (Fig. 2a). Noise and width would hide it. The severity is carried by A-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Fit the measured 00l profiles against the model with the intergrowth fraction free.
- **Summary:** Single broad peaks rule out heavy intergrowth, not a dilute one.

### A-08: Split peak shows intergrowth

**Check.** Fig. 2b shows 6SL-SP maxima near 12° and 14°; the same pattern follows Bi excess in [19] [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** The Bi-excess film shows a clear 006 splitting as expected for intergrowths.

### A-09: XRR thickness values

**Check.** 64 Å / 13.6 Å = 4.71 SL, an offset of -0.29 SL against a listed -0.2 (with the 13.5 Å of the supplement: -0.26). Offsets are deviations from target, not uncertainties; no confidence interval is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; C-001
- **Would settle it:** Fit uncertainties (for example GenX error estimates) and thickness listed to one decimal as measured.
- **Summary:** No fit uncertainty; quoted "error" is the offset from integer and reaches about 0.3 SL for 5 SL.

### A-10: XRR sensitivity

**Check.** The trial curves are at Δ = ±0.5 and ±1 SL only. They do show that half-SL errors are excluded for these fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** Chi-square or figure-of-merit versus thickness in 1 Å steps.
- **Summary:** Fig. S2 tests ±0.5 SL (about 7 Å) steps, which cannot demonstrate sub-ångström or 0.1 SL accuracy.

### A-11: Integer thickness within roughness

**Claim (verbatim).** "the growth rate was then adjusted until the thickness was an integer value up to an accuracy of the typical roughness." (p. 6)

**Internal evidence.** Table 1: 4 SL offset -0.2 SL with roughness 0.1 SL; 5 SL -0.2 listed (-0.3 computed) with 0.1 SL; 6 SL +0.2 with 0.2 SL; only 6 SL (equal) and 7 SL (-0.1 vs 0.3) are within their own roughness. The claim says "typical roughness", and p. 5 states the errors are "within 0.1-0.2 SL, similar to the roughness of 0.1 SL, 0.1 SL, 0.2 SL and 0.3 SL": read as the roughness of the set (0.1-0.3 SL), all listed offsets fall in range.

**Literature.** SL thickness 1.36 nm [C-001].

**Alternatives.** A thickness calibration error (SL height or density fixed at bulk) could shift all values; offsets change sign between films, so one scale factor does not remove them.

**Standard practice.** P-7. If 29% of the "5 SL" area is one layer short it is 4 SL, which mixes parities.

**Strongest reading.** Each film is within about 0.3 SL of its integer target, comparable to the roughness range of the four films but not to the roughness of each film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: p. 5
- **Would settle it:** Say "within 0.3 SL" and state how a 0.2-0.3 SL excess or deficit affects each parity.
- **Summary:** Offsets of 0.2-0.3 SL are comparable to the roughness range of the set but exceed the own 0.1 SL roughness of the 4 and 5 SL films.

### A-12: Step-flow growth

**Check.** Bansal et al. saw RHEED oscillations for Bi2Se3 at low temperature and none at 220 °C, which they read as step flow [C-002]; the analogy is fair but no RHEED data are shown here, and p. 9 attributes the 6 SL response to "island formation common to these materials".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 9; C-002
- **Would settle it:** RHEED images and surface morphology (AFM) of the films.
- **Summary:** Missing oscillations do not establish step flow, and p. 9 invokes island formation.

## Group A summary

- Verdicts: 2 Supported, 10 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-09, A-11
- Registry changes made in this phase: none
