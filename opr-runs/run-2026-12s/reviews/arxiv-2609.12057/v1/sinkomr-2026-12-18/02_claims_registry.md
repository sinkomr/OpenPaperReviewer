# Phase 2: Claims registry

Paper: arXiv:2609.12057v1. 50 claims in six groups. Quotes are verbatim from the PDF; line-break hyphens are restored as printed. Check ids: P-1 to P-23 are core cards, P-24 to P-28 ad hoc (see `01_checklist_and_references.md`).

## Group A: Device, spectra and QPI background

### A-01
- **Text (verbatim):** "we estimate that the gate-voltage trajectory accessed in our experiment follows the black line in Fig. 1e."
- **Location:** p. 3; Fig. 1e
- **Type:** method
- **Tier:** 2, a placement of a single-gate STM line on another device's (n, E) map that every later cross-device statement leans on
- **Headline:** no
- **Evidence offered in the paper:** correspondence between the STM spectral-fluctuation range (Fig. 1f) and the transport resistance-fluctuation triangle (ED2), and "the evolution of other band features" (not shown)
- **References cited for it:** [10]
- **Supplementary material:** partly needed; ED2, ED3 available
- **Checklist items:** P-4, P-5, P-8

### A-02
- **Text (verbatim):** "The gate-dependent tunneling spectra in Fig. 1f exhibit pronounced fluctuations in the differential tunneling conductance (dI/dV) over the hole-doped gate-voltage range between the orange and green dashed lines."
- **Location:** p. 3; Fig. 1f
- **Type:** observation
- **Tier:** 1, a plain observation in a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f; ED1
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "These fluctuations are consistent across repeated measurements and are therefore intrinsic rather than measurement artifacts (Extended Data Fig. 1)."
- **Location:** p. 3; ED1
- **Type:** interpretation
- **Tier:** 2, rules out tip or location artefacts, which the crystal claims need
- **Headline:** no
- **Evidence offered in the paper:** ED1a, b (two tips, two locations, 0.3 K) and ED1c–f (other temperatures)
- **Depends on:** A-02
- **Supplementary material:** needed; available
- **Checklist items:** P-6, P-8, P-24

### A-04
- **Text (verbatim):** "We assign the lower- and middle-energy peaks to the van Hove singularities of the top- and bottom-layer valence bands, respectively, while the highest-energy peak likely originates from the conduction band"
- **Location:** p. 3; Fig. 1f; ED3; ED13e–h
- **Type:** interpretation
- **Tier:** 2, a band assignment used later to read the crystal contrast (B-07, Fig. 2m)
- **Headline:** no
- **Evidence offered in the paper:** gate dependence of the peaks (Fig. 1f, ED3a, b), QPI dispersions (ED3c–f); ED13 states layer polarization cannot be read from atomic-scale images
- **References cited for it:** [10]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13

### A-05
- **Text (verbatim):** "A pronounced Mexican-hat-shaped valence band is observed"
- **Location:** p. 4; Fig. 1b
- **Type:** observation
- **Tier:** 1, the expected dispersion of rhombohedral multilayers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; ED3c–f
- **References cited for it:** [27, 29]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-06
- **Text (verbatim):** "with no indication of spontaneous rotational symmetry breaking in the momentum-space electronic structure"
- **Location:** p. 4; Fig. 1c, d; Fig. 2a, c, g; ED7
- **Type:** observation
- **Tier:** 2, a premise of the nesting exclusion (C-08, C-10)
- **Headline:** no
- **Evidence offered in the paper:** two QPI maps at VG = −1 V (Fig. 1c, d); FTs at VG = −3.8, −3.4, −1 V (Fig. 2a, c, g); QPI rings in ED7
- **Depends on:** A-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-26

### A-07
- **Text (verbatim):** "Simultaneously acquired topographic images showed no discernible electron-crystal contrast, confirming setpoint effect is minimized."
- **Location:** Methods, p. 15
- **Type:** method
- **Tier:** 2, the control that the contrast is electronic and not a setpoint or height artefact
- **Headline:** no
- **Evidence offered in the paper:** asserted without data
- **Supplementary material:** not needed; no topograph is shown anywhere
- **Checklist items:** P-6, P-10, P-24

