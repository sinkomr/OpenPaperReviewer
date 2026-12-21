# Phase 2: Claims registry

41 claims in six groups. Page numbers are those of the arXiv PDF. No supplementary material exists for this paper, so every entry reads "not needed".

## Group A: Platform and contacts

### A-01
- **Text (verbatim):** "we implemented an on-chip terahertz time-domain optoelectronic sampling platform coupled with a low-temperature-grown GaAs (LT-GaAs) photoconductive switch"
- **Location:** Results, p. 4; Fig. 1a; Methods, pp. 11-12
- **Type:** method
- **Tier:** 1, an established sampling technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (schematic); Methods
- **References cited for it:** [17], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-24

### A-02
- **Text (verbatim):** "Mechanically exfoliated, unencapsulated TMDC flakes were integrated onto 285-nm SiO2/Si substrates, with source and drain electrodes deposited via vacuum thermal evaporation"
- **Location:** Results, p. 4; Methods, p. 11
- **Type:** method
- **Tier:** 1, standard fabrication
- **Headline:** no
- **Evidence offered in the paper:** Methods (procedure and parameters)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-19

### A-03
- **Text (verbatim):** "whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution [18]"
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 2, a performance figure for the instrument that the fastest lifetime depends on
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-23

### A-04
- **Text (verbatim):** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2, a statement about the contacts that the mechanism argument starts from
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Fig. 2a is a schematic
- **References cited for it:** [12], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-27

### A-05
- **Text (verbatim):** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias"
- **Location:** Abstract; restated in Discussion, p. 10
- **Type:** method
- **Tier:** 2, a new use of the technique whose "intrinsic" label needs the instrument response
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b; Methods
- **References cited for it:** [12], [17], [18]
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-23, P-24, P-25

## Group B: Zero-bias transients, lifetimes and bandwidths

### B-01
- **Text (verbatim):** "the time-resolved photocurrent waveforms display an ultrafast pulse rise followed by a rapid exponential decay"
- **Location:** Results, p. 4; Fig. 1b
- **Type:** observation
- **Tier:** 1, a description of the plotted traces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-02
- **Text (verbatim):** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface"
- **Location:** Results, p. 4; Abstract; Fig. 1b
- **Type:** quantity
- **Tier:** 2, a new measured value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b (label), Fig. 2b, Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-10, P-15, P-19

### B-03
- **Text (verbatim):** "Deconvolution yields characteristic relaxation lifetimes of … 14.2 ps for MoSe2/Ag."
- **Location:** Results, p. 4; Abstract; Fig. 1b
- **Type:** quantity
- **Tier:** 2, a new measured value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b (label)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-10, P-19, P-23

### B-04
- **Text (verbatim):** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively"
- **Location:** Results, p. 4; Abstract; Fig. 1c
- **Type:** quantity
- **Tier:** 2, a derived device figure of merit
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-10, P-16, P-29

### B-05
- **Text (verbatim):** "relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, a stated relation between two reported quantities
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, Fig. 1c
- **Depends on:** B-02, B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-29

### B-06
- **Text (verbatim):** "In layered semiconductors with room-temperature mobilities below 100 cm²V⁻¹s⁻¹, conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances."
- **Location:** Results, p. 4
- **Type:** model
- **Tier:** 1, a textbook estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-07
- **Text (verbatim):** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits"
- **Location:** Results, pp. 4-5; restated in Discussion, p. 11
- **Type:** interpretation
- **Tier:** 2, a conclusion about transport drawn from a pulse duration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b-c
- **References cited for it:** [14]
- **Depends on:** B-04, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13

## Group C: Schottky comparison, position scan and bias dependence

### C-01
- **Text (verbatim):** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]."
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, a comparison device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (WSe2/Au trace)
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### C-02
- **Text (verbatim):** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails"
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, a description of the plotted trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-25

### C-03
- **Text (verbatim):** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, one of three stated pillars of the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-b
- **References cited for it:** [16]
- **Depends on:** A-04, C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-27

### C-04
- **Text (verbatim):** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel"
- **Location:** Results, p. 6; Fig. 2c-d
- **Type:** observation
- **Tier:** 1, a description of a plotted profile
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17, P-28

### C-05
- **Text (verbatim):** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile"
- **Location:** Results, p. 6; Fig. 2c inset; Abstract ("position-independent")
- **Type:** observation
- **Tier:** 2, a new observation that the mechanism rests on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c and its inset
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-20, P-22, P-28

