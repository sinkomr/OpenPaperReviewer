# Phase 2: Claims registry

Thirty-eight claims in six groups. Page numbers are those of the arXiv v1 PDF.

## Group A: Platform, devices and method

### A-01
- **Text (verbatim):** "source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2) [12, 16]"
- **Location:** Results, first subsection, p. 4
- **Type:** method
- **Tier:** 2, the mechanism argument needs the contacts to be Ohmic
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; deposition conditions in Methods, p. 11
- **References cited for it:** [12], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-30, P-6

### A-02
- **Text (verbatim):** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects."
- **Location:** Results, first subsection, p. 4
- **Type:** interpretation
- **Tier:** 2, a statement about the interface that later arguments rest on
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-30, P-7

### A-03
- **Text (verbatim):** "The on-chip readout circuit incorporates a 2-μm-thick MBE-grown LT-GaAs layer, whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution [18]."
- **Location:** Results, first subsection, p. 4; Methods, p. 11
- **Type:** method
- **Tier:** 1, a standard sampling technique
- **Headline:** no
- **Evidence offered in the paper:** asserted; the rise of the traces in Fig. 1b is the only visible indication
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-22

### A-04
- **Text (verbatim):** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias"
- **Location:** Abstract; Results, p. 4; Discussion, p. 10
- **Type:** method
- **Tier:** 2, the word "intrinsic" carries the lifetimes and bandwidths
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (schematic), Fig. 1b (transients); Methods, p. 11
- **References cited for it:** [17], [18]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-22, P-23

### A-05
- **Text (verbatim):** "A femtosecond laser operating at a center wavelength of 680 nm (pulse duration ~100 fs, repetition rate 80 MHz) served as the synchronized optical source."
- **Location:** Methods, p. 11
- **Type:** method
- **Tier:** 1, routine description
- **Headline:** no
- **Evidence offered in the paper:** stated in Methods; Fig. 1 caption
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "spectroscopy driven by a mode-locked Ti:sapphire oscillator (800 nm, 80 MHz, 150 fs)"
- **Location:** Methods, p. 12
- **Type:** method
- **Tier:** 1, routine description
- **Headline:** no
- **Evidence offered in the paper:** stated in Methods; Fig. 4 caption gives pump 400 nm and probe 680 nm
- **Supplementary material:** not needed
- **Checklist items:** P-29

## Group B: Zero-bias transient response and bandwidth

### B-01
- **Text (verbatim):** "the time-resolved photocurrent waveforms display an ultrafast pulse rise followed by a rapid exponential decay (Fig. 1b)"
- **Location:** Results, p. 4; Fig. 1b
- **Type:** observation
- **Tier:** 1, a direct description of a plotted trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### B-02
- **Text (verbatim):** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag."
- **Location:** Results, p. 4; Abstract; Fig. 1b
- **Type:** quantity
- **Tier:** 2, new values in an established kind of measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-15, P-19

### B-03
- **Text (verbatim):** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)."
- **Location:** Results, p. 4; Abstract ("translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz"); Fig. 1c
- **Type:** quantity
- **Tier:** 2, a derived figure of merit
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c
- **Depends on:** B-02, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-27

### B-04
- **Text (verbatim):** "conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances"
- **Location:** Results, p. 4
- **Type:** model
- **Tier:** 1, an order-of-magnitude statement from textbook relations
- **Headline:** no
- **Evidence offered in the paper:** asserted without a calculation
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-05
- **Text (verbatim):** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport [14]."
- **Location:** Results, pp. 4-5
- **Type:** interpretation
- **Tier:** 3, an inference of mechanism from a response time alone
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, 1c
- **References cited for it:** [14]
- **Depends on:** B-02, B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-23

## Group C: Tests of the transport mechanism

### C-01
- **Text (verbatim):** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]."
- **Location:** Results, second subsection, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, a control measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (WSe2/Au trace)
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-30

### C-02
- **Text (verbatim):** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)"
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, a direct description of a plotted trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; also Fig. 1b, Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-03
- **Text (verbatim):** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, an inference from one two-device comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (schematic), Fig. 2b
- **References cited for it:** [16]
- **Depends on:** A-01, A-02, C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### C-04
- **Text (verbatim):** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel"
- **Location:** Results, p. 6; Fig. 2d
- **Type:** observation
- **Tier:** 1, a direct description of a plotted profile
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, 2d
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-24