### A-08
- **Text (verbatim):** "The resulting conductance trace (blue curve in Fig. 1f) confirms the correlated insulating state near VG ≈ 0 V and metallic behavior away from charge neutrality."
- **Location:** p. 4; Fig. 1f; Methods p. 16
- **Type:** observation
- **Tier:** 2, the in situ transport that carries "metallic" in the abstract
- **Headline:** no
- **Evidence offered in the paper:** one conductance-against-gate trace; about 10 kΩ tip–sample resistance in the highly doped regime
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-13

### A-09
- **Text (verbatim):** "Previous transport measurements on a dual-gated device revealed strongly fluctuating resistance (Extended Data Fig. 2) within a triangular region of the"
- **Location:** p. 3; ED2
- **Type:** citation
- **Tier:** 1, a statement taken from the authors' earlier work
- **Headline:** no
- **Evidence offered in the paper:** ED2a, b
- **References cited for it:** [10]
- **Supplementary material:** needed; available
- **Checklist items:** P-16

### A-10
- **Text (verbatim):** "This region likely corresponds to the electron crystal phases responsible for the spectral fluctuations observed here."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, links the transport triangle to the STM range
- **Headline:** no
- **Evidence offered in the paper:** the n-range and E≈0 position of the triangle (ED2) against the STM crystal range (Fig. 1f)
- **Depends on:** A-01, A-09
- **Supplementary material:** needed; available
- **Checklist items:** P-8, P-13

## Group B: Observation of the oblique and honeycomb patterns

### B-01
- **Text (verbatim):** "spectroscopic imaging near the Fermi energy reveals a sequence of stripe, oblique, and honeycomb patterns"
- **Location:** p. 5; Fig. 2a–h; ED5, ED6
- **Type:** observation
- **Tier:** 2, the core observation
- **Headline:** no
- **Evidence offered in the paper:** dI/dV images at VG = −3.4 to −1.8 V with FTs; ED5, ED6
- **Depends on:** A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-20, P-22, P-24

### B-02
- **Text (verbatim):** "The resulting pattern explicitly breaks the threefold rotational symmetry of rhombohedral graphene and shows an unexpectedly large real-space period of approximately 30 nm."
- **Location:** p. 5; Fig. 2d
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d and its FT; ED5
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### B-03
- **Text (verbatim):** "with the dI/dV signal differing by more than a factor of two between the maxima and minima"
- **Location:** p. 5; ED4
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** ED4 linecuts ("approximately 1:2")
- **Depends on:** B-01
- **Supplementary material:** needed; available
- **Checklist items:** P-3, P-17

### B-04
- **Text (verbatim):** "Further increasing the gate voltage causes an abrupt reorientation of the oblique lattice by approximately 20°, while leaving its period nearly unchanged"
- **Location:** p. 5; Fig. 2e, k
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, k; ED6
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-23

### B-05
- **Text (verbatim):** "The rotated state persists over a narrow gate voltage interval of 0.04 V before suddenly transitioning into a honeycomb pattern"
- **Location:** p. 5; Fig. 2f
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, f; ED6
- **Depends on:** B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3

### B-06
- **Text (verbatim):** "Throughout the crystalline regime, the crystal wavevectors’ magnitudes remain substantially smaller than the dominant QPI wavevectors."
- **Location:** p. 6; Fig. 2a–h; ED7
- **Type:** observation
- **Tier:** 2, the quantitative core of the nesting exclusion
- **Headline:** no
- **Evidence offered in the paper:** FT insets in Fig. 2; ED7 (ring-like QPI against crystal peaks)
- **Depends on:** A-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-26

### B-07
- **Text (verbatim):** "site A exhibits a broader peak at higher energy, whereas site B displays a sharper peak at lower energy"
- **Location:** p. 7; Fig. 2n
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2n linecut at 0.3 K
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-24

### B-08
- **Text (verbatim):** "The inequivalent local electronic structures of the two basis sites in the honeycomb lattice are consistent with the theoretical description of anomalous Hall crystals"
- **Location:** p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2n; refs 1, 5
- **References cited for it:** [1], [5]
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-09
- **Text (verbatim):** "This rotation is hysteretic: forward and backward gate sweeps yield different crystal orientations at the same gate voltage"
- **Location:** p. 6; Fig. 2k inset; ED6b, c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2k inset (purple bar at one gate voltage); ED6b, c
- **Depends on:** B-04
- **Supplementary material:** needed; available
- **Checklist items:** P-20, P-21, P-23

## Group C: Nature of the order: density, metallicity, nesting, transitions

