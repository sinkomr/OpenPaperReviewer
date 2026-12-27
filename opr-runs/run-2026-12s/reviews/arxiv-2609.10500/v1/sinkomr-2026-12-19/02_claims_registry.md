# Phase 2: Claims registry

31 claims in 6 groups; 10 are headline claims. Supplementary material: none supplied, none referred to by the paper. Quotes are verbatim from the arXiv v1 PDF text; where a quote spans a line break the break is removed.

## Group A: Platform, contacts and device classification

### A-01
- **Text (verbatim):** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias."
- **Location:** Abstract, p. 1; Results p. 4; Discussion p. 10
- **Type:** method
- **Tier:** 2: new measurement within an established technique, but "intrinsic" and "eliminate" are strong
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (schematic), Fig. 1b; the LT-GaAs lifetime from [18]; no measured instrument response, no circuit parameters
- **References cited for it:** [12], [16], [17], [18]
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-24, P-25

### A-02
- **Text (verbatim):** "The on-chip readout circuit incorporates a 2-μm-thick MBE-grown LT-GaAs layer, whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution [18]."
- **Location:** Results, p. 4; Methods p. 12
- **Type:** method
- **Tier:** 1: standard photoconductive-switch practice
- **Headline:** no
- **Evidence offered in the paper:** asserted from the cited literature; no measured resolution of the assembled system; the rise time visible in Fig. 1b is ≈10 ps
- **References cited for it:** [18]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-24

### A-03
- **Text (verbatim):** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects."
- **Location:** Results, p. 4; Methods p. 11
- **Type:** method
- **Tier:** 2: a contact-physics claim that carries the "Ohmic" classification
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites [12, 16] for the fabrication; no I–V curves, barrier or contact-resistance measurement
- **References cited for it:** [12], [16]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-6

### A-04
- **Text (verbatim):** "In contrast, the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)."
- **Location:** Results, p. 5; Fig. 2b, p. 7
- **Type:** observation
- **Tier:** 1: a statement about the shape of a plotted trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (MoS2/Au trace vs a WSe2/Au "Schottky" trace)
- **References cited for it:** [10] (for the Schottky behaviour)
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-18

### A-05
- **Text (verbatim):** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift [16]."
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b comparison of two different semiconductors (MoS2, WSe2) with different contact stacks; no I–V; asserted
- **References cited for it:** [16]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27, P-28

## Group B: Time-domain waveforms, lifetimes and bandwidths

### B-01
- **Text (verbatim):** "Under strict zero-bias conditions (Vbias = 0 V), the time-resolved photocurrent waveforms display an ultrafast pulse rise followed by a rapid exponential decay (Fig. 1b)."
- **Location:** Results, p. 4; Fig. 1b, p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### B-02
- **Text (verbatim):** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag."
- **Location:** Abstract; Results, p. 4; Fig. 1b
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b (normalized traces with labels); no fit, deconvolution kernel or uncertainty shown
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11, P-24

### B-03
- **Text (verbatim):** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)."
- **Location:** Abstract; Results, p. 4; Fig. 1c, p. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c (FFT amplitude with a guide line at 0.5); no definition of "3-dB", no uncertainty
- **References cited for it:** none
- **Depends on:** B-02, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17

### B-04
- **Text (verbatim):** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport [14]."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 3: asserts a mechanism that overcomes the mobility limit
- **Headline:** yes
- **Evidence offered in the paper:** the speed of the response (Fig. 1) and a comparison with cold-carrier diffusion times stated without calculation; [14] for the mechanism
- **References cited for it:** [14]
- **Depends on:** B-02, B-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-25

## Group C: Position and bias dependence

### C-01
- **Text (verbatim):** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile (Fig. 2d)."
- **Location:** Results, p. 6; inset of Fig. 2c, p. 7 (the text cites Fig. 2d, which shows the peak current)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c inset (13 lifetimes, −6 to +6 µm); no per-point uncertainties
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18, P-21

