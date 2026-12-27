# Phase 2: Claims registry

35 claims in five groups. Claim texts are verbatim from the PDF text; an ellipsis marks trimmed words (several trims avoid words that the PDF hyphenates across lines or inline symbols). Supplementary material was read from the arXiv source package (see `00_extraction.md`, section 5).

## Group A: Samples, strain and model set-up

### A-01
- **Text (verbatim):** "The deposited CFA films are amorphous under the present deposition conditions."
- **Location:** p. 2, methods; SM S1
- **Type:** observation
- **Tier:** 1, a routine structural statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no diffraction or TEM in the paper or SM)
- **Supplementary material:** not needed for the statement; SM available and shows no structural data
- **Checklist items:** P-5, P-13

### A-02
- **Text (verbatim):** "confirming an intentionally Al-rich composition (≈ 52 at.% Al)"
- **Location:** p. 2, results; SM S4, Fig. S5
- **Type:** quantity
- **Tier:** 2, the composition is the premise of the title
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (one EDXS spectrum with a quantification table)
- **Supplementary material:** fully needed; available from the arXiv source package
- **Checklist items:** P-3, P-5, P-14, P-26, P-28

### A-03
- **Text (verbatim):** "Uniaxial in-plane strain ... in the range of 0–0.25% was introduced via controlled bending of the flexible PI substrate."
- **Location:** p. 2, methods; SM S2, Fig. S1, Table S1
- **Type:** method
- **Tier:** 1, a standard bending method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; SM S2 formula ε = t/(2R + t); Table S1
- **References cited for it:** [28]–[31]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-5

### A-04
- **Text (verbatim):** "with no observable cracks, delamination, or strain-induced surface buckling up to the maximum applied strain of 0.25%"
- **Location:** p. 2, results; SM Fig. S4
- **Type:** observation
- **Tier:** 1, routine morphology check
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(a), one SEM image at +0.25%; AFM on unstrained films
- **Supplementary material:** fully needed; available
- **Checklist items:** P-9, P-20

### A-05
- **Text (verbatim):** "It is seen that any change in the U parameters around these values does not impact the results significantly."
- **Location:** p. 2, methods
- **Type:** method
- **Tier:** 2, the conclusions rest on a DFT+U magnetic ground state
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [38]–[40]
- **Supplementary material:** not needed; the SM shows no U variation
- **Checklist items:** P-10, P-27

### A-06
- **Text (verbatim):** "To model the effect of Al enrichment ... configuration was constructed by modifying an inverse-Huesler framework to yield a 50% Al occupancy on the Co sublattice"
- **Location:** p. 2, methods; SM S3, Fig. S2
- **Type:** method
- **Tier:** 1, a description of the model cell
- **Headline:** no
- **Evidence offered in the paper:** SM S3, Fig. S2(c), Table S2; inset of Fig. 5(b)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15

## Group B: Strain-dependent anisotropy and magnetostriction

### B-01
- **Text (verbatim):** "the films retain dominant in-plane magnetic anisotropy, as evidenced by the higher saturation field and reduced remanence in the out-of-plane configuration"
- **Location:** p. 3; SM Fig. S8
- **Type:** observation
- **Tier:** 1, expected for a 25 nm soft film
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8 (SQUID in-plane and out-of-plane loops)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17, P-25

### B-02
- **Text (verbatim):** "Under tensile strain, the parallel geometry exhibits enhanced coercivity and increased loop squareness, indicating stabilization of the easy axis along the strain direction"
- **Location:** p. 3; Fig. 2(a)
- **Type:** observation
- **Tier:** 1, standard inverse-magnetostriction behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a); Fig. 3(a); Fig. S6(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### B-03
- **Text (verbatim):** "Upon applying compressive strain, this trend reverses ... while the perpendicular direction becomes magnetically favorable"
- **Location:** p. 3; Fig. 2(b),(d)
- **Type:** observation
- **Tier:** 1, standard inverse-magnetostriction behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b),(d); Fig. S6(e–h)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "increases from 0.22 to 0.89, whereas in the perpendicular geometry it decreases to 0.03, confirming strong uniaxial anisotropy along the strain axis"
- **Location:** p. 3; Fig. 3(a)
- **Type:** quantity
- **Tier:** 1, values read from loops
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-16

