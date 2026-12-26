# Phase 2: Claims registry

## Group A: Model and mechanism

### A-01
- **Text (verbatim):** "each spin sector corresponds to a chiral channel with velocity (sY , −sX )"
- **Location:** Sec. II, p. 2, after Eq. (4)
- **Type:** model
- **Tier:** 1, elementary dispersion
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1)–(4)
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "the CSR model has a mixed ’t Hooft anomaly involving charge conservation and spin conservation symmetries U (1)c × U (1)s"
- **Location:** Sec. II, p. 2
- **Type:** citation
- **Tier:** 1, taken from [34]
- **Headline:** no
- **Evidence offered in the paper:** [34]
- **References cited for it:** [34]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "by adding an imaginary mass term to Eq. (5) that does not discriminate between different spin sectors, but dampens all momentum patches in the BZ except, say a patch near Γ = (0, 0), we can realize the anomalous dynamics."
- **Location:** Sec. II, p. 3
- **Type:** model
- **Tier:** 1, established construction
- **Headline:** no
- **Evidence offered in the paper:** Eq. (6), Fig. 1(a)
- **References cited for it:** [22], [33]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "the boundary response does not require nonreciprocal hopping because the underlying mixed charge–spin anomaly is compatible with time-reversal symmetry."
- **Location:** Sec. I, p. 2
- **Type:** model
- **Tier:** 1, symmetry of the Hamiltonian
- **Headline:** no
- **Evidence offered in the paper:** H(k) = H^T(−k), Eq. (6)
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The four simultaneous eigenvalues (sX , sY ) are, therefore, mapped to four distinct corners of the sample."
- **Location:** Sec. II, p. 3; Fig. 1(d)
- **Type:** model
- **Tier:** 2, new combination of known skin effects
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (7), Fig. 1, Fig. S3 (two of the four sectors)
- **Depends on:** A-01, A-03
- **Supplementary material:** partly needed; available

### A-06
- **Text (verbatim):** "an excitation built from a linear combination of excitations having definite spin, but where the net spin vanishes, results in a spin-resolved corner localization, and hence produces an extremal spin dipole moment"
- **Location:** Sec. II, p. 4
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. (8), Fig. 4(c)
- **References cited for it:** [36]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Circuit implementation and characterization

### B-01
- **Text (verbatim):** "At the operating frequency, the experimental circuit realizes this reduced model with γ = 1"
- **Location:** Sec. III, p. 4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Eqs. (S7)–(S27)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11

### B-02
- **Text (verbatim):** "a given spin sector may be locally injected into the circuit by applying two phase-locked voltage signals with a relative phase difference of ±π/2 on the two nodes of a chosen unit cell."
- **Location:** Sec. III, p. 4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** eigenvectors (1, ±i); Fig. 4(a,b)
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "The measured impedance matrix, shown in Fig. 3(b), agrees well with theoretical calculation"
- **Location:** Sec. III, p. 5; Fig. S2
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b), Fig. S2
- **Depends on:** B-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-11, P-12

### B-04
- **Text (verbatim):** "the eigenstates of the circuit Laplacian constructed from the measured impedance matrix, shown in Fig. 3(c), clearly highlight the abundance of corner localized states, as expected."
- **Location:** Sec. III, p. 5; Fig. 3(c)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### B-05
- **Text (verbatim):** "Of the 32 modes, 19 peak in the upper-left or lower-right corner cell."
- **Location:** Fig. 3 caption, p. 6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group C: Driven response

### C-01
- **Text (verbatim):** "In both cases, the (+, +) excitation is funneled toward the top-left corner, whereas the (−, −) excitation is directed toward the bottom-right corner."
- **Location:** Sec. III, p. 5; Fig. 4(a,b)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a,b)
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-12

