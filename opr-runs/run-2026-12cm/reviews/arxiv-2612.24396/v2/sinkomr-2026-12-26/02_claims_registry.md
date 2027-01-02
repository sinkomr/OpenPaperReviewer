# Phase 2: Claims registry

## Group A: Preparation, apparatus and analysis

### A-01
- **Text (verbatim):** "we prepare a three-dimensional (3D) spin-balanced Fermi gas of 6Li atoms in the two lowest hyperfine states, confined in a crossed optical dipole trap (ODT) at 320 G."
- **Location:** Experimental Setup, p.1
- **Type:** method
- **Tier:** 1, routine preparation
- **Headline:** no
- **Evidence offered in the paper:** procedure of Ref. [35]
- **References cited for it:** [35]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "giving a lattice spacing of d = 3.06 µm and a recoil energy of ER/h = 883.5 Hz."
- **Location:** Experimental Setup, p.2
- **Type:** quantity
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** wavelength and angle
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The magnetic field is subsequently ramped to 528 G, where the interspin s-wave interaction is strongly suppressed"
- **Location:** Experimental Setup, p.2
- **Type:** citation
- **Tier:** 1, established value
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "δf = 160 MHz and the measured path imbalance is ∆L = 34 ± 1 cm, giving φ0 = 0.57 ± 0.02 rad."
- **Location:** Appendix A, p.6
- **Type:** quantity
- **Tier:** 1, derived from geometry
- **Headline:** no
- **Evidence offered in the paper:** Eqs. A1–A5
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-05
- **Text (verbatim):** "Any residual detuning is minimized using phase-stable RF sources and verified from the static interference phase of the lattice beams."
- **Location:** Appendix A, p.6
- **Type:** method
- **Tier:** 1, instrument check
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-06
- **Text (verbatim):** "The parameters ∆ and σ0 are calibrated from the initial s-band dominated profile, yielding ∆ = 120.8 ± 1.6 µm and σ0 = 15.4 ± 1.04 µm."
- **Location:** Data Analysis, p.3
- **Type:** quantity
- **Tier:** 1, calibration value
- **Headline:** no
- **Evidence offered in the paper:** Eq. (4), Fig. 2(a)
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### A-07
- **Text (verbatim):** "Applying this fitting procedure to the initial-state profile gives an s-band fraction of 82.5 ± 1.0%."
- **Location:** Data Analysis, p.3
- **Type:** quantity
- **Tier:** 1, routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a2)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### A-08
- **Text (verbatim):** "The initial density operator is constructed from the measured band fractions and the occupied quasimomentum ensemble"
- **Location:** Appendix B, Eq. B3, p.6
- **Type:** model
- **Tier:** 1, model input
- **Headline:** no
- **Evidence offered in the paper:** Eq. B3 (0.825 s, 0.175 p); Eq. C2
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: Shortcut loading

### B-01
- **Text (verbatim):** "we implement a shortcut-to-adiabaticity (STA) protocol to transfer population from the ground band (s-band) to the first excited band (p-band), with a phase shift applied during the loading sequence."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new experimental demonstration in a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-02
- **Text (verbatim):** "using optimized piecewise-constant control of the lattice depth and phase developed in Ref. [24] to maximize the final p-band population."
- **Location:** Experimental Setup, p.2; App. B
- **Type:** method
- **Tier:** 2, optimality of a design
- **Headline:** no
- **Evidence offered in the paper:** Appendix B (L-BFGS within prescribed bounds)
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-03
- **Text (verbatim):** "The optimized control sequence gives a maximum p-band population of approximately 51% in the mixed-state model."
- **Location:** p.3
- **Type:** model
- **Tier:** 1, direct calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c), App. B
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "An optimized control sequence for the lattice depth and phase increases the p-band fraction within the lowest five bands to 45.1 ± 1.1% at the effective sequence endpoint of 54 µs."
- **Location:** Conclusion, p.4
- **Type:** quantity
- **Tier:** 2, main measured number
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2(b), 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-9