### B-05
- **Text (verbatim):** "evidencing a nearly 90◦ switching of the in-plane uniaxial anisotropy between tensile and compressive states"
- **Location:** p. 3; Fig. 3(b); abstract (easy-axis rotation)
- **Type:** interpretation
- **Tier:** 1, expected for a film with non-zero magnetostriction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b); Fig. 2; Fig. 3(a); Fig. S7
- **Depends on:** B-02, B-03
- **Supplementary material:** partly needed (Fig. S6, S7); available
- **Checklist items:** P-12, P-17

### B-06
- **Text (verbatim):** "exhibit a reversible ... rotation of the magnetic easy axis"
- **Location:** p. 1, introduction
- **Type:** observation
- **Tier:** 1, reversibility within the elastic range is ordinary
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 3 for the rotation; nothing shown for reversibility
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-07
- **Text (verbatim):** "Within the magnetoelastic framework, Ku ∝ λσ, yielding a positive magnetostriction coefficient for the film."
- **Location:** p. 3; abstract
- **Type:** interpretation
- **Tier:** 1, sign of λ from the easy-axis direction
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3 (easy axis along tensile strain); Fig. 4(c)
- **References cited for it:** [30], [41]
- **Depends on:** B-05
- **Supplementary material:** partly needed (S5, S8); available
- **Checklist items:** P-16, P-23

### B-08
- **Text (verbatim):** "The extracted value λ = 4.8 × 10−6"
- **Location:** p. 3; Fig. 4(c); SM S8
- **Type:** quantity
- **Tier:** 2, a new material constant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c); SM S8 equations
- **References cited for it:** [47], [48]
- **Depends on:** B-09
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-16, P-23

### B-09
- **Text (verbatim):** "decreases monotonically with tensile strain, whereas under compressive strain it exhibits a non-monotonic variation"
- **Location:** p. 3; Fig. 4(b)
- **Type:** observation
- **Tier:** 2, strain dependence of the uniaxial anisotropy constant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b); SM S7 (Ku = µ0HsMs/2)
- **References cited for it:** [45]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-10, P-16, P-17, P-23

### B-10
- **Text (verbatim):** "is consistent with previous reports"
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 1, comparison with literature values
- **Headline:** no
- **Evidence offered in the paper:** the value in Fig. 4(c)
- **References cited for it:** [47], [48]
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group C: Saturation magnetization under strain

### C-01
- **Text (verbatim):** "Ms increases under compressive strain but decreases under tensile strain, as shown in Fig. 4 (a)"
- **Location:** p. 3; Fig. 4(a); abstract
- **Type:** observation
- **Tier:** 3, opposite in sign to and far larger than the trend the paper calls conventional
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a); Fig. S8
- **Depends on:** A-03
- **Supplementary material:** fully needed (Table S1, S7, S8); available
- **Checklist items:** P-3, P-4, P-6, P-7, P-9, P-11, P-12, P-19, P-21, P-22, P-24

### C-02
- **Text (verbatim):** "which is opposite to the behavior commonly reported in Heusler alloys [24–26]"
- **Location:** p. 1, introduction; restated p. 3
- **Type:** citation
- **Tier:** 1, a statement of prior work
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [24], [25], [26]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### C-03
- **Text (verbatim):** "This inversion indicates a fundamentally modified magnetoelastic response in the Al-rich regime."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 3, attributes an anomalous effect to composition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Depends on:** C-01, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-11

## Group D: First-principles results and their link to the experiment

