# Phase 2: Claims registry

25 claims in four groups: A devices and measured validation (8), B solver and framing (4), C entropy analysis (8), D outlook and significance (5). Page numbers are the printed main-text pages.

## Group A: Devices and measured validation

### A-01
- **Text (verbatim):** "functionalization (to stabilize carrier density values in a way that outperforms other encapsulation methods)"
- **Location:** p. 3 (introduction of the devices)
- **Type:** method
- **Tier:** 2, a comparative claim about doping stability
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence here
- **References cited for it:** [9], [22]–[29]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-02
- **Text (verbatim):** "Standard four-terminal magnetoresistances were measured at 1.6 K and 1 µA as a function of magnetic flux density, verifying the integer quantum Hall plateaus across the n-type or p-type regions."
- **Location:** Fig. 1 caption (c), p. 4; Fig. 2(c), p. 6
- **Type:** observation
- **Tier:** 1, a standard quantum Hall measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c), Fig. 2(c)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### A-03
- **Text (verbatim):** "This current level ensures operation well within the linear quantum Hall regime, preventing critical breakdown, inter-Landau-level scattering, or thermal dissipation along the p-n interfaces."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-6

### A-04
- **Text (verbatim):** "The measured plateaus closely match theoretically predicted fractions 20/9, 32/23, and 18/35"
- **Location:** p. 3; Fig. 1(d) and caption, p. 4
- **Type:** comparison
- **Tier:** 1, agreement with a known analytic result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d)
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-21, P-25

### A-05
- **Text (verbatim):** "exhibiting stable fractional plateaus"
- **Location:** Fig. 2 caption (d–g), pp. 6–7; text p. 7 ("The takeaway experimental results are plotted against horizontal dashed lines")
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d–g), dashed lines at R_H, 4/9, 3/7, 4/3 R_H
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-21, P-23, P-25

### A-06
- **Text (verbatim):** "LTspice was also used to confirm the values in Fig. 1 (d)."
- **Location:** p. 3; also p. 7 ("which also match LTspice simulations")
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no LTspice output shown)
- **References cited for it:** [30]
- **Supplementary material:** not needed (none supplied)
- **Checklist items:** P-26, P-2

### A-07
- **Text (verbatim):** "This agreement across physical multi-terminal measurements confirms that the Landauer-Büttiker network solver accurately captures the transport physics without requiring ad hoc correction factors at these grid scales."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (the basis of the abstract's "validated")
- **Evidence offered in the paper:** Figs. 1(d), 2(d–g)
- **References cited for it:** [18]–[21]
- **Depends on:** A-04, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-25, P-26

### A-08
- **Text (verbatim):** "an automated Landauer-Büttiker Python solver was developed for all three topologies and was validated by cryogenic multi-terminal transport measurements and LTspice simulations"
- **Location:** Abstract; Conclusion p. 11
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2 (rectangular devices only); LTspice asserted
- **Depends on:** A-05, A-06, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-26

## Group B: Solver and framing

### B-01
- **Text (verbatim):** "In the quantum Hall regime with perfectly equilibrated chiral edge states,"
- **Location:** p. 4 (Eq. 2, then q on p. 5), continuing "T_ij = 1 if there is a direct edge path from j to i, and 0 otherwise"
- **Type:** model
- **Tier:** 1, the standard ideal Landauer-Büttiker edge-channel network
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2–3; Supplementary Eq. S1
- **References cited for it:** [20], [21]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-25

### B-02
- **Text (verbatim):** "Directly reverse-engineering a device layout from a target CER is mathematically intractable due to three factors"
- **Location:** p. 5; Abstract ("mathematically degenerate")
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; the three factors are listed (degeneracy, gaps, "factorial scaling of matrix permutations")
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-03
- **Text (verbatim):** "This searchable database directly addresses the issue of output arbitrariness by allowing metrologists to deterministically look up and select the exact multi-terminal arrangement required to yield a specific target resistance from the dense spectrum of available states."
- **Location:** p. 5; Conclusion p. 11
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no database, lookup example or code supplied
- **Depends on:** A-08
- **Supplementary material:** fully needed, not supplied
- **Checklist items:** P-1, P-2

### B-04
- **Text (verbatim):** "calculated analytically from the Landauer-Büttiker matrix solving Python code"
- **Location:** Fig. 3 caption (b), p. 7–8; values 1776/881 … 1349/777 listed on p. 7
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, with no terminal assignments, no grid sizes and no checks given
- **Supplementary material:** fully needed, not supplied
- **Checklist items:** P-2, P-17

## Group C: Entropy analysis

### C-01
- **Text (verbatim):** "The Shannon entropy in Eq. 4 serves as a statistical measure of topological complexity and diversity of states."
- **Location:** p. 10, after Eq. 4 (p. 9)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4 and the definition of P(q_i) on p. 10
- **Supplementary material:** partly needed, available
- **Checklist items:** P-27, P-28

### C-02
- **Text (verbatim):** "The Corbino layout yields a highly degenerate spectrum (21 unique fractions for (a)), corresponding to the lowest calculated Shannon entropy (2.49 in Fig. 4 (a))."
- **Location:** p. 10; Fig. 4(a), p. 9
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a) inset
- **Supplementary material:** partly needed, available (matching panel p. 52)
- **Checklist items:** P-16, P-17, P-27