### C-01
- **Text (verbatim):** "the crystal density is approximately an order of magnitude lower than the gate-induced hole density"
- **Location:** p. 6; Fig. 2i
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes (the abstract states "a crystal-site density much lower than the doped carrier density")
- **Evidence offered in the paper:** Fig. 2i (nCrystal against VG and n, 0.3 K and 1.6 K); Methods p. 16
- **Depends on:** B-01, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-5, P-17

### C-02
- **Text (verbatim):** "inconsistent with a conventional Wigner crystal containing one doped carrier per primitive unit cell"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### C-03
- **Text (verbatim):** "It remains near 80-85° throughout the oblique phase before jumping to approximately 60° upon entering the honeycomb phase."
- **Location:** p. 6; Fig. 2j
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2j (0.3 K and 1.6 K)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-23

### C-04
- **Text (verbatim):** "nCrystal evolves continuously across the oblique-to-honeycomb transition despite the abrupt change in lattice symmetry."
- **Location:** p. 6; Fig. 2i
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i (yellow line)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-23

### C-05
- **Text (verbatim):** "This behavior suggests that a well-defined population of carriers crystallizes and reorganizes between oblique and honeycomb configurations, favoring an electron crystal interpretation over a conventional charge-density-wave interpretation."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3, the main discriminating argument between an electron crystal and a charge-density wave
- **Headline:** no (supports F-04 and C-11, which carry the abstract)
- **Evidence offered in the paper:** Fig. 2i, j
- **Depends on:** C-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### C-06
- **Text (verbatim):** "The abrupt reorientation, together with its gate-voltage hysteresis, indicates a first-order transition between two orientationally distinct oblique states."
- **Location:** p. 6; Fig. 2k; ED6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2k and inset; ED6b, c
- **Depends on:** B-04, B-09
- **Supplementary material:** needed; available
- **Checklist items:** P-20, P-21

### C-07
- **Text (verbatim):** "we observe electronic lattice patterns that evolve from a honeycomb structure to an oblique structure through a first-order quantum phase transition with increasing hole density"
- **Location:** abstract; p. 6–7; Fig. 2l; ED5, ED6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** abrupt change of symmetry (Fig. 2j); coexistence of oblique and honeycomb domains at one gate voltage (Fig. 2l, ED5); temperature-independent critical density (Fig. 3k)
- **Depends on:** B-01, B-05, C-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-20

### C-08
- **Text (verbatim):** "the gate-dependent crystal orientation, unconventional crystal symmetries, large modulation amplitude, and mismatch between the crystal and QPI wavevectors are inconsistent with a conventional weak-coupling charge-density wave driven by Fermi-surface nesting"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2a–k; ED4, ED7
- **References cited for it:** none
- **Depends on:** A-06, B-02, B-03, B-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-26

### C-09
- **Text (verbatim):** "Both crystals emerge in a metallic regime"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 2
- **Headline:** no (abstract "metallic transport" is part of C-11)
- **Evidence offered in the paper:** Fig. 1f Corbino trace; ED2 (other device)
- **Depends on:** A-08
- **Supplementary material:** needed; available
- **Checklist items:** P-5, P-13

### C-10
- **Text (verbatim):** "The Fermi surface extracted from quasiparticle-interference measurements lacks the geometry to account for the observed crystal patterns through conventional nesting."
- **Location:** abstract; p. 4–7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b–d; Fig. 2a, c, g; ED3, ED7
- **Depends on:** A-05, A-06, B-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13, P-26

### C-11
- **Text (verbatim):** "Together with metallic transport and a crystal-site density much lower than the doped carrier density, this supports metallic electron crystals in which a subset of the carriers crystallizes."
- **Location:** abstract; p. 6, 11
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f; Fig. 2i
- **References cited for it:** [7], [8], [9]
- **Depends on:** C-01, C-02, C-05, C-09, A-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

## Group D: Thermal melting and the T–VG phase diagram

### D-01
- **Text (verbatim):** "the peak amplitudes decrease monotonically with temperature and drop sharply near the critical temperature of 3.1 K"
- **Location:** p. 8; Fig. 3i
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–d, i; ED9
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-11, P-23

### D-02
- **Text (verbatim):** "Upon further warming to 4.2 K (Fig. 3e), the long-range order rapidly disappears, leaving only localized remnant correlations near impurities."
- **Location:** p. 9; Fig. 3e, j
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e–h, j; ED9; ED8d
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-22

