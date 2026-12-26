# Phase 2: Claims registry


## Group A: Methods and data

### A-01
- **Text (verbatim):** "With rolling velocities v ≲ 20 µm/s, the particle Reynolds number is Re = ρw va/η ≲ 10−4 and thus, inertia is negligible"
- **Location:** Sec. II.D, p. 2
- **Type:** quantity
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** stated values
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5, P-18, P-19

### A-02
- **Text (verbatim):** "The magnetic field was ∼10 mT for f ≤ 20 Hz and ∼15 mT for 20 < f ≤ 40 Hz, ensuring synchronous rotation in this frequency range."
- **Location:** Sec. II.C, p. 2
- **Type:** method
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5, P-18, P-19

### A-03
- **Text (verbatim):** "It has been shown that the effect of the RPY tensor upon these spherical beads approximates well the effect of higher-order contributions upon the solid body"
- **Location:** Sec. II.F, p. 3
- **Type:** citation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5, P-18, P-19

### A-04
- **Text (verbatim):** "To simulate the experimental system, we used a homemade Stokesian Dynamics [27] code written in CUDA/C++."
- **Location:** Sec. II.F, p. 3
- **Type:** method
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Sec. II.F, Figs. 3, S1, S4, Movie SM3
- **References cited for it:** [27]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-1, P-5, P-18, P-19

### A-05
- **Text (verbatim):** "The numerical data underlying the figures in the main text and Supplementary Information are openly available in the Zenodo repository"
- **Location:** Data availability, p. 8
- **Type:** method
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** DOI given
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5, P-18, P-19


## Group B: Single-obstacle measurements

### B-01
- **Text (verbatim):** "It then moves away from the obstacle and relaxes to a larger quasi-steady separation, which we define as the scattering distance rsc"
- **Location:** Sec. III.A, p. 3
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,c; SM1, SM2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9, P-14

### B-02
- **Text (verbatim):** "For t > 0, ξ(t) becomes transiently negative, indicating a brief reversal of the particle motion"
- **Location:** Sec. III.A, p. 3
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-14

### B-03
- **Text (verbatim):** "The minimum distance, rmin, depends only weakly on f"
- **Location:** Sec. III.A, p. 4
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9, P-14

### B-04
- **Text (verbatim):** "the scattering distance, rsc, increases systematically"
- **Location:** Sec. III.A, p. 4
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-14

### B-05
- **Text (verbatim):** "leading to a scattering distance that increases as rsc ∼ f 1/2"
- **Location:** Abstract; Sec. IV; Fig. 2d
- **Type:** quantity
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-14

### B-06
- **Text (verbatim):** "for each prescribed height, data at different frequencies collapse onto a single curve"
- **Location:** Sec. III.A, p. 5, Fig. 3
- **Type:** model
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-14

### B-07
- **Text (verbatim):** "rmin is set by the particle height and obstacle geometry alone"
- **Location:** Sec. III.A, p. 4
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 2, 3; Fig. 3
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-14


## Group C: Lift mechanism

### C-01
- **Text (verbatim):** "which generates a vertical lift that competes with the frequency-independent buoyant weight"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 5; Fig. S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-02
- **Text (verbatim):** "finite obstacle height breaks the vertical symmetry of the rotational flow, generating a hydrodynamic lift"
- **Location:** Abstract; Sec. III.A; Sec. IV, p. 8
- **Type:** interpretation
- **Tier:** 3, asserts a new mechanism tied to obstacle height
- **Headline:** yes
- **Evidence offered in the paper:** argument, p. 5; Fig. S1
- **References cited for it:** [23], [34]
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-03
- **Text (verbatim):** "producing a vertical hydrodynamic lift that is absent in the large-obstacle limit"
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-04
- **Text (verbatim):** "However, such lift occurs only at short distances"
- **Location:** Sec. III.A, p. 5
- **Type:** citation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [32], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-05
- **Text (verbatim):** "The resulting vertical displacement weakens the hydrodynamic coupling with the substrate, leading to a scattering distance that increases"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 2; Fig. S1
- **References cited for it:** [31]
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-06
- **Text (verbatim):** "The square-root scaling follows directly from the lift scaling linearly with f and decaying as r−2"
- **Location:** Sec. III.A, p. 5
- **Type:** model
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3–5
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-07
- **Text (verbatim):** "directly showing the particle moving away from the obstacle while rising above the substrate before escaping"
- **Location:** Sec. III.A, p. 5
- **Type:** model
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-08
- **Text (verbatim):** "For much larger obstacles, this asymmetry is suppressed, consistent with the stable hydrodynamic trapping reported previously"
- **Location:** Sec. III.A, p. 5
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [21]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20

### C-09
- **Text (verbatim):** "the particle becomes hydrodynamically trapped at a well-defined orbit radius, escaping only through thermal fluctuations"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-16, P-19, P-20


## Group D: Lattice penetration and scattering

### D-01
- **Text (verbatim):** "At low frequencies, the particle penetrates the lattice, whereas at higher frequencies it is scattered and slides along the lattice edge."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4a,b, 6b–d; SM4, SM5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9

### D-02
- **Text (verbatim):** "When this distance becomes sufficiently large relative to the spacing between neighboring obstacles, the lattice edge acts as a hydrodynamic barrier that prevents penetration."
- **Location:** Abstract; Sec. III.B
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2d, 4b
- **Depends on:** B-04, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9

