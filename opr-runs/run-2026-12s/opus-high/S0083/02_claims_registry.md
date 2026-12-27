# Phase 2: Claims registry

Thirty-eight claims in six groups. Foundations (A) come before the measurements (B, C), the mechanism built on them (D, E) and the significance drawn from them (F). Headline claims: A-04, B-01, B-02, B-03, C-08, D-01, E-06, E-07, F-01.

## Group A: Devices and measurement platform

### A-01
- **Text (verbatim):** "Mechanically exfoliated, unencapsulated TMDC flakes were integrated onto 285-nm SiO2/Si substrates, with source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2)"
- **Location:** Results, p. 4; Methods p. 11
- **Type:** method
- **Tier:** 2, contact quality to 2D semiconductors is a known difficulty; needs device characterization
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no I–V, contact resistance or barrier data)
- **References cited for it:** [12], [16]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-26, P-6

### A-02
- **Text (verbatim):** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2, absence of a built-in field at a metal/TMDC contact is a non-trivial device property
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-01
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-26, P-8

### A-03
- **Text (verbatim):** "whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution"
- **Location:** Results, p. 4; Methods p. 12
- **Type:** method
- **Tier:** 1, standard LT-GaAs switch performance
- **Headline:** no
- **Evidence offered in the paper:** asserted; no switch characterization or system response shown
- **References cited for it:** [18]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-5, P-23

### A-04
- **Text (verbatim):** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias"
- **Location:** Abstract, sentence 2
- **Type:** method
- **Tier:** 2, claims the measured response is intrinsic, free of circuit and parasitic delays
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (schematic); no impulse response, impedance or RC estimate
- **References cited for it:** [17], [18]
- **Depends on:** A-01, A-03
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-5, P-23, P-9

## Group B: Zero-bias transients and bandwidth

### B-01
- **Text (verbatim):** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag."
- **Location:** Results, p. 4; Fig. 1b
- **Type:** quantity
- **Tier:** 2, new device values within an established measurement framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b (normalized traces, one per material)
- **Depends on:** A-04
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-3, P-4, P-9, P-20

### B-02
- **Text (verbatim):** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)."
- **Location:** Results, p. 4; Fig. 1c
- **Type:** quantity
- **Tier:** 2, new device values within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c (FFT magnitude with dashed reference lines)
- **Depends on:** B-01
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-3, P-9, P-11, P-17, P-25

### B-03
- **Text (verbatim):** "The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively."
- **Location:** Abstract, sentence 3
- **Type:** interpretation
- **Tier:** 2, links a time constant to a bandwidth
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b–c
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-17, P-25

### B-04
- **Text (verbatim):** "In layered semiconductors with room-temperature mobilities below 100 cm²V⁻¹s⁻¹, conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances."
- **Location:** Results, p. 4
- **Type:** model
- **Tier:** 1, textbook diffusion estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted (order-of-magnitude statement)
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-17

### B-05
- **Text (verbatim):** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport"
- **Location:** Results, p. 4–5
- **Type:** interpretation
- **Tier:** 3, a GHz response is said to require non-equilibrium hot-carrier transport
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b–c and B-04
- **References cited for it:** [14]
- **Depends on:** B-01, B-02, B-04
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12

## Group C: Tests of the transport mechanism (contacts, position, bias)

### C-01
- **Text (verbatim):** "In Schottky-type architectures, interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination [10]."
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, slow transients at Schottky contacts are commonly reported
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (WSe2/Au trace)
- **References cited for it:** [10]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-6, P-16

### C-02
- **Text (verbatim):** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)"
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, a decay-shape statement read from a trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (MoS2/Au trace)
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-9, P-10, P-19

### C-03
- **Text (verbatim):** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, infers absence of field-driven drift from the contact type
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a–b
- **References cited for it:** [16]
- **Depends on:** A-01, C-01, C-02
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-6, P-8

### C-04
- **Text (verbatim):** "While the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel, the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile (Fig. 2d)."
- **Location:** Results, p. 6; Fig. 2c–d
- **Type:** observation
- **Tier:** 1, position scan of a transient
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (inset), Fig. 2d
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-16, P-18, P-22, P-27

### C-05
- **Text (verbatim):** "Because transit delays in conventional drift- or cold-diffusion-limited models scale linearly or quadratically with distance [5], this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, excludes transit-limited models from a position scan
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c inset
- **References cited for it:** [5]
- **Depends on:** C-04
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-27

### C-06
- **Text (verbatim):** "The slow component scales linearly with the applied bias and reverses polarity under opposite voltages, consistent with conventional electric-field-driven photoconductive (PC) drift."
- **Location:** Results, p. 6; Fig. 3f
- **Type:** observation
- **Tier:** 1, linear photoconductive response under bias is routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–d, 3f
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-9, P-18