### C-02
- **Text (verbatim):** "While the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel"
- **Location:** Results, p. 6; Fig. 2d, p. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (peak current vs position); no fit
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### C-03
- **Text (verbatim):** "this spatial invariance of the relaxation lifetime demonstrates that carrier extraction does not involve channel-length-dependent transit."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c inset; an argument that drift and cold diffusion times scale with distance [5]
- **References cited for it:** [5]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-25

### C-04
- **Text (verbatim):** "The slow component scales linearly with the applied bias and reverses polarity under opposite voltages, consistent with conventional electric-field-driven photoconductive (PC) drift."
- **Location:** Results, p. 6; Fig. 3f, p. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,d,f
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-21

### C-05
- **Text (verbatim):** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)."
- **Location:** Results, p. 6; Fig. 3, p. 8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–d (example traces at ±0.3 V), Fig. 3e (amplitude vs bias, labelled as response time in the caption); no lifetime vs bias is plotted
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18, P-21

### C-06
- **Text (verbatim):** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport"
- **Location:** Abstract; Results pp. 5–6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2b–d and 3
- **References cited for it:** [5], [10], [16]
- **Depends on:** A-05, C-01, C-03, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-25, P-27

## Group D: Mechanism

### D-01
- **Text (verbatim):** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism."
- **Location:** Abstract; Results p. 6; Discussion p. 10
- **Type:** interpretation
- **Tier:** 3: invokes non-equilibrium transport that is claimed to beat a mobility limit
- **Headline:** yes
- **Evidence offered in the paper:** the three observations "barrier suppression, spatial lifetime invariance, and bias immunity" (p. 6); [11], [14], [21] for the mechanism; no measurement of carrier temperature, diffusion coefficient or carrier energy
- **References cited for it:** [11], [14], [21]
- **Depends on:** A-05, C-01, C-03, C-05, C-06, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-27, P-31

### D-02
- **Text (verbatim):** "Before dissipating their excess energy into the crystal lattice, these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]."
- **Location:** Results, p. 6
- **Type:** citation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** imported by citation from [14] and [21]
- **References cited for it:** [14], [21]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "Photoexcitation generates an energetic, non-thermalized carrier distribution."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the electrical measurement uses 680 nm excitation, and the Methods (p. 12) call the 680 nm probe of the pump–probe experiment on MoS2 "resonant with the A-exciton transition"
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-31, P-26

## Group E: Phonon bottleneck and "phonon engineering"

### E-01
- **Text (verbatim):** "Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck."
- **Location:** Abstract; Results p. 9; Fig. 4c, p. 10
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (ΔR/R), Fig. 4c (two sets of lifetimes at three thicknesses)
- **References cited for it:** [26]
- **Depends on:** E-02, E-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-19, P-23, P-29, P-31

### E-02
- **Text (verbatim):** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)."
- **Location:** Results, p. 9; Fig. 4c, p. 10
- **Type:** quantity
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; the three on-chip traces behind τPTE are not shown; the way τph-ph was extracted from the ΔR/R decays of Fig. 4a is not stated
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-16, P-19, P-23

### E-03
- **Text (verbatim):** "Quantitative correlation between the optical-to-acoustic phonon scattering lifetime and the macroscopic PTE relaxation time."
- **Location:** Fig. 4 caption (panel c), p. 10
- **Type:** interpretation
- **Tier:** 3: assigns a transient-reflectance decay to a specific phonon process
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a ΔR/R decays at 400 nm pump and 680 nm probe; fits "bi-exponential"; [26] for the method
- **References cited for it:** [26]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29, P-31

### E-04
- **Text (verbatim):** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c only
- **References cited for it:** none
- **Depends on:** E-01, E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-8, P-30

### E-05
- **Text (verbatim):** "opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]."
- **Location:** Results, p. 9 (the sentence begins "In polar layered MoS2, the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms")
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cites [5,6]; Fig. 4a is the ΔR/R panel and shows no dispersion
- **References cited for it:** [5], [6]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-30

### E-06
- **Text (verbatim):** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]."
- **Location:** Results, p. 9
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no dispersion, no decay-rate calculation
- **References cited for it:** [23]
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-30