### C-05
- **Text (verbatim):** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile (Fig. 2d)"
- **Location:** Results, p. 6; Fig. 2c inset; Abstract ("position-independent")
- **Type:** observation
- **Tier:** 2, the observation the mechanism argument rests on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c and its inset
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-24

### C-06
- **Text (verbatim):** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit"
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, an inference from the position scan
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **References cited for it:** [5]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-07
- **Text (verbatim):** "The slow component scales linearly with the applied bias and reverses polarity under opposite voltages, consistent with conventional electric-field-driven photoconductive (PC) drift."
- **Location:** Results, p. 6; Fig. 3a-d, 3f
- **Type:** observation
- **Tier:** 1, a standard bias dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f; Fig. 3a-d
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-26

### C-08
- **Text (verbatim):** "the fast component exhibits complete bias immunity: its polarity, amplitude, … remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)"
- **Location:** Results, p. 6; Fig. 3; Abstract ("bias-immune")
- **Type:** observation
- **Tier:** 2, the second observation the mechanism argument rests on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a, 3c, 3e
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-21, P-26

### C-09
- **Text (verbatim):** "its polarity, … and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)"
- **Location:** Results, p. 6; Fig. 3 and its caption
- **Type:** observation
- **Tier:** 2, split from C-08: the lifetime part of the same sentence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e according to its caption; Fig. 3a, 3c
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-26

### C-10
- **Text (verbatim):** "Bi-exponential fitting deconvolves the transient current into distinct fast (Ifast) and slow (Islow) channels (Fig. 3b)."
- **Location:** Results, p. 6; Fig. 3a-d
- **Type:** method
- **Tier:** 1, a routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-d
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-26

## Group D: Mechanism

### D-01
- **Text (verbatim):** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport"
- **Location:** Abstract; Results, p. 6
- **Type:** interpretation
- **Tier:** 2, exclusion of one class of mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, Fig. 3
- **Depends on:** A-01, A-02, C-03, C-05, C-08, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### D-02
- **Text (verbatim):** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism"
- **Location:** Abstract; Title; Results, p. 6 ("demonstrate that charge transfer is driven by hot-carrier super-diffusion [14]"); Discussion, p. 10
- **Type:** interpretation
- **Tier:** 3, identifies a specific non-equilibrium transport mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 and 3 by elimination; no direct measurement
- **References cited for it:** [11], [14], [21]
- **Depends on:** D-01, D-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-23, P-25

### D-03
- **Text (verbatim):** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]"
- **Location:** Results, p. 6
- **Type:** citation
- **Tier:** 2, a number imported to carry the mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted on the cited references
- **References cited for it:** [14], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

## Group E: Phonon bottleneck

### E-01
- **Text (verbatim):** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]"
- **Location:** Results, third subsection, p. 9
- **Type:** citation
- **Tier:** 1, a property of the known phonon dispersion
- **Headline:** no
- **Evidence offered in the paper:** "Fig. 4a" and refs. [5], [6]
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-02
- **Text (verbatim):** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]."
- **Location:** Results, p. 9
- **Type:** model
- **Tier:** 2, the physical basis of the bottleneck
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4b (schematic)
- **References cited for it:** [23], [24], [27]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16

### E-03
- **Text (verbatim):** "we performed transient differential reflectance (ΔR/R0) pump-probe spectroscopy across MoS2 flakes of varying thicknesses (5 nm, 13 nm, and 30 nm)"
- **Location:** Results, p. 9; Fig. 4a; Methods, p. 12
- **Type:** method
- **Tier:** 1, a routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### E-04
- **Text (verbatim):** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies"
- **Location:** Results, p. 9; Fig. 4a, 4c
- **Type:** quantity
- **Tier:** 2, a quantity extracted from the kinetics and given a physical name
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (kinetics), Fig. 4c (values)
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-17, P-28

### E-05
- **Text (verbatim):** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)"
- **Location:** Results, p. 9; Abstract ("quantitatively synchronized"); Fig. 4c
- **Type:** comparison
- **Tier:** 2, agreement between two measured time constants
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-19, P-21, P-29

### E-06
- **Text (verbatim):** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction"
- **Location:** Results, p. 9; Title; Abstract; Discussion, p. 10
- **Type:** interpretation
- **Tier:** 3, a causal mechanism inferred from a three-point correlation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [23], [24], [27]
- **Depends on:** E-02, E-04, E-05, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-28