### C-07
- **Text (verbatim):** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)."
- **Location:** Results, p. 6; Fig. 3c–f
- **Type:** observation
- **Tier:** 2, bias independence of a decomposed component carries the mechanism argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–e
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-9, P-11, P-18

### C-08
- **Text (verbatim):** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport"
- **Location:** Abstract, sentence 4 (first part)
- **Type:** interpretation
- **Tier:** 2, excludes a class of mechanisms
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2c–d, 3
- **Depends on:** C-04, C-05, C-07
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12

## Group D: Hot-carrier super-diffusion

### D-01
- **Text (verbatim):** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism"
- **Location:** Abstract, sentence 4 (second part)
- **Type:** interpretation
- **Tier:** 3, a giant super-diffusion of hot carriers sustained for tens of ps in TMDC contacts would go beyond established hot-carrier lifetimes
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–3; argument p. 6–7
- **References cited for it:** [14], [21]
- **Depends on:** C-03, C-05, C-07, C-08, D-02
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12, P-13, P-15

### D-02
- **Text (verbatim):** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]"
- **Location:** Results, p. 6–7
- **Type:** citation
- **Tier:** 2, a property imported from the literature
- **Headline:** no
- **Evidence offered in the paper:** asserted, cited to [14, 21]
- **References cited for it:** [14], [21]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "Driven by the steep electronic thermodynamic gradient (∇Te) at the illuminated interface, these energetic carriers diffuse super-diffusively into the metal contact prior to energy relaxation, enabling multi-GHz bandwidths in low-mobility TMDCs [14]."
- **Location:** Results, p. 7
- **Type:** interpretation
- **Tier:** 3, mechanism statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (schematic)
- **References cited for it:** [14]
- **Depends on:** D-02
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12

### D-04
- **Text (verbatim):** "These observations—barrier suppression, spatial lifetime invariance, and bias immunity— demonstrate that charge transfer is driven by hot-carrier super-diffusion [14]."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 3, mechanism inferred from three observations
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2–3
- **References cited for it:** [14]
- **Depends on:** C-03, C-05, C-07
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12

### D-05
- **Text (verbatim):** "The duration of super-diffusion is fundamentally governed by the timescale over which carriers remain in an energetic, non-equilibrium state [14, 21]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 1, definitional premise of the phonon argument
- **Headline:** no
- **Evidence offered in the paper:** asserted, cited to [14, 21]
- **References cited for it:** [14], [21]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-12

## Group E: Phonon bottleneck

### E-01
- **Text (verbatim):** "In polar layered MoS2, the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 1, phonon dispersion of MoS2 from calculation
- **Headline:** no
- **Evidence offered in the paper:** cited to [5, 6]; 'Fig. 4a' does not show a dispersion
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-18

### E-02
- **Text (verbatim):** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2, physical consequence of the phonon gap for anharmonic decay
- **Headline:** no
- **Evidence offered in the paper:** asserted, cited to [23]
- **References cited for it:** [23]
- **Depends on:** E-01
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-15

### E-03
- **Text (verbatim):** "non-equilibrium optical phonons emitted during rapid initial electron-phonon thermalization [25] cannot efficiently dissipate into the acoustic lattice bath, triggering a pronounced hot-phonon bottleneck [24,27]."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 2, hot-phonon bottleneck in MoS2 at these conditions
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4b schematic
- **References cited for it:** [24], [25], [27]
- **Depends on:** E-02
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-24

### E-04
- **Text (verbatim):** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales (Fig. 4b) [14, 27]."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3, phonon reservoir sustaining hot-carrier super-diffusion for tens of ps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (schematic)
- **References cited for it:** [14], [27]
- **Depends on:** D-01, E-03
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-15

### E-05
- **Text (verbatim):** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies"
- **Location:** Results, p. 9; Fig. 4a; Methods p. 12
- **Type:** interpretation
- **Tier:** 2, assigns a ΔR/R component to a specific phonon process
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Fig. 4c
- **References cited for it:** [26]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-28, P-3, P-11

### E-06
- **Text (verbatim):** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)"
- **Location:** Results, p. 9; Fig. 4c (text says Fig. 4d)
- **Type:** comparison
- **Tier:** 2, quantitative agreement of two lifetimes across samples
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** E-05
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-3, P-13, P-20, P-22

### E-07
- **Text (verbatim):** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction"
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3, identifies a phonon process as the rate-limiting step of an electrical response
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [23], [24]
- **Depends on:** E-02, E-03, E-05, E-06
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-8, P-12, P-13

### E-08
- **Text (verbatim):** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]."
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 1, lattice-dynamics statement imported from calculations
- **Headline:** no
- **Evidence offered in the paper:** cited to [5, 6]
- **References cited for it:** [5], [6]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-12

### E-09
- **Text (verbatim):** "This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]."
- **Location:** Results, p. 10
- **Type:** citation
- **Tier:** 2, faster cooling in MoSe2 than MoS2 imported from the literature
- **Headline:** no
- **Evidence offered in the paper:** cited to [28]
- **References cited for it:** [28]
- **Depends on:** E-08
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-12