### D-03
- **Text (verbatim):** "the honeycomb crystal becomes increasingly ordered, developing a clear lattice pattern at T = 3.8 K across the entire 400-nm-wide field of view (Fig. 3f)"
- **Location:** p. 8; Fig. 3f, g, j
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e–h, j; ED10
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-20, P-22

### D-04
- **Text (verbatim):** "is reminiscent of the Pomeranchuk effect, in which entropy associated with internal degrees of freedom stabilizes the solid phase over a degenerate Fermi liquid at elevated temperatures"
- **Location:** p. 9; Fig. 3j, k; ED10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3j; ED10
- **References cited for it:** [19], [48]–[51]
- **Depends on:** D-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13, P-28

### D-05
- **Text (verbatim):** "The critical carrier density for the oblique-to-honeycomb transition is nearly temperature independent, whereas the density ranges of both crystal phases narrow with increasing temperature."
- **Location:** p. 9; Fig. 3k
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3k; ED6, ED8, ED10f
- **Supplementary material:** needed; available
- **Checklist items:** P-3, P-22

## Group E: Magnetic response

### E-01
- **Text (verbatim):** "At 1.5 T, a clear √2 × √2 superstructure emerges in the real-space image"
- **Location:** p. 10; Fig. 4a, b; ED11
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, b and FT; ED11
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10, P-23

### E-02
- **Text (verbatim):** "The splitting increases linearly as the magnetic field increases (Fig. 4f), corresponding to an effective g-factor of 16.0±1.1."
- **Location:** abstract; p. 10; Fig. 4e, f
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4e, f; ED11
- **Depends on:** E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-11, P-17, P-23

### E-03
- **Text (verbatim):** "This large g-factor, far exceeding the free-electron value, indicates that the splitting is unlikely to arise from spin Zeeman coupling and is instead consistent with opposite orbital magnetization on the two crystal sublattices."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f; ref 28 is cited elsewhere for Berry curvature
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-27

### E-04
- **Text (verbatim):** "a field as small as B = 50 mT noticeably sharpens the honeycomb pattern"
- **Location:** abstract ("domain stabilization by a small magnetic field"); p. 10; Fig. 4g, h; ED12
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** one image pair, Fig. 4g, h; ED12a, b (zero-field state prepared by a fast gate cycle)
- **Depends on:** B-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-20

### E-05
- **Text (verbatim):** "the honeycomb crystal emerges in the same region of the phase diagram where transport measurements previously identified orbital magnetism"
- **Location:** abstract; p. 10; ED2
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** ED2 (different device); Fig. 1e (estimated trajectory)
- **References cited for it:** [10], [59]
- **Depends on:** A-01, A-09, A-10, B-05
- **Supplementary material:** needed; available
- **Checklist items:** P-8, P-13, P-16

### E-06
- **Text (verbatim):** "The marked response to a small magnetic field may be interpreted as field-induced alignment of orbital magnetic domains."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** E-04 only
- **Depends on:** E-04, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-27

## Group F: Interpretation and significance

### F-01
- **Text (verbatim):** "These observations suggest that the honeycomb phase may be a metallic anomalous Hall crystal."
- **Location:** p. 3; abstract; Discussion p. 11
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** B-07, B-08, E-04, E-05; Discussion
- **References cited for it:** [1]–[6]
- **Depends on:** B-08, C-11, E-04, E-05, E-06
- **Supplementary material:** needed; available
- **Checklist items:** P-8, P-12, P-13

### F-02
- **Text (verbatim):** "the magnetic-field response of the oblique crystal is consistent with an orbital-antiferromagnetic state, in which the spontaneously formed electronic lattice hosts oppositely oriented orbital magnetic moments on neighboring sites"
- **Location:** p. 3; abstract; Discussion p. 11–12
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a–f; ED11
- **Depends on:** E-01, E-02, E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-13, P-27

### F-03
- **Text (verbatim):** "The cancellation of these opposing orbital moments naturally accounts for the absence of an anomalous Hall response."
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** ED2c (a different device, no Hall data in the STM device)
- **Depends on:** F-02, E-05
- **Supplementary material:** needed; available
- **Checklist items:** P-8, P-13

### F-04
- **Text (verbatim):** "Here we use scanning tunneling microscopy and spectroscopy to visualize emergent electronic crystals in rhombohedral hexalayer graphene."
- **Location:** abstract; p. 2–3
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** B-01, B-02, B-05, C-05, C-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-13