### E-07
- **Text (verbatim):** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 1, a property of a known phonon dispersion
- **Headline:** no
- **Evidence offered in the paper:** asserted on refs. [5], [6]
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 2, a material comparison imported by citation
- **Headline:** no
- **Evidence offered in the paper:** asserted on ref. [28]
- **References cited for it:** [28]
- **Depends on:** E-07
- **Supplementary material:** not needed

### E-09
- **Text (verbatim):** "Comparative measurements on MoSe2 corroborate this phonon-governed transport framework."
- **Location:** Results, p. 9; Fig. 1b
- **Type:** interpretation
- **Tier:** 2, a two-material comparison used as corroboration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (one MoSe2/Ag trace)
- **Depends on:** B-02, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19

## Group F: Background, novelty and significance

### F-01
- **Text (verbatim):** "the intrinsic room-temperature band-edge drift mobility of TMDCs is modest (typically 10-100 cm2V-1s-1) [5,6]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, a background value
- **Headline:** no
- **Evidence offered in the paper:** refs. [5], [6]
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, a background statement
- **Headline:** no
- **Evidence offered in the paper:** refs. [7], [8]
- **References cited for it:** [7], [8]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "have remained elusive due to the lack of direct time-domain experimental interrogation"
- **Location:** Introduction, p. 2; also p. 3 ("an experimental blind spot")
- **Type:** significance
- **Tier:** 2, a claim of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [13], [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-04
- **Text (verbatim):** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices."
- **Location:** Abstract; Results, p. 9; Discussion, p. 10
- **Type:** significance
- **Tier:** 3, a general design principle drawn from the results
- **Headline:** no. It is the abstract's closing sentence, but it states an implication of E-05 and E-06 and reports no result of its own; the title and the abstract's results stand or fall with those claims, not with this one
- **Evidence offered in the paper:** Fig. 4c; Fig. 1b
- **Depends on:** E-05, E-06, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-05
- **Text (verbatim):** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]"
- **Location:** Discussion, p. 10
- **Type:** significance
- **Tier:** 2, a device-level summary
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, 1c
- **References cited for it:** [1], [7], [12]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional transition metal dichalcogenides (TMDCs) are promising…" | F-01, F-02 |
| Abstract 2: "Here, by combining on-chip terahertz optoelectronic sampling…" | A-01, A-02, A-03, A-04 |
| Abstract 3: "The devices achieve ultrafast relaxation lifetimes…" | B-01, B-02, B-03 |
| Abstract 4: "Spatial scanning and bias-dependent measurements show…" | C-05, C-06, C-08, C-09, D-01, D-02 |
| Abstract 5: "Furthermore, ultrafast pump-probe spectroscopy reveals…" | E-03, E-04, E-05, E-06 |
| Abstract 6: "Our findings establish phonon engineering…" | F-04 |
| Discussion 1: "By combining on-chip terahertz optoelectronic sampling…" | A-01, A-04 |
| Discussion 2: "Quantitative cross-validation between bias-dependent electrical sampling…" | C-05, C-08, D-01, D-02, D-03 |
| Discussion 3: "Critically, the operational timescale of this ultrafast optoelectronic conversion…" | E-02, E-05, E-06 |
| Discussion 4: "This correlation establishes a direct physical mapping…" | E-05, E-06 |
| Discussion 5: "From an engineering perspective, phonon-bottleneck-regulated…" | B-03, B-05, F-05 |
| Discussion 6: "More fundamentally, these insights establish…" | F-04 |
| Discussion 7: "Rather than relying on electrostatic gating…" | E-07, E-09, F-04 |
| Discussion 8: "This provides a viable blueprint…" | F-04 |
| Results, p. 6: "These observations—barrier suppression, spatial lifetime invariance, and bias immunity…" | C-03, C-06, C-08, D-02 |
| Results, p. 9: "Together, these cross-thickness and cross-material findings establish…" | E-09, F-04 |

Claims not tied to an abstract or Discussion sentence, and why they are registered: A-05, A-06 (methods), B-04 (premise of B-05), C-01, C-02, C-04, C-07, C-10 (controls and fits behind Group C), E-01, E-08 (premises of the phonon argument), F-03 (novelty).

## Reading list for Phase 4

High priority from Phase 1: [14], [21], [28] (not found as cited), [7], [5], [23]. Added from this registry: [20] (bears on A-02, a premise of headline claim D-01) and [15] (bears on F-03).