### C-03
- **Text (verbatim):** "the rectangular checkerboard maximizes the available parameter space, achieving the highest Shannon entropy of 4.72 and generating 471 unique fractions (Fig. 4 (b))"
- **Location:** p. 10; Fig. 4(b), p. 9
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b) inset
- **Supplementary material:** partly needed, available (matching panel p. 112)
- **Checklist items:** P-16, P-17, P-27

### C-04
- **Text (verbatim):** "it is found that rectangular checkerboards maximize topological complexity and tunable outputs, whereas Corbino geometries exhibit highly constrained resistance availabilities"
- **Location:** Abstract; p. 10; Conclusion p. 11 ("a clear topological hierarchy, with Corbino, triangular, and rectangular layouts exhibiting low, intermediate, and high values")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a–g) and Supplementary pp. 18–160
- **Depends on:** C-01, C-02, C-03, C-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-11, P-16, P-22, P-28

### C-05
- **Text (verbatim):** "This clear progression from low, to intermediate, to high entropy is similarly maintained at larger grid scales, as demonstrated by Fig. 4 (g)."
- **Location:** p. 10; Fig. 4(g), p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(g), Fig. 4(d–f)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16, P-18, P-22

### C-06
- **Text (verbatim):** "This constrained parameter space is a consequence of the continuous azimuthal boundary conditions and high rotational symmetry inherent to the Corbino geometry, which forces significant path degeneracy."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-28

### C-07
- **Text (verbatim):** "This maximized entropy confirms that the open boundaries of the checkerboard minimize degeneracy and produce the richest spectrum of fractional quantized resistances."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-28

### C-08
- **Text (verbatim):** "Although individual pnJ devices are bounded within an order of magnitude of"
- **Location:** p. 10 (continuing "R_H"), together with "For all cases, it should be noted that quantized resistances never go beyond an order of magnitude of R_H"
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the x axes of Fig. 4 and Supplementary panels; no bound is derived
- **Supplementary material:** partly needed, available
- **Checklist items:** P-15

## Group D: Outlook and significance

### D-01
- **Text (verbatim):** "they eliminate the parasitic contact resistances and thermal EMFs that typically accumulate in multi-element arrays"
- **Location:** pp. 10–11
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites [18, 19] for the absence of internal metallic contacts
- **References cited for it:** [9], [10], [18], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-02
- **Text (verbatim):** "significantly reducing deviations from nominal decadic values of resistance typically preferred in standards laboratories"
- **Location:** p. 11
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no star-mesh calculation or comparison
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-03
- **Text (verbatim):** "this systematic evaluation defines the operational boundaries for any quantized Hall resistance standards based on pnJ devices"
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the whole of Fig. 4 and the Supplement
- **Depends on:** A-08, C-04, C-08
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14, P-15

### D-04
- **Text (verbatim):** "Shannon entropy could be increased even further by deploying asymmetric polygon tessellations, Penrose tilings, or randomized Voronoi grids"
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 1, a stated suggestion
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-05
- **Text (verbatim):** "requires accessing values beyond the robust value seen in epitaxial graphene"
- **Location:** Abstract; p. 2 ("modern instrumentation ... typically requires calibration at higher resistance values")
- **Type:** significance
- **Tier:** 1, motivation
- **Headline:** no
- **Evidence offered in the paper:** motivation stated in the introduction
- **References cited for it:** [7]–[12]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Developing high-resistance quantized Hall resistance standards requires…" | D-05 |
| Abstract 2: "This study evaluates the available parameter space…" | C-02, C-03, C-05, C-08 |
| Abstract 3: "Because mapping desired resistances to device configurations is mathematically degenerate, an automated…" | B-02, B-03, A-08 |
| Abstract 4: "By analyzing the Shannon entropy of available states…" | C-04 |
| Conclusion 1: "In conclusion, this work establishes a comprehensive approach…" | B-03, A-08 |
| Conclusion 2: "Rather than directly reverse-engineering specific device layouts…" | B-02, A-07, A-08 |
| Conclusion 3: "The Shannon entropies of the configurations showed a clear topological hierarchy…" | C-04, C-05 |
| Conclusion 4: "Furthermore, this insight indicates that Shannon entropy could be increased…" | D-04 |
| Conclusion 5: "Coupled with knowledge of the full range of available CERs…" | D-03 |
| p. 5: "Equation 2 sets the conditions for solving for a CER." | B-01 |
| pp. 10–11: star-mesh paragraph | D-01, D-02 |

## Reading list for Phase 4

High priority from Phase 1: [18], [20], [21]. Added: [13] (opened, the basis of the equilibrated-edge-channel picture behind A-07/B-01), [30] (the LTspice model behind A-06). Sources behind a Major or Critical severity are read as far as access allows; publisher pages for [18]–[21] and [30] returned HTTP 403, so for those the access level is the abstract in the Crossref record.