### E-10
- **Text (verbatim):** "With accelerated cooling, the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps, correspondingly expanding the intrinsic 3-dB bandwidth to 7.5 GHz."
- **Location:** Results, p. 10
- **Type:** interpretation
- **Tier:** 2, attributes the MoSe2 lifetime to accelerated cooling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b–c only
- **References cited for it:** [28]
- **Depends on:** E-08, E-09, B-01
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-6, P-8, P-20

## Group F: Significance and framing

### F-01
- **Text (verbatim):** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices."
- **Location:** Abstract, last sentence
- **Type:** significance
- **Tier:** 3, proposes a new design paradigm
- **Headline:** yes
- **Evidence offered in the paper:** rests on E-07 and D-01
- **Depends on:** D-01, E-07
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "the response timescales of optoelectronic conversion can be deterministically tailored by manipulating lattice vibrational spectra, atomic mass disparities, and acoustic-optical phonon bandgaps [5,6,24]"
- **Location:** Discussion, p. 11
- **Type:** significance
- **Tier:** 3, deterministic tailoring of speed by phonon spectra
- **Headline:** no
- **Evidence offered in the paper:** rests on E-07, E-10
- **References cited for it:** [5], [6], [24]
- **Depends on:** E-07, E-10
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "carrier channel-transit times and the slow trapping/de-trapping dynamics associated with interfacial defect states limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, background on TMDC photodetector speed
- **Headline:** no
- **Evidence offered in the paper:** cited to [7, 8]
- **References cited for it:** [7], [8]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "Intertwined, these obstacles have rendered the non-equilibrium hot-carrier extraction dynamics at TMDC interfaces an experimental blind spot."
- **Location:** Introduction, p. 3
- **Type:** significance
- **Tier:** 2, novelty: no prior time-domain interrogation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [15], [16], [17], [18]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]"
- **Location:** Discussion, p. 11
- **Type:** significance
- **Tier:** 2, device figures of merit beyond bandwidth
- **Headline:** no
- **Evidence offered in the paper:** asserted; no dark current, responsivity or self-powered operation data
- **References cited for it:** [1], [7], [12]
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "Quantitative cross-validation between bias-dependent electrical sampling and femtosecond pump-probe spectroscopy confirms that this bias-immune, position-independent photoresponse is governed by hot-carrier super-diffusion driven by an interfacial electronic temperature gradient [11,14,21]."
- **Location:** Discussion, p. 10–11
- **Type:** interpretation
- **Tier:** 3, restates the mechanism as confirmed by cross-validation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2–4
- **References cited for it:** [11], [14], [21]
- **Depends on:** D-01, E-06
- **Supplementary material:** not needed (none exists)
- **Checklist items:** P-13, P-14
## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional transition metal dichalcogenides (TMDCs) are promising…" | F-03 (background framing; not itself a finding) |
| Abstract 2: "Here, by combining on-chip terahertz optoelectronic sampling…" | A-01, A-02, A-04 |
| Abstract 3: "The devices achieve ultrafast relaxation lifetimes…" | B-01, B-02, B-03 |
| Abstract 4: "Spatial scanning and bias-dependent measurements show…" | C-04, C-05, C-07, C-08, D-01 |
| Abstract 5: "Furthermore, ultrafast pump-probe spectroscopy reveals…" | E-05, E-06, E-07 |
| Abstract 6: "Our findings establish phonon engineering…" | F-01 |
| Discussion 1: "By combining on-chip terahertz optoelectronic sampling…" | A-04, B-05 |
| Discussion 2: "Quantitative cross-validation between bias-dependent electrical sampling…" | F-06 |
| Discussion 3: "Critically, the operational timescale…is tethered to the microscopic optical-to-acoustic phonon scattering lifetime" | E-06, E-07, E-02 |
| Discussion 4: "This correlation establishes a direct physical mapping…" | E-07 |
| Discussion 5: "From an engineering perspective…" | F-05 |
| Discussion 6: "More fundamentally, these insights establish 'phonon engineering'…" | F-01, F-02 |
| Results p. 10: "Together, these cross-thickness and cross-material findings establish…" | E-10, F-01, F-02 |

## Reading list for Phase 4

High priority from Phase 1, plus main outside support for headline or tier-3 claims:

- [14] (D-01, D-02, D-03, D-04): record not found.
- [21] (D-02, D-05): record not found.
- [28] (E-09, E-10): record not found.
- [5], [6] (E-01, E-08, F-02).
- [23] (E-02, E-07).
- [24], [27] (E-03, E-04, E-07).
- [26] (E-05).
- [7] (F-03, B-05 alternatives; benchmark P-23, P-24).
- [15] (F-04; B-05 alternatives).
- [10] (C-01).