### D-01
- **Text (verbatim):** "we observe that the magnetic moments vary weakly and monotonically, preserving ferromagnetic order"
- **Location:** p. 4; Fig. 5(a); Table I
- **Type:** model
- **Tier:** 1, known behaviour of Co2FeAl
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a); Table I
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-02
- **Text (verbatim):** "parallel Co and Fe moments and an integer total moment ... consistent with Slater-Pauling expectations"
- **Location:** p. 4; Table I; Fig. 5(a)
- **Type:** model
- **Tier:** 1, established for Co2FeAl
- **Headline:** no
- **Evidence offered in the paper:** Table I; Fig. 5(a)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-03
- **Text (verbatim):** "The structure is both dynamically and thermodynamically stable, as the phonon dispersion calculations reveal no imaginary modes, and the computed formation energy is negative"
- **Location:** p. 4; SM Fig. S3
- **Type:** model
- **Tier:** 2, stability of a new model compound
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3; formation energy asserted, no value
- **Depends on:** A-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-13, P-17

### D-04
- **Text (verbatim):** "magnetic moments reveal antiparallel Co-Fe coupling ... resulting in a substantially reduced total moment per formula unit"
- **Location:** p. 4; Table I
- **Type:** model
- **Tier:** 2, a new result within DFT+U
- **Headline:** no
- **Evidence offered in the paper:** Table I (zero-strain row); Fig. 5(b)
- **Depends on:** A-05, A-06
- **Supplementary material:** not needed (the cited "Table I in SM" does not exist)
- **Checklist items:** P-16, P-27

### D-05
- **Text (verbatim):** "The absence of an integer magnetic moment indicates itinerant Stoner-type magnetism rather than rigid Slater–Pauling behavior."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, a passing interpretation
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-06
- **Text (verbatim):** "compressive strain enhances the total magnetic moment, while tensile strain suppresses it [Fig. 5 (b)]"
- **Location:** p. 4; Fig. 5(b); Table I
- **Type:** model
- **Tier:** 2, a new model result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b); Table I
- **Depends on:** A-05, A-06, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16, P-27

### D-07
- **Text (verbatim):** "is consistent with the experiment [Fig. 4 (a)]"
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 2, links the model to the measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b) against Fig. 4(a)
- **Depends on:** C-01, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14, P-28

### D-08
- **Text (verbatim):** "Under compressive strain, the Co moment undergoes a spin-flip (sign reversal, Table I) and aligns parallel to the Fe moment"
- **Location:** p. 4; Table I
- **Type:** model
- **Tier:** 2, a new model result
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-05, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-27

### D-09
- **Text (verbatim):** "Compressive strain broadens these features and shifts spectral weight away from the Fermi level, stabilizing the high-spin ferromagnetic state. However, tensile strain sharpens the DOS near EF"
- **Location:** p. 4; SM Fig. S9
- **Type:** model
- **Tier:** 2, the stated electronic mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9(d–f)
- **Depends on:** D-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17

### D-10
- **Text (verbatim):** "First-principles calculations reveal that this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment."
- **Location:** abstract; restated pp. 1, 6
- **Type:** interpretation
- **Tier:** 3, assigns a microscopic cause to an anomalous measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Table I; Fig. S9; Landau discussion
- **Depends on:** A-01, A-02, C-01, D-06, D-07, D-09
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-11, P-12, P-13, P-28

### D-11
- **Text (verbatim):** "This leads to a highly sensitive, sublattice-dependent magnetic state, consistent with a strain-induced reconfiguration of Co and Fe moments."
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 3, a sublattice-resolved state of the films
- **Headline:** no
- **Evidence offered in the paper:** Table I (model only); no sublattice-resolved measurement
- **Depends on:** D-08, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Group E: Landau interpretation, conclusions and significance

### E-01
- **Text (verbatim):** "The corresponding curvature of the free-energy landscape is smaller, so that ... amplifies the effect of strain on the sublattice moments"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, a mechanism stated from a phenomenological model
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1)–(6); no coefficients evaluated
- **Depends on:** D-06
- **Supplementary material:** partly needed (SM last section); available
- **Checklist items:** P-13

