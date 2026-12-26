# Group B: ToF-ERDA profiling of the stack

### B-01: Layers resolved in Fig. 2

**Claim (verbatim).** "The resulting elemental profiles shown in Fig. 2 clearly resolve the multilayer architecture: Cu identifies the current collectors, Co the LCO cathode layer, P, Ge, and Al the LAGP electrolyte." (p. 4)

**Internal evidence.** The sequence Cu, Co, P/Ge, Fe, Cu, Al is visible in Fig. 2. The layers are broad and overlap. Peak values read from Fig. 2 (± 0.5 at.%, ± 50 x 10^15 at/cm^2): P 9.7 at 3160, Ge 5.9 at 3040, Fe 11.8 at 3680, second Cu 35.8 at 4080. Nominal LAGP (Li1.5Al0.5Ge1.5P3O12) holds 16.2 at.% P and 8.1 at.% Ge; nominal Fe2O3 holds 40 at.% Fe. The observed peaks are 60 to 70% (P, Ge) and 30% (Fe) of those, so the LAGP and especially the Fe2O3 layer are not resolved as separate plateaus: they are thinner than, or intermixed over, the depth resolution. Al in Fig. 2 rises to ~34 at.% at 6000 and is the substrate (Al2O3); it does not identify the LAGP, where Al is 2.7 at.% nominal.

**Literature.** Not needed.

**Alternatives.** Intermixing, roughness and depth-resolution broadening all produce the same shape; the paper does not separate them.

**Standard practice.** A stated depth resolution and layer thicknesses (P-24).

**Strongest reading.** The elements identify the sequence of layers, with strong overlap between LAGP, Fe2O3 and the lower Cu collector; Al marks the substrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 5
- **Would settle it:** a depth profile of single-layer reference films, or cross-sectional TEM of the stack.
- **Summary:** The layer sequence is visible but LAGP and Fe2O3 are not resolved from each other or from the lower Cu, and Al marks the substrate.

### B-02: Li "concentrated primarily at the cathode/electrolyte interface"

**Claim (verbatim).** "Lithium is concentrated primarily at the cathode/electrolyte interface" (p. 4)

**Internal evidence.** In Fig. 2 the Li curve follows the Co curve: Li peaks at ~20.8 at.% at 1885 x 10^15 at/cm^2 and Co at ~19 at.% at the same depth (Li/Co ≈ 1.1, as in LiCoO2). Li falls to 8.6 at.% at 2800 and 4.4 at.% at 3100, where P and Ge peak. The LCO/LAGP crossover (Co falling, P and Ge rising) is at ~2700 to 3100. So the Li maximum lies about 800 to 1200 x 10^15 at/cm^2 (roughly 70 to 100 nm) shallower than that interface, inside the cathode layer. In Fig. 3 (0 V 1st) the Li plateau spans ~2000 to 3300.

**Literature.** Not needed.

**Alternatives.** None for the position: it is read from the paper's own figure.

**Standard practice.** Compare layer boundaries (Co, P, Ge edges) with the Li profile.

**Strongest reading.** Li sits in the LCO layer, as expected for LiCoO2, with the Li profile ending at the LCO/LAGP interface; it is not concentrated at the interface.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 5
- **Would settle it:** the Li and Co profiles with their uncertainties and the interface position stated.
- **Summary:** In Fig. 2 Li tracks Co and peaks inside the LCO layer, 70 to 100 nm above the LCO/LAGP crossover.

### B-03: Li signal in the Fe2O3 layer in the as-deposited state

**Check.** In Fig. 3 the black (0 V 1st) curve stays at about 3 at.% (± 0.3) at 4500 to 5000 and falls to about 1.6 at.% at 6000 to 6500 (x 10^15 at/cm^2), and is about 11 to 13 at.% at 3500 to 3700, where Fe peaks (Fig. 2). So a Li signal is present in the Fe2O3 and beyond. Whether it is intermixing or the resolution tail of LCO/LAGP Li is not decided; the claim says only "a measurable signal extends into" the layer, and that is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows a Li signal of several at.% at depths where Fe2O3 and the lower collector are.

### B-04: ToF-ERDA with "nanometer-scale resolution"

**Claim (verbatim).** "enables the acquisition of quantitative multi-element depth profiles with high sensitivity to lithium and nanometer-scale resolution [13–16]" (p. 3)

