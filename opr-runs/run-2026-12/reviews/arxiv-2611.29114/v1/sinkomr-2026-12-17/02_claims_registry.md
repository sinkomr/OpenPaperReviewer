# Phase 2: Claims registry

29 claims in six groups. Group F holds the abstract-level statements, which depend on the claims before them.

## Group A: Platform hardware

### A-01
- **Text (verbatim):** "The sample to be measured is mounted in an “Orange” He-4 cryostat standard in neutron scattering facilities, which can reach a base temperature of ~1.6K without laser excitation."
- **Location:** Sec. II.A, p. 1
- **Type:** method
- **Tier:** 1, a standard cryostat with a standard base temperature
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1 schematic
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### A-02
- **Text (verbatim):** "A custom sample-stick carries seven multimode optical fibers (1+6 bundle) into the cryostat which allow us to propagate laser light to the sample through the central fiber, with the rest used to measure backscattered light for complementary optical measurements."
- **Location:** Sec. II.A, p. 1
- **Type:** method
- **Tier:** 1, a described construction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 schematic; Fig. 2A photographs (bundle end face in the inset)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-28

### A-03
- **Text (verbatim):** "Near the sample position, the laser light exits the fiber, passing through a fixed-focus collimation package which expands the beam to a waist-size of 2.5 mm"
- **Location:** Sec. II.A, p. 1-2; inset of Fig. 2A
- **Type:** method
- **Tier:** 1, a design value
- **Headline:** no
- **Evidence offered in the paper:** inset photograph of Fig. 2A; no beam profile
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-04
- **Text (verbatim):** "we used high-power laser diodes which output light at 940 nm (3W) or 975 nm (1 W), wavelengths resonant with the crystal-field-split F7/2→ F5/2 transitions of Yb3+ in perovskite and garnet versions of the Yb…Al-O system"
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 1, standard Yb3+ absorption bands
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no absorption spectrum
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-28

### A-05
- **Text (verbatim):** "The 6 pickup optical fibers carry light backscattered from the sample to measurement equipment outside the cryostat, which can be an NIR spectrometer or highbandwidth photodiode for complementary optical measurements or diagnostics, depending on the needs of the experiment."
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 2, a performance capability of the platform
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 schematic shows an NIR spectrometer; no optical signal is shown anywhere
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### A-06
- **Text (verbatim):** "The diodes are temperature-controlled and driven by a current-source and can be modulated with a 100 kHz bandwidth."
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 1, a component specification
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group B: Timing and neutron acquisition

### B-01
- **Text (verbatim):** "the modulation is a series of square pulses triggered by a TTL timing voltage signal synchronized with the neutron pulses of the Spallation Neutron Source and the time structure of the data acquisition system of the instrument"
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 1, standard synchronisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 trigger line; Fig. 2D shows frame-resolved response; no jitter or delay measurement
- **References cited for it:** none
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-02
- **Text (verbatim):** "tagging each measured neutron with an individual time stamp which can be referenced to a time delay away from a laser pulse [5]"
- **Location:** Sec. II.B, p. 2
- **Type:** citation
- **Tier:** 1, established facility capability
- **Headline:** no
- **Evidence offered in the paper:** cites [5]
- **References cited for it:** [5]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### B-03
- **Text (verbatim):** "a time-resolution similar to the neutron pulse-width (20~50 microseconds)"
- **Location:** Sec. II.B, p. 2
- **Type:** quantity
- **Tier:** 1, a standard instrument parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted; no stroboscopic delay scan is shown (Fig. 2D uses 16 ms steps)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-3

### B-04
- **Text (verbatim):** "at the High-Flux Isotope Reactor, a constant, high-intensity beam of neutrons irradiates the sample for continuous data collection, and time-resolved data can be arbitrarily resampled in analysis"
- **Location:** Sec. II.B, p. 2
- **Type:** method
- **Tier:** 2, a capability claim for a second facility
- **Headline:** no
- **Evidence offered in the paper:** asserted; the only HFIR item is the photograph in Fig. 2A
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-05
- **Text (verbatim):** "an energy-resolved, momentum-resolved neutron spectrum which can be time-sliced to produce spectral maps at various time delays from laser excitation"
- **Location:** Sec. II.B, p. 2
- **Type:** method
- **Tier:** 2, a capability claim central to the technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D shows time slices integrated along the wave vector; Fig. 2B, C show static maps; no time-sliced map is shown
- **References cited for it:** [3]
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

## Group C: First experiments

### C-01
- **Text (verbatim):** "This setup has been successfully deployed in experiments at both the Spallation Neutron Source and the High-Flux Isotope reactor across three different beamlines"
- **Location:** Sec. II.C, p. 2
- **Type:** observation
- **Tier:** 2, a statement of demonstrated operation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A (setup on WAND2 at HFIR); Fig. 2B-D (HYSPEC at SNS); nothing for a third beamline
- **References cited for it:** none (the sentence continues "[2]", see C-02)
- **Depends on:** A-02, B-01
- **Supplementary material:** partly needed; the accompanying presentation was not supplied
- **Checklist items:** P-12, P-13