### F-05
- **Text (verbatim):** "These results establish a new paradigm of electron crystallization in which charge order is intertwined with orbital magnetism."
- **Location:** abstract; Discussion p. 12
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** whole paper; the Discussion adds "Further studies are needed to fully establish this connection" (p. 12)
- **Depends on:** F-01, F-02, E-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-13, P-14

### F-06
- **Text (verbatim):** "Direct real-space observation of these unconventional crystalline states, however, has remained elusive."
- **Location:** abstract; p. 2
- **Type:** significance
- **Tier:** 1, a statement of novelty
- **Headline:** no
- **Evidence offered in the paper:** introduction survey (p. 2); refs 20–23, 41–47
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-07
- **Text (verbatim):** "Strongly interacting electrons can spontaneously break spatial symmetries to form electron crystals, exemplified by the Wigner crystal."
- **Location:** abstract; p. 2
- **Type:** citation
- **Tier:** 1, textbook background
- **Headline:** no
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-08
- **Text (verbatim):** "Recent theoretical and experimental studies of topological flat bands in rhombohedral graphene have suggested the possibility of more exotic forms of electronic crystallization"
- **Location:** abstract; p. 2
- **Type:** citation
- **Tier:** 1, background with citations
- **Headline:** no
- **References cited for it:** [1]–[9]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-09
- **Text (verbatim):** "The coexistence with itinerant carriers provides a natural explanation for why the anomalous Hall response is not quantized."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** ED2c (a different device, Rxy up to about 300 Ω)
- **References cited for it:** [1]
- **Depends on:** F-01
- **Supplementary material:** needed; available
- **Checklist items:** P-8, P-17

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Strongly interacting electrons can…" | F-07 |
| Abstract 2: "Recent theoretical and experimental studies…" | F-08 |
| Abstract 3: "Direct real-space observation…" | F-06 |
| Abstract 4: "Here we use scanning tunneling microscopy…" | F-04, B-01, B-02, B-05 |
| Abstract 5: "At low electric fields and over a finite range of hole doping…" | A-01, B-01, B-05, C-03, C-07, B-09, C-06 |
| Abstract 6: "The Fermi surface extracted from quasiparticle-interference…" | C-10, A-05, A-06, B-06, C-08 |
| Abstract 7: "Together with metallic transport…" | C-11, C-01, C-02, C-09, A-08 |
| Abstract 8: "The honeycomb crystal occupies the same phase space…" | E-05, E-04, E-06, F-01, A-09, A-10 |
| Abstract 9: "With increasing magnetic fields, the oblique phase develops…" | E-01, E-02 |
| Abstract 10: "It could be interpreted as an orbital-antiferromagnetic electron crystal…" | F-02, E-03 |
| Abstract 11: "These results establish a new paradigm…" | F-05 |
| Text p. 5–7: "The abrupt change in lattice symmetry and real-space phase coexistence provides evidence…" | C-07 |
| Text p. 6: "nCrystal evolves continuously…favoring an electron crystal interpretation" | C-04, C-05 |
| Text p. 8–9: "The honeycomb phase exhibits markedly different temperature dependence" | D-02, D-03, D-04 |
| Text p. 9: "The critical carrier density…" | D-05 |
| Text p. 3: "As demonstrated below…associated with the formation of electron crystal phases" | A-03, A-10 |
| Text p. 3–4: spectral peak assignment and QPI band structure | A-04, A-05 |
| Discussion p. 11–12: "We propose a phenomenological picture…" to "…absence of an anomalous Hall response" | F-01, F-02, F-03, F-09 |
| Discussion p. 12: "Our observations reveal a new paradigm…Further studies are needed…" | F-05 |
| Methods p. 15: "Simultaneously acquired topographic images…" | A-07 |
| Methods p. 16: Corbino measurement | A-08 |
| Methods p. 16–17: extraction of crystal parameters; Bragg amplitude | C-01, C-03, D-01 |

## Reading list for Phase 4

High priority from Phase 1 and the main outside support for headline or tier-3 claims: ref 10 (A-01, A-09, A-10, E-05); ref 1 (B-08, F-01, F-09); refs 7, 8, 9 (C-11); ref 59 (E-05, ED2 caption). Refs 5, 36 and 48–51 stay medium and are not deep-dived; the Pomeranchuk references are used only through record checks and are marked unverified in the review where relied on.