### E-02
- **Text (verbatim):** "Equation 5 shows that the magnetic response to strain depends on both the explicit strain dependence of the electronic interactions and the curvature of the magnetic free-energy minimum."
- **Location:** p. 6; Eqs. (1)–(6)
- **Type:** model
- **Tier:** 1, a derivation that can be checked
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1)–(6)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-03
- **Text (verbatim):** "Our results demonstrate that local compositional tuning can fundamentally alter magnetoelastic behavior, establishing strain-controlled sublattice compensation as a route toward programmable magnetic functionality in flexible spintronic systems."
- **Location:** abstract
- **Type:** significance
- **Tier:** 3, a general claim about composition and a new control route
- **Headline:** yes
- **Evidence offered in the paper:** the paper as a whole
- **Depends on:** C-01, C-03, D-10, D-11
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13

### E-04
- **Text (verbatim):** "Mechanical bending enables reversible tuning of magnetic anisotropy, coercivity, and saturation magnetization."
- **Location:** p. 6, summary
- **Type:** significance
- **Tier:** 2, a stated conclusion
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** B-05, C-01
- **Supplementary material:** partly needed (Table S1); available
- **Checklist items:** P-13, P-22

### E-05
- **Text (verbatim):** "These results establish Al-rich Fe–Co–Al as a promising platform for ... flexible spintronic and magnetic sensing applications"
- **Location:** p. 6, summary
- **Type:** significance
- **Tier:** 1, an outlook statement
- **Headline:** no
- **Evidence offered in the paper:** the paper as a whole
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Strain engineering of magnetic properties offers..." | background, no claim of this paper |
| Abstract 2: "Here, we report an unconventional magnetoelastic response..." | C-01, C-02, C-03 |
| Abstract 3: "While the films exhibit a conventional positive magnetostriction coefficient..." | B-05, B-07, B-08, C-01 |
| Abstract 4: "First-principles calculations reveal..." | D-10, D-06, D-07, D-09, A-02 |
| Abstract 5: "This leads to a highly sensitive, sublattice-dependent magnetic state..." | D-11, D-08 |
| Abstract 6: "Our results demonstrate that local compositional tuning..." | E-03 |
| Summary 1: "In summary, we demonstrate a strong and unconventional strain-controlled magnetic response..." | C-01, C-03 |
| Summary 2: "Mechanical bending enables reversible tuning..." | E-04, B-06 |
| Summary 3: "The Al-rich Co-Fe-Al films exhibit an inverted strain dependence..." | C-01 |
| Summary 4: "Strain also induced a clear rotation of the uniaxial easy axis..." | B-03, B-05 |
| Summary 5: "First-principles calculations reveal that this behavior arises..." | D-10, D-06, D-09 |
| Summary 6: "These results establish Al-rich Fe–Co–Al as a promising platform..." | E-05 |

## Reading list for Phase 4

- [24] Ahmad, Srivastava, Das (2020): high priority; main outside support for the "conventional" trend (C-02).
- [25] Martinez Outomuro et al. (2026): high priority; same role.
- [26] Oh, Kim, Ha (2026): high priority; same role.
- [47] Gueye et al. (2014): high priority; the comparison value for λ and the source of the elastic constants (B-08, B-10); also the benchmark for how bending-strain anisotropy is measured.
- [48] Mahfouzi, Carman, Kioussis (2020): medium priority, read because B-10 names it beside [47].

## Note to the user after Phase 2

35 claims in five groups (A: samples and model set-up, 6; B: anisotropy and magnetostriction, 10; C: saturation magnetization, 3; D: first-principles results, 11; E: Landau model and conclusions, 5); five are headline. Ad hoc checklist items were written for magnetometry under strain, magnetoelastic-anisotropy extraction, EDXS of a thin buried layer and DFT+U of strained magnetic alloys. Reading list: references [24], [25], [26], [47], [48]. The Supplemental Material is not in the PDF or among ancillary files but was found in the arXiv source package and read; three items it or the text promises ("Table I in SM", the "complete dataset" of MOKE loops, the full set of SQUID loops) are not in it. The run is automated, so the review carried on without a reply.