### C-02
- **Text (verbatim):** "has developed a new fiberoptic platform [2] for nonequilibrium measurements of the momentum and energy-resolved magnetic correlation functions"
- **Location:** Sec. I, p. 1; the same [2] is attached to "Yb-based quantum materials [2] under timedependent laser excitation", Sec. II.C
- **Type:** citation
- **Tier:** 1, a reference to the platform's source
- **Headline:** no
- **Evidence offered in the paper:** cites [2]
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-13

### C-03
- **Text (verbatim):** "Figs. 2 B, C show measurements on the HYSPEC instrument at the Spallation Neutron Source"
- **Location:** Sec. II.C, p. 2; Fig. 2B, C
- **Type:** observation
- **Tier:** 1, measured spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2B, C (6 K and 10 K maps)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-04
- **Text (verbatim):** "of quantum spinon excitations in the spin-chain material YbFeO3"
- **Location:** Sec. II.C, p. 2; Fig. 2B, C
- **Type:** interpretation
- **Tier:** 2, a physical identification of the excitations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2B, C; no fit or model
- **References cited for it:** none (spinons are cited only for YbAlO3 in [2], in a different sentence)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17

### C-05
- **Text (verbatim):** "which undergoes a magnetic phase transition near 8K"
- **Location:** Sec. II.C, p. 2; Fig. 2 caption
- **Type:** quantity
- **Tier:** 1, a known materials parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2B, C (6 K, 10 K) straddle it
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### C-06
- **Text (verbatim):** "Figs. 2 D-G demonstrate the time evolution of such spectra under periodic laser pumping every 8 neutron pulses (spaced 16 ms apart), integrated along the wave-vector direction and taken as a difference over the last neutron pulse before the next firing of the laser."
- **Location:** Sec. II.C, p. 2; Fig. 2D
- **Type:** observation
- **Tier:** 2, the paper's main demonstration data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D (panels E to G do not exist in the figure)
- **References cited for it:** none
- **Depends on:** B-01, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-15, P-16, P-17, P-21

### C-07
- **Text (verbatim):** "Time evolution of magnetic spectrum integrated along wave-vector between pulses"
- **Location:** Fig. 2 caption (D), p. 2
- **Type:** observation
- **Tier:** 2, a new measured effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D (eight traces with error bars)
- **References cited for it:** none
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-22, P-27

## Group D: Interpretation of the first experiment

### D-01
- **Text (verbatim):** "Counterintuitively, the nature of the spectral shift indicates a cooling of the Yb spins by each laser pulse."
- **Location:** Sec. II.C, p. 2; Fig. 2D
- **Type:** interpretation
- **Tier:** 3, spin cooling by a laser pulse would be contrary to the expected heating and is a new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D only; Fig. 2B, C as reference spectra are implied, not stated
- **References cited for it:** none
- **Depends on:** C-06, C-07
- **Supplementary material:** partly needed; the accompanying presentation was not supplied
- **Checklist items:** P-4, P-6, P-7, P-11, P-23, P-24, P-26, P-27

### D-02
- **Text (verbatim):** "This could be a sign of spinon-assisted laser cooling processes or Yb-Fe entropy transfer during subsystem thermalization."
- **Location:** Sec. II.C, p. 2
- **Type:** interpretation
- **Tier:** 3, a proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; hedged with "could"
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

## Group E: Background, citations and novelty

### E-01
- **Text (verbatim):** "These properties have motivated rare-earth materials for solid-state quantum memories and long-range entanglement distribution [1]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, a background statement
- **Headline:** no
- **Evidence offered in the paper:** cites [1]
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** none beyond P-13

### E-02
- **Text (verbatim):** "In rare-earth Kramers ions, the crystal-field ground state often forms a well-isolated magnetic doublet that maps onto an effective quantum spin-1/2, or equivalently, a qubit."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** none

### E-03
- **Text (verbatim):** "In concentrated magnets however, the same optically active ions also carry interacting magnetic moments, where resonant excitation can perturb entangled many-body ground-states and collective quantum excitations of many coupled ions."
- **Location:** Sec. I, p. 1
- **Type:** interpretation
- **Tier:** 1, hedged ("can") background
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-04
- **Text (verbatim):** "The interaction of light with these collective magnetic states is poorly understood, in part because few probes can directly resolve the magnetic response after optical excitation in both momentum and frequency."
- **Location:** Sec. I, p. 1
- **Type:** significance
- **Tier:** 1, a motivating statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-05
- **Text (verbatim):** "a new fiberoptic platform"
- **Location:** Sec. I, p. 1
- **Type:** significance
- **Tier:** 2, a novelty statement
- **Headline:** no
- **Evidence offered in the paper:** the description in Sec. II; no comparison with earlier laser-pump neutron-probe setups
- **References cited for it:** none (see C-02 for the citation)
- **Depends on:** A-02, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group F: Abstract-level statements