### D-03
- **Text (verbatim):** "The transition shifts to higher frequencies as lp increases, in agreement with the predicted scaling f ∗ ∼ lp2 ."
- **Location:** Sec. III.B, p. 5
- **Type:** comparison
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9

### D-04
- **Text (verbatim):** "The steady-state distance d (Fig. 4c) increases with f for all lattice spacings, following the same scaling d ∼ f 1/2"
- **Location:** Sec. III.B, p. 5
- **Type:** quantity
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4c, S3
- **Depends on:** B-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9

### D-05
- **Text (verbatim):** "The same scaling is observed for a continuous wall, for which d is larger than for the obstacle lattices at the same frequency."
- **Location:** Sec. III.B, p. 5
- **Type:** comparison
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4c, S3e
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9

### D-06
- **Text (verbatim):** "as also reproduced by numerical simulations (see Movie SM3)"
- **Location:** Sec. III.B, p. 5
- **Type:** model
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Movie SM3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-9

### D-07
- **Text (verbatim):** "particles of the same size but different densities can therefore exhibit different values of rsc"
- **Location:** Sec. III.B, p. 6
- **Type:** significance
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Eq. 5
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9


## Group E: Sliding along a tilted edge

### E-01
- **Text (verbatim):** "the particle enters a sustained sliding state at a nearly constant distance d from the lattice edge"
- **Location:** Sec. III.C, p. 6
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6; SM4, SM5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12, P-13, P-15

### E-02
- **Text (verbatim):** "the obstacle-induced pressure arrests penetration without suppressing the tangential component of the rolling motion"
- **Location:** Sec. III.C, p. 6
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-03
- **Text (verbatim):** "we find that d increases and vsc decreases with θ"
- **Location:** Sec. III.C, p. 7
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4a,b
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12, P-13, P-15

### E-04
- **Text (verbatim):** "For large obstacle spacings, vsc increases with f , whereas for the densest lattice (lp = 6 µm) it increases at low frequencies and then saturates"
- **Location:** Sec. III.C, p. 7
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-05
- **Text (verbatim):** "The distribution shifts to larger d and broadens with increasing frequency"
- **Location:** Fig. 5 caption; Sec. III.C
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-06
- **Text (verbatim):** "producing a non-monotonic dependence of the sliding velocity on particle–edge separation"
- **Location:** Sec. IV, p. 8
- **Type:** observation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5d, 6a
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-07
- **Text (verbatim):** "Together with the non-monotonic dependence of vsc on d, this provides an explanation for the saturation of the sliding velocity at high frequencies."
- **Location:** Sec. III.C, p. 7
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b–d
- **Depends on:** E-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-08
- **Text (verbatim):** "As lp increases, the angular modulation becomes more pronounced"
- **Location:** Sec. III.C, p. 7
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6e–g
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-09
- **Text (verbatim):** "The velocity maximum shifts to larger d as lp increases"
- **Location:** Sec. III.C, p. 7, Fig. 6a
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15

### E-10
- **Text (verbatim):** "the particle in a denser lattice is pushed beyond the maximum, whereas in a more open lattice it is not"
- **Location:** Sec. III.C, p. 7
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5a, 6a
- **Depends on:** E-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15


## Group F: Collective sliding

### F-01
- **Text (verbatim):** "Particles sliding together move faster than an isolated particle across the full frequency range examined"
- **Location:** Sec. III.D, p. 7, Fig. 7a
- **Type:** observation
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a; SM6
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-14, P-17

### F-02
- **Text (verbatim):** "The same boundary also supports collective sliding, with hydrodynamically coupled particles moving faster than isolated rollers."
- **Location:** Sec. IV, p. 8; Sec. III.D
- **Type:** interpretation
- **Tier:** 2, new result within low-Reynolds-number hydrodynamics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7; SM6
- **References cited for it:** [35], [36]
- **Depends on:** F-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-14, P-17

### F-03
- **Text (verbatim):** "their steady distance d from the lattice edge remains comparable to that of an isolated particle within experimental uncertainty"
- **Location:** Sec. III.D, p. 7
- **Type:** comparison
- **Tier:** 1, routine measurement or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-14, P-17


## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The transport of driven particles…" | background, no claim |
| Abstract 2: "While the role of media geometry…" | background, no claim |
| Abstract 3: "Here, we study a rotating magnetic particle…" | description, no claim |
| Abstract 4: "At low frequencies, the particle penetrates…" | D-01 |
| Abstract 5: "We show that this transition originates…" | C-01, C-02 |
| Abstract 6: "The resulting vertical displacement weakens…" | C-05, B-05 |
| Abstract 7: "When this distance becomes sufficiently large…" | D-02 |
| Abstract 8: "These results show how driving frequency…" | D-01, D-02 |
| Conclusions: "First, finite obstacle height breaks…" | C-02, C-05, B-05 |
| Conclusions: "The competition between this distance…" | D-02 |
| Conclusions: "Second, the lateral discreteness…" | E-06 |
| Conclusions: "The same boundary also supports collective sliding…" | F-02 |
| Conclusions: "More broadly, our results illustrate…" | D-01, D-02 |
| Conclusions: "Although hydrodynamic forces scale linearly…" | C-01 |
| Conclusions: "The interplay between obstacle geometry… applications in particle separation" | D-07 |

## Reading list for Phase 4

Refs. 21, 23, 32, 33, 22, 30, 31, 34.