### E-07
- **Text (verbatim):** "non-equilibrium optical phonons emitted during rapid initial electron-phonon thermalization [25] cannot efficiently dissipate into the acoustic lattice bath, triggering a pronounced hot-phonon bottleneck [24,27]."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** asserted; no measurement of phonon populations or carrier density
- **References cited for it:** [24], [25], [27]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-30

### E-08
- **Text (verbatim):** "With accelerated cooling, the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps, correspondingly expanding the intrinsic 3-dB bandwidth to 7.5 GHz."
- **Location:** Results, p. 9 (preceded by "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6].")
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b,c; [28] for faster cooling in MoSe2; no MoSe2 pump–probe or phonon data
- **References cited for it:** [5], [6], [28]
- **Depends on:** B-02, B-03, E-04, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-20, P-30

### E-09
- **Text (verbatim):** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices."
- **Location:** Abstract; Results p. 10; Discussion p. 11
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** the cross-thickness and cross-material comparisons (Fig. 4c; Fig. 1)
- **References cited for it:** [24]
- **Depends on:** E-01, E-04, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-14

## Group F: Framing, citations and device claims

### F-01
- **Text (verbatim):** "the intrinsic room-temperature band-edge drift mobility of TMDCs is modest (typically 10-100 cm2V-1s-1) [5,6]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cites [5,6]
- **References cited for it:** [5], [6]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-02
- **Text (verbatim):** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cites [7,8]
- **References cited for it:** [7], [8]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-03
- **Text (verbatim):** "these obstacles have rendered the non-equilibrium hot-carrier extraction dynamics at TMDC interfaces an experimental blind spot."
- **Location:** Introduction, p. 3
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the argument of the paragraph; [15], [16], [17], [18]
- **References cited for it:** [15], [16], [17], [18]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15

### F-04
- **Text (verbatim):** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]."
- **Location:** Discussion, p. 10
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** no dark current, responsivity, noise or quantum-efficiency data; the zero-bias transient only
- **References cited for it:** [1], [7], [12]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional transition metal dichalcogenides (TMDCs) are promising…" (background premise: speed constrained by mobility) | F-01, F-02 |
| Abstract 2: "Here, by combining on-chip terahertz optoelectronic sampling…" | A-01, A-02, A-03 |
| Abstract 3: "The devices achieve ultrafast relaxation lifetimes of 48.5 ps…" | B-02, B-03 |
| Abstract 4: "Spatial scanning and bias-dependent measurements show…" | C-01, C-03, C-05, C-06, D-01, A-05 |
| Abstract 5: "Furthermore, ultrafast pump-probe spectroscopy reveals…" | E-01, E-02, E-03 |
| Abstract 6: "Our findings establish phonon engineering…" | E-09, F-04 |
| Conclusion (Discussion p. 10) 1: "By combining on-chip terahertz optoelectronic sampling…" | A-01, B-02 |
| Discussion 2: "Quantitative cross-validation between bias-dependent electrical sampling and femtosecond pump-probe…" | C-06, D-01, E-01 |
| Discussion 3: "Critically, the operational timescale… is tethered to the microscopic optical-to-acoustic phonon scattering lifetime…" | E-01, E-04, E-06 |
| Discussion 4: "This correlation establishes a direct physical mapping…" | E-04, E-09 |
| Discussion 5: "From an engineering perspective, phonon-bottleneck-regulated non-equilibrium transport circumvents the speed ceilings…" | B-04, F-04 |
| Discussion 6: "More fundamentally, these insights establish "phonon engineering"…" | E-09 |
| Results p. 4–5 (time-domain waveform, Schottky comparison) | A-04, A-05, B-01, B-04 |
| Results p. 6 (Fig. 2c,d, Fig. 3, mechanism paragraph) | C-01 to C-06, D-01 to D-03 |
| Results p. 9 (phonon bottleneck, MoSe2) | E-01 to E-08 |
| Introduction p. 3 ("Here, by synergizing… blind spot") | F-03, A-01 |

## Reading list for Phase 4

[14] (sole outside support for D-01, D-02, B-04), [21] (D-02, D-01), [28] (E-08), [7] (F-02, F-04, F-03), [5] and [6] (E-05, F-01, E-06), [12] (A-03, A-01), [10] (A-04, A-05, C-06), [15] (F-03).