### C-06
- **Text (verbatim):** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit"
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, one of three stated pillars of the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c-d
- **References cited for it:** [5]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-28

### C-07
- **Text (verbatim):** "Bi-exponential fitting deconvolves the transient current into distinct fast (Ifast) and slow (Islow) channels"
- **Location:** Results, p. 6; Fig. 3a-d
- **Type:** observation
- **Tier:** 1, a decomposition visible in the raw traces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-d
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-08
- **Text (verbatim):** "The slow component scales linearly with the applied bias and reverses polarity under opposite voltages"
- **Location:** Results, p. 6; Fig. 3f
- **Type:** observation
- **Tier:** 1, the ordinary behaviour of photoconduction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-d, 3f
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-22

### C-09
- **Text (verbatim):** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias"
- **Location:** Results, p. 6; Fig. 3; Abstract ("bias-immune")
- **Type:** observation
- **Tier:** 2, a new observation that the mechanism rests on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a-e
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-20, P-22

## Group D: Mechanism

### D-01
- **Text (verbatim):** "this response is position-independent and bias-immune, ruling out conventional drift-limited transport"
- **Location:** Abstract; Results, p. 6
- **Type:** interpretation
- **Tier:** 2, an exclusion argument
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 and 3
- **Depends on:** A-04, C-03, C-05, C-06, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-12

### D-02
- **Text (verbatim):** "These observations—barrier suppression, spatial lifetime invariance, and bias immunity— demonstrate that charge transfer is driven by hot-carrier super-diffusion [14]."
- **Location:** Results, p. 6; Title; Abstract; Discussion, p. 10
- **Type:** interpretation
- **Tier:** 3, a transport mechanism lasting tens of picoseconds that no measurement in the paper observes directly
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 and 3 (indirect)
- **References cited for it:** [14]; [11], [21] in the Discussion
- **Depends on:** C-03, C-06, C-09, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-13, P-14

### D-03
- **Text (verbatim):** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]"
- **Location:** Results, p. 6
- **Type:** citation
- **Tier:** 2, a transport property taken from other work
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [14], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-04
- **Text (verbatim):** "Driven by the steep electronic thermodynamic gradient (∇Te) at the illuminated interface, these energetic carriers diffuse super-diffusively into the metal contact prior to energy relaxation, enabling multi-GHz bandwidths in low-mobility TMDCs [14]."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 3, the detailed microscopic picture
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Fig. 2a schematic
- **References cited for it:** [14]
- **Depends on:** D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12

### D-05
- **Text (verbatim):** "ultrafast optical pump-probe spectroscopy has revealed non-equilibrium hot-carrier energy relaxation and super-diffusive transport within TMDCs [13,14]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, a statement of prior work
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [13], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group E: Phonon bottleneck and pump-probe

### E-01
- **Text (verbatim):** "in typical low-dimensional systems, hot carriers rapidly cool within hundreds of femtoseconds"
- **Location:** Results, pp. 8-9
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [25] (cited two sentences later)
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]"
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 1, a property of the MoS2 phonon dispersion
- **Headline:** no
- **Evidence offered in the paper:** "Fig. 4a", which shows something else
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-32

### E-03
- **Text (verbatim):** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2, the physical basis offered for the bottleneck
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [23]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-32

### E-04
- **Text (verbatim):** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales"
- **Location:** Results, p. 9; Fig. 4b
- **Type:** interpretation
- **Tier:** 3, a hot-phonon population that keeps carriers hot for tens of picoseconds
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (schematic)
- **References cited for it:** [14], [24], [27]
- **Depends on:** D-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-32

### E-05
- **Text (verbatim):** "we performed transient differential reflectance (ΔR/R0) pump-probe spectroscopy across MoS2 flakes of varying thicknesses (5 nm, 13 nm, and 30 nm)"
- **Location:** Results, p. 9; Fig. 4a; Methods, p. 12
- **Type:** method
- **Tier:** 1, a standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; Methods
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-06
- **Text (verbatim):** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies"
- **Location:** Results, p. 9; Fig. 4a, 4c
- **Type:** quantity
- **Tier:** 2, a fitted time constant given a specific physical meaning
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Fig. 4c
- **References cited for it:** [26]
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-10, P-17, P-30, P-31