### B-05
- **Text (verbatim):** "The measured p-band fraction is 42.7 ± 0.17% for a scaling factor of 0.8 and reaches 45.1 ± 1.1% for a factor of 0.9, whereas the original sequence with a factor of 1.0 yields approximately 36%."
- **Location:** p.3
- **Type:** observation
- **Tier:** 1, comparison of three settings
- **Headline:** no
- **Evidence offered in the paper:** only the 0.9 data are shown
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### B-06
- **Text (verbatim):** "The global time rescaling provides an empirical correction for the effective timing mismatch between the nominal control sequence and its experimental implementation."
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 2, explains a 9-point difference
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (AOM time 0.8 µs in App. A)
- **References cited for it:** [40]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-07
- **Text (verbatim):** "The loading dynamics are quantitatively described by a mixed-state model that accounts for the initial band composition and occupied quasimomentum distribution."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, model–experiment agreement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-08
- **Text (verbatim):** "Time evolution of the extracted populations in the lowest five bands. The lower-right panel shows Fpop between experiment and simulation. Open circles denote experimental data, and solid lines denote mixed-state model calculations."
- **Location:** Fig. 3(c) caption, p.4
- **Type:** model
- **Tier:** 1, statement of what is plotted
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-09
- **Text (verbatim):** "Fpop remains above 96% throughout the measured evolution, indicating good quantitative agreement between the experimental and calculated band population dynamics."
- **Location:** p.3
- **Type:** comparison
- **Tier:** 1, a computed metric
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) overlap panel, Eq. (5)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-10
- **Text (verbatim):** "while the s-band fraction decreases to 21.6 ± 0.4%."
- **Location:** p.3
- **Type:** quantity
- **Tier:** 1, fit value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Supplementary material:** not needed

### B-11
- **Text (verbatim):** "The lattice ramp-up preserves the band populations, and both the ramp-up and the subsequent hold are included in the theoretical evolution."
- **Location:** p.2
- **Type:** method
- **Tier:** 1, procedure assumption
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### B-12
- **Text (verbatim):** "During the τ1–τ3 stages, the experimental quasimomentum distribution remains predominantly confined to the central Brillouin zone, while the corresponding band populations in Fig. 3(c) are redistributed mainly between the s and d bands"
- **Location:** p.3
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b),(c)
- **Supplementary material:** not needed

### B-13
- **Text (verbatim):** "The quasimomentum distribution then undergoes an abrupt splitting and rapidly extends into higher Brillouin zones, while the p-band population in Fig. 3(c) increases sharply."
- **Location:** p.3
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b),(c)
- **Supplementary material:** not needed

### B-14
- **Text (verbatim):** "Atoms at different positions therefore experience different control dynamics, which may contribute to the remaining difference between the measured and calculated transfer efficiencies."
- **Location:** p.3–4
- **Type:** interpretation
- **Tier:** 1, hedged suggestion
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### B-15
- **Text (verbatim):** "These measurements provide no evidence for appreciable radial heating between the two measurement times."
- **Location:** Appendix D, p.8
- **Type:** observation
- **Tier:** 1, routine thermometry
- **Headline:** no
- **Evidence offered in the paper:** two Ttof values
- **References cited for it:** [37]
- **Supplementary material:** not needed

### B-16
- **Text (verbatim):** "the mean axial band energy increases from approximately 12ER for the initial state to about 32ER during the shortcut sequence, consistent with the trend predicted by the mixed-state calculation"
- **Location:** Appendix D, Fig. 6, p.8
- **Type:** comparison
- **Tier:** 1, derived from the same fits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