### C-02
- **Text (verbatim):** "the measured phase profiles retain the characteristic ±π/2 relative phase between the two nodes within a unit cell"
- **Location:** Sec. III, p. 5; Fig. 4(a,b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 phase panels
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "the measured output clearly splits into two branches, with the (+, +) component propagating toward the top-left corner and the (−, −) component propagating toward the bottom-right corner."
- **Location:** Sec. III, p. 5; Fig. 4(c)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "A local charge-like drive excites the commuting spin sectors, which the non-Hermitian skin effect routes to distinct corners."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(c), 4(c)
- **Depends on:** C-03, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

## Group D: Interpretation of the measurements

### D-01
- **Text (verbatim):** "the resulting spatially separated, spin-resolved corner responses provide an experimental manifestation of the mixed anomaly through real-space demultiplexing."
- **Location:** Abstract; also Sec. III, p. 5 ("direct probes")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-04, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### D-02
- **Text (verbatim):** "an input with a definite spin gives rise to an ordinary skin effect, which may be interpreted as the production of a charge dipole moment"
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **References cited for it:** [36]
- **Depends on:** C-01
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "spatially separate the internal spin content of an arbitrary local excitation into distinct corner-resolved output channels, thereby acting as a demultiplexer for the internal spin."
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

## Group E: Generalization and simulations

### E-01
- **Text (verbatim):** "The Hamiltonian remains reciprocal, H(k) = H T (−k), since SaT = −Sa and nTa = na in the node basis, and hence a mapping to a passive circuit is possible."
- **Location:** Sec. IV, p. 7
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (9), SM S4
- **Supplementary material:** partly needed; available

### E-02
- **Text (verbatim):** "the spin configuration determines the drift through the vector sum of the routing directions of the occupied channels, weighted by sa λa ."
- **Location:** Sec. IV, p. 7, Eq. (10)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (10)
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "The two components retain their relative weights because their spatial profiles are related by inversion about the driven cell."
- **Location:** Sec. IV, p. 8; Figs. 5(b), S5
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** partly needed; available

### E-04
- **Text (verbatim):** "In (c), the horizontal and vertical lines direct signals toward the upper-right and upper-left corners, respectively."
- **Location:** Fig. 5 caption, p. 9
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5(c), S6
- **Supplementary material:** partly needed; available

### E-05
- **Text (verbatim):** "we extend the CSR model to an arbitrary number of mutually commuting internal degrees of freedom with independently prescribed routing directions, establishing a design principle for reciprocal non-Hermitian demultiplexers"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV, Fig. 5(a,b), SM S4
- **Depends on:** E-01, E-02
- **Supplementary material:** partly needed; available

### E-06
- **Text (verbatim):** "demonstrating its application to pattern recognition using a passive circuit."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5(c,d), S6 (simulations), SM S5
- **Depends on:** E-04
- **Supplementary material:** partly needed; available

### E-07
- **Text (verbatim):** "we propose and simulate a CSR-inspired circuit architecture that reliably performs pattern recognition."
- **Location:** Sec. I, p. 2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5(c,d), S6
- **Depends on:** E-06
- **Supplementary material:** partly needed; available

## Group F: Novelty and context

### F-01
- **Text (verbatim):** "we show that a reciprocal non-Hermitian system can map distinct internal sectors onto spatially resolved outputs."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-01
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "we have identified a route to leverage anomalous dynamics to demultiplex internal degrees of freedom without non-reciprocal couplings."
- **Location:** Sec. V, p. 8 (also end of Sec. I)
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II–IV
- **Depends on:** A-05
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "Experimental demonstrations in photonic, acoustic, mechanical, and topolectrical platforms have shown that gain-loss engineering can produce funneling, reciprocal skin effects, and higher-rank momentum-resolved boundary accumulation"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [28]–[33]
- **References cited for it:** [28], [29], [30], [31], [32], [33]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Any platform supporting mutually commuting internal degrees of freedom—including photonic, mechanical, electrical, and other synthetic settings—can, in principle, realize analogous sector-resolved skin effects."
- **Location:** Sec. V, p. 9
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** E-05
- **Supplementary material:** not needed

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "Internal degrees of freedom…" (background) | F-01 |
| Abstract 2: "In Hermitian settings…" (background) | F-01 |
| Abstract 3: "Here, we show…" | F-01 |
| Abstract 4: "We experimentally realize…" | B-01, C-01 |
| Abstract 5: "The mechanism originates…" | A-02, A-03 |
| Abstract 6: "A local charge-like drive…" | C-04 |
| Abstract 7: "We term this…" | A-05 |
| Abstract 8: "In our topolectrical circuit…" | D-01 |
| Abstract 9: "Additionally, we extend…" | E-05, E-06 |
| Sec. III conclusions on anomaly and demultiplexing | D-01, D-02, D-03 |
| Sec. V: route without non-reciprocal couplings; spin-resolved skin effect | F-02, A-05 |
| Sec. V: clock geometry, superpositions, pattern recognition | E-02, E-03, E-04, E-06 |
| Sec. V: general design principle, any platform | E-05, F-04 |

## Reading list for Phase 4

[18], [22], [28], [30], [31], [32], [33], [34], [36]; [29] if it can be opened.