### E-07
- **Text (verbatim):** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses"
- **Location:** Results, p. 9; Fig. 4c; Abstract ("quantitatively synchronized")
- **Type:** comparison
- **Tier:** 3, the quantitative link on which the title rests
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-11, P-19, P-20, P-22

### E-08
- **Text (verbatim):** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)."
- **Location:** Results, p. 9; Title; Abstract; Discussion, p. 10
- **Type:** interpretation
- **Tier:** 3, a causal conclusion drawn from agreement between two time constants
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [23], [24], [27] in the Discussion
- **Depends on:** E-04, E-06, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-13

### E-09
- **Text (verbatim):** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]. This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 2, material properties taken from other work
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [5], [6], [28]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-32

### E-10
- **Text (verbatim):** "Comparative measurements on MoSe2 corroborate this phonon-governed transport framework."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2, a cross-material test of the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b-c (one MoSe2/Ag trace)
- **Depends on:** B-03, E-08, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-15, P-19

## Group F: Premises, novelty and significance

### F-01
- **Text (verbatim):** "the intrinsic room-temperature band-edge drift mobility of TMDCs is modest (typically 10-100 cm2V-1s-1) [5,6]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-02
- **Text (verbatim):** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [7], [8]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "these obstacles have rendered the non-equilibrium hot-carrier extraction dynamics at TMDC interfaces an experimental blind spot"
- **Location:** Introduction, p. 3
- **Type:** significance
- **Tier:** 2, a novelty statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [16], [17], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]"
- **Location:** Discussion, p. 11
- **Type:** significance
- **Tier:** 2, device figures of merit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c for bandwidth; nothing for dark current
- **References cited for it:** [1], [7], [12]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-05
- **Text (verbatim):** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics"
- **Location:** Abstract; Results, p. 10; Discussion, p. 11
- **Type:** significance
- **Tier:** 2, a design rule drawn from the results
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c; Fig. 1b (MoS2 against MoSe2)
- **References cited for it:** [5], [6], [24] in the Discussion
- **Depends on:** E-07, E-08, E-10
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional transition metal dichalcogenides (TMDCs) are promising…" | F-01, F-02 (background) |
| Abstract 2: "Here, by combining on-chip terahertz optoelectronic sampling…" | A-03, A-04, A-05 |
| Abstract 3: "The devices achieve ultrafast relaxation lifetimes of 48.5 ps…" | B-02, B-03, B-04, B-05 |
| Abstract 4: "Spatial scanning and bias-dependent measurements show…" | C-05, C-09, D-01, D-02, D-04 |
| Abstract 5: "Furthermore, ultrafast pump-probe spectroscopy reveals…" | E-06, E-07, E-08 |
| Abstract 6: "Our findings establish phonon engineering as a viable paradigm…" | F-05 |
| Discussion 1: "By combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we have resolved…" | A-05, B-07 |
| Discussion 2: "Quantitative cross-validation between bias-dependent electrical sampling and femtosecond pump-probe spectroscopy confirms…" | C-05, C-09, D-02, D-04 |
| Discussion 3: "Critically, the operational timescale of this ultrafast optoelectronic conversion is tethered…" | E-03, E-04, E-07, E-08 |
| Discussion 4: "This correlation establishes a direct physical mapping…" | E-08 |
| Discussion 5: "From an engineering perspective, phonon-bottleneck-regulated non-equilibrium transport circumvents…" | B-07, F-04 |
| Discussion 6: "More fundamentally, these insights establish "phonon engineering"…" | F-05 |
| Discussion 7: "Rather than relying on electrostatic gating or chemical doping…" | E-09, E-10, F-05 |
| Discussion 8: "This provides a viable blueprint for breaking traditional transport bottlenecks…" | F-05 |
| Results conclusion, p. 6: "These observations—barrier suppression, spatial lifetime invariance, and bias immunity—…" | C-03, C-06, C-09, D-02 |
| Results conclusion, p. 10: "Together, these cross-thickness and cross-material findings establish…" | E-07, E-10, F-05 |

## Reading list for Phase 4

High priority in Phase 1: [14], [21], [28] (records that do not resolve), [7], [5], [6], [23], [26]. Added from this registry, as outside support that claims A-04, D-03, E-04 and F-03 turn on: [12], [20], [24], [15]. Sources the review itself brings in and on which a Major or Critical finding or a Contradicted verdict may rest: Parzinger et al. 2017 [C-003], Cai et al. 2014 [C-006], Block et al. 2019 [C-016].