### F-01
- **Text (verbatim):** "We report a fiber-optic laser-pump neutron-probe method for momentum- and frequency-resolved magneto-optical measurements."
- **Location:** Abstract 1; title
- **Type:** method
- **Tier:** 2, a new method within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II, Fig. 1, Fig. 2
- **References cited for it:** none
- **Depends on:** A-02, A-03, A-04, A-06, B-01, B-02, B-05, C-01
- **Supplementary material:** partly needed; the accompanying presentation and ref. [6] were not available
- **Checklist items:** P-12, P-13, P-17

### F-02
- **Text (verbatim):** "The technique uses inelastic neutron scattering to measure time-dependent two-point magnetization correlations, S(Q,𝝎)"
- **Location:** Abstract 2
- **Type:** method
- **Tier:** 2, a capability
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II.B; Fig. 2D
- **References cited for it:** none
- **Depends on:** B-01, B-02, B-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### F-03
- **Text (verbatim):** "after resonant photoexcitation at cryogenic temperatures"
- **Location:** Abstract 2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Sec. II.A wavelengths; base temperature in Sec. II.A; no sample temperature under illumination, no absorption data for YbFeO3
- **References cited for it:** none
- **Depends on:** A-01, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-28

### F-04
- **Text (verbatim):** "We demonstrate it by measuring nonequilibrium thermalization dynamics in Yb-based quantum magnets."
- **Location:** Abstract 3
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2D; Sec. II.C; the text defers the "first measurements" to "the accompanying presentation"
- **References cited for it:** none
- **Depends on:** C-06, C-07, D-01
- **Supplementary material:** partly needed; the accompanying presentation was not supplied
- **Checklist items:** P-6, P-11, P-13, P-23

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report a fiber-optic laser-pump…" | F-01, A-02, A-03, E-05 |
| Abstract 2: "The technique uses inelastic neutron scattering…" | F-02, F-03, B-01, B-02, B-05 |
| Abstract 3: "We demonstrate it by measuring…" | F-04, C-06, C-07, D-01 |
| Sec. I ¶1 "In magneto-optical materials, incident photons…" and "A major goal…" | not registered (general background, no conclusion depends on it) |
| Sec. I ¶1 "Some particularly attractive examples…" and "In rare-earth Kramers ions…" | E-02; E-01 |
| Sec. I ¶2 "Much of the focus in this regard…" "In concentrated magnets however…" "The interaction of light…" | E-03, E-04 |
| Sec. I ¶3 "Our collaboration between…" "Here we report the development…" "The accompanying presentation will demonstrate the first measurements…" | C-02, E-05, C-01, F-04 |
| Sec. II.A "Fig. 1. Shows an abstracted schematic…" "These temperatures are often necessary…" | A-01 |
| Sec. II.A "A custom sample-stick carries seven…" "Near the sample position…" "For the purposes of our initial measurements…" | A-02, A-03, A-04 |
| Sec. II.A "The diodes are temperature-controlled…" "For our initial application…" | A-06, B-01 |
| Sec. II.A "The 6 pickup optical fibers…" "The time dependent optical signal can be logged…" | A-05 |
| Sec. II.B "Neutron scattering beamlines…" "At the Spallation Neutron Source…" "In contrast, at the High-Flux Isotope Reactor…" | B-02, B-03, B-04 |
| Sec. II.B "Instruments such as the Hybrid Spectrometer…" "Meanwhile, instruments designed for neutron diffraction…" | B-05 (the diffraction sentence is not separately registered; no diffraction time-slice is shown) |
| Sec. II.C "This setup has been successfully deployed…" "Fig. 2A shows the setup mounted on the WAND2…" | C-01 |
| Sec. II.C "Figs. 2 B, C show measurements…" "which undergoes a magnetic phase transition near 8K" | C-03, C-04, C-05 |
| Sec. II.C "Figs. 2 D-G demonstrate the time evolution…" | C-06, C-07 |
| Sec. II.C "Counterintuitively, the nature of the spectral shift…" | D-01 |
| Sec. II.C "This could be a sign of spinon-assisted laser cooling…" | D-02 |
| Sec. II.C "More details about our initial results…" | not registered (a statement of scope, no claim) |

The paper has no conclusions section.

## Reading list for Phase 4

[2] (cited as the source of the platform), [4] (nearest prior work, in the reference list, used in Phase 3 for alternatives), [5] (basis of the event-mode method, B-02), [1] (E-01), [3] (B-05). Reference [6] is unpublished and cannot be read.