### B-17
- **Text (verbatim):** "The increased axial band energy and characteristic momentum-space structure are consistent with substantial p-band excitation, rather than simple thermal broadening of the axial distribution."
- **Location:** Appendix D, p.8
- **Type:** interpretation
- **Tier:** 1, consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 insets
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-18
- **Text (verbatim):** "These results demonstrate direct and rapid preparation of a higher-band Fermi gas on a sub-100 µs timescale."
- **Location:** Introduction, p.1
- **Type:** significance
- **Tier:** 2, capability claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **Depends on:** B-04
- **Supplementary material:** not needed

## Group C: Phase-reset dynamics

### C-01
- **Text (verbatim):** "The band-mapped quasimomentum distribution develops a characteristic V-shaped branching pattern as the hold time increases."
- **Location:** Introduction p.1; Abstract
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(b)
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "the population fractions of the lowest five bands oscillate as the hold time varies."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, the dynamical claim of the title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c), five hold times
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### C-03
- **Text (verbatim):** "These oscillations are consistent with the mixed-state model"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, model–experiment agreement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "Fpop remains above 94% throughout the measured evolution, indicating good quantitative agreement between the experiment and the mixed-state model."
- **Location:** p.4
- **Type:** comparison
- **Tier:** 2, quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c), Eqs. (2), (6), App. C
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-11

### C-05
- **Text (verbatim):** "Therefore, the cumulative effect of finite AOM switching times is expected to be less pronounced in this protocol."
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 1, hedged expectation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "In the mixed-state model, the sudden phase shift displaces the lattice potential relative to the atoms, giving the initial state overlap with several bands of the displaced lattice."
- **Location:** Introduction, p.1; p.4; App. C
- **Type:** model
- **Tier:** 1, textbook quantum mechanics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. C1–C7
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "These oscillations arise from the coherent evolution of interband components under the phase-shifted lattice Hamiltonian, with the accumulated relative phases revealed by resetting the lattice phase before band mapping."
- **Location:** Conclusion, p.5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, App. C
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

## Group D: Framing and significance

### D-01
- **Text (verbatim):** "Our results establish a phase-controlled approach to the manipulation and detection of multiband dynamics in a fermionic optical lattice."
- **Location:** Conclusion, p.5
- **Type:** significance
- **Tier:** 2, capability claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "experimentally realizing rapid higher-band preparation and resolving the associated coherent multiband dynamics in a degenerate Fermi gas remain important challenges."
- **Location:** Introduction, p.1
- **Type:** significance
- **Tier:** 2, novelty framing
- **Headline:** no
- **Evidence offered in the paper:** literature summary
- **References cited for it:** [4], [5], [9]–[11], [15], [16], [18], [24]
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "Applying STA to a degenerate Fermi gas is challenging because a single control protocol must efficiently transfer population across a broad distribution of occupied quasimomenta [18, 24]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18], [24]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Higher Bloch bands provide access…" | background, D-02 |
| Abstract 2: "We investigate higher-band preparation…" | B-01, C-07 |
| Abstract 3: "First, we implement a shortcut…" | B-01, B-02 |
| Abstract 4: "The loading dynamics are quantitatively…" | B-07 |
| Abstract 5: "Second, we use a phase-reset…" | C-06 |
| Abstract 6: "The band-mapped quasimomentum distribution…" | C-01, C-02 |
| Abstract 7: "These oscillations are consistent…" | C-03, C-04 |
| Conclusion 1: "We have demonstrated rapid manipulation…" | B-18 |
| Conclusion 2: "An optimized control sequence…" | B-04 |
| Conclusion 3: "The observed multiband dynamics are consistent…" | B-07, C-03 |
| Conclusion 4: "Spatial inhomogeneity of the lattice depth…" | B-14 |
| Conclusion 5: "In an independent phase-reset experiment…" | C-06 |
| Conclusion 6: "The resulting quasimomentum distributions…" | C-02, C-03 |
| Conclusion 7: "These oscillations arise from…" | C-07 |
| Conclusion 8: "Our results establish…" | D-01 |
| Conclusion 9: "Extending these protocols…" | outlook, no claim |

Reading list for Phase 4: [24], [40], [18], [36].