**Internal evidence.** No depth resolution is stated and no resolution test is shown. The depth axis is in 10^15 at/cm^2 and is not converted to nm. The widest edge visible gives an upper limit: the top Cu/LCO edge in Fig. 2 falls from ~89 to ~10 at.% between ~900 and ~1850 x 10^15 at/cm^2, a width of about 950 ± 150 x 10^15 at/cm^2, or 80 to 110 nm at 0.9 x 10^23 atoms/cm^3 (this includes layer roughness and intermixing, so it is an upper limit on the resolution, not the resolution). The Li front edge of Fig. 3 rises over the same range. The LAGP and Fe2O3 layers are not resolved from each other (B-01).

**Literature.** [13] (C-001), read at abstract level, reports for Li depth profiling in thin-film batteries a best-case depth resolution of 120 x 10^15 atoms/cm^2 for conventional TOF-ERDA with a solid-state detector and light primary ions (O) at grazing incidence, and states that TOF-ERDA produced significantly higher beam damage in batteries than the other techniques. That is about 10 nm (at 1.2 x 10^23 cm^-3), under different ions, energies and detectors from the paper's 45 MeV iodine with a ToF telescope. The instrument papers [14] to [16] were not read.

**Alternatives.** Resolution of a few nm at surface depth is plausible for ToF-ERDA in general; at 2700 x 10^15 at/cm^2 depth, below ~100 nm of Cu, straggling and multiple scattering widen it.

**Standard practice.** State the depth resolution at the depth of interest (P-24).

**Strongest reading.** The profiles are depth-resolved, with a resolution not shown and at least tens of nm for the interfaces visible in Fig. 2. "Nanometer-scale" can only be taken as "tens of nm".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 5; C-001
- **Would settle it:** a depth-resolution measurement at the LCO/LAGP depth, from a reference stack with a sharp known interface, with the nm conversion.
- **Summary:** Depth resolution is not stated; the visible edges are 80 to 110 nm wide, and [13] reports about 10 nm only under optimized conditions.

### B-05: ERDA concentrations are quantitative

**Claim (verbatim).** "ToF-ERDA provides quantitative, depth-resolved lithium concentrations across the multilayer stack" (p. 7)

**Internal evidence.** No uncertainty on any concentration is given, and no calibration of the energy, time-of-flight or concentration scale. The summed Fig. 3 Li inventory (about 5.1 to 5.2 x 10^17 cm^-2) is 23 times the NDP value (A-04), so the two quantitative statements in the paper cannot both hold; which one is wrong is judged under A-04. For the ERDA scale: the Li/Co ratio in the LCO layer of Fig. 2 is about 1.05 (Li 20.4 and Co 19.6 at.% at 1900 x 10^15 at/cm^2), as in LiCoO2, and the depth axis of Fig. 2 agrees with the stated stack thickness of about 450 nm within a factor of about 1.3 (A-03). The closure of the plotted species at about 100 at.% (Li 21 + Co 19 + O ~45 + Cu ~9 + H ~4 at 1900) is by construction of an ERDA analysis and is not an independent check. Against it: no uncertainty, no calibration or processing description.

**Literature.** [13] (C-001) reports high ERDA beam damage to batteries and loss of coincidence counts through multiple scattering; it does not give the paper's conditions.

**Alternatives.** The NDP value is wrong (A-04); the ERDA scale is wrong.

**Standard practice.** Concentrations with uncertainties and a calibration check against a standard (P-3, P-5).

**Strongest reading.** The ERDA profiles give a plausible absolute scale (Li/Co about 1; depth axis consistent with the stated thickness to about 30%) and consistent relative compositions; uncertainties and calibration are not shown, and the absolute Li total conflicts with the NDP value (A-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2 and Fig. 3, p. 3, p. 4; C-001
- **Would settle it:** concentration uncertainties and a measurement of a reference film of known Li content.
- **Summary:** The ERDA scale is plausible (Li/Co about 1; depth axis matches the stated thickness) but no uncertainty or calibration is given, and its Li integral is 23 times the NDP total.
- **Phase 7 re-rating:** first rated Unsupported, Major. Lowered because the missing uncertainty and calibration are a caveat after which the relative results (the 9.3%, the profile shapes) stand, and the 23-fold conflict with NDP is already carried by A-04, D-04 and D-05; the evidence that answers the objection is Fig. 2 (p. 5; Li/Co about 1.05) and the thickness on p. 3.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
