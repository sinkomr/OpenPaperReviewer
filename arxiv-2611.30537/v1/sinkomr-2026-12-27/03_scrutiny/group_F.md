# Phase 3: Group F, Lithium-migration implications and significance

### F-01: 0-TM fraction of the model

**Claim (verbatim).** "The 3D-ΔPDF-informed model contains 32.20(16)% 0-TM tetrahedra, compared with 26.04(14)% for random cation mixing at the same composition" (Results, p. 9; Fig. 4)

**Internal evidence.** The random value equals (5/7)^4 = 26.03%. My 12×12×12 Monte Carlo gives 31.9-32.4% for J = (-0.5, 0.5), stable from 5 to 320 attempted swaps per site.

**Literature.** None needed.

**Alternatives.** The quoted 0.16% is configuration scatter. Across quadrant points whose second-to-first ratio is -0.5 or steeper, my runs give 27.8-32.9%; the paper states the strong dependence on J and shows J = ∓0.25 and ∓0.1.

**Standard practice.** Quote a model-selection range (P-12).

**Strongest reading.** As written: the value of this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Supplementary Fig. 14
- **Summary:** Reproduced independently; the value belongs to the chosen J1, J2.

### F-02: Above-random 0-TM population

**Claim (verbatim).** "The experimentally constrained cation configurations exhibit an above-random population of 0-TM lithium-migration environments." (Abstract, p. 1)

**Internal evidence.** The experimental input is the positive (½½0) correlation. All my runs with J1 < 0, J2 > 0 gave 0-TM above 26% (27.8% and higher).

**Literature.** Liu et al. find that the Li4 probability is governed by the first-neighbour correlation [C-001].

**Alternatives.** Four-body or longer-range order could lower Li4 at the same pair correlations; the data do not test that (pair correlations only).

**Standard practice.** State that the result assumes pair interactions (P-12).

**Strongest reading.** Above random, within a pair-interaction description; the excess is not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Fig. 4; C-001
- **Summary:** A positive first-neighbour correlation raises Li4 in every tested parameter choice.

### F-03: Larger percolating network

**Check.** My implementation (Li-Li neighbours joined if either shared tetrahedron is 0-TM) gives 92.7% random and about 97% for the model, on a smaller cell. The paper's qualifier that this is topology, not measured transport, is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently.

### F-04: Lower tortuosity

**Claim (verbatim).** "The model network has approximately 16% lower tortuosity than the random-cation network, indicating more direct paths through its 0-TM channels." (Results, p. 9; Conclusion, p. 10)

**Internal evidence.** No definition, algorithm, figure or table for tortuosity appears in the text or supplement. The paper says the effect of arrangement cannot be separated from that of population.

**Literature.** None.

**Alternatives.** Different path definitions give different values.

**Standard practice.** Define the measure and give values with scatter (P-13). The code repository cited on p. 10 was not used in this review.

**Strongest reading.** Nothing can be checked from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; Methods, pp. 10-11
- **Would settle it:** Definition, both values with standard deviations, and the script.
- **Summary:** Tortuosity is never defined, computed in Methods or shown, and has no uncertainty.

### F-05: Direct experimental evidence on 0-TM

**Claim (verbatim).** "providing direct experimental evidence that short-range order can favour, rather than necessarily suppress, locally favourable lithium-migration environments." (Introduction, p. 3)

**Internal evidence.** Tetrahedron (four-body) statistics are not measured: they come from Monte Carlo configurations of Eq. 1 (p. 4), whose parameters were chosen by eye.

**Literature.** Liu et al. link a positive first-neighbour correlation to higher Li4 [C-001]; The abstract of Ouyang et al., also cited, says Li-F interaction changes cation short-range order and can help or hinder transport [C-005].

**Alternatives.** A four-body tendency could change Li4 at the same pair correlations.

**Standard practice.** Word as model-based inference (P-12).

**Strongest reading.** Experimental evidence for like-cation first neighbours, which pair models translate into more 0-TM sites.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 4; C-001
- **Would settle it:** A probe of four-site environments (for example 6Li NMR) or a fit that includes a tetrahedron term.
- **Summary:** The experiment gives the pair-correlation signs; the 0-TM population is computed from an assumed pair model.

### F-06: Agreement with Liu et al.

**Check.** Liu et al. (read as arXiv:2508.08112v1) find Li4 above random for first-neighbour interactions favouring like pairs, largest where second neighbours favour mixing [C-001]. The support is at the level of a model (F-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work predicts this regime raises Li4.

### F-07: A route to constrain atomistic models

**Claim (verbatim).** "These results establish electron 3D-ΔPDF as a route to constrain atomistic models incorporating both chemical order and local relaxation" (Abstract, p. 1)

**Internal evidence.** Signs, dipole directions and ring shapes restrict the model, and the powder PDF responds favourably.

**Literature.** Schmidt et al. had shown electron 3D-ΔPDF for local order [C-007].

**Alternatives.** None for 'a route'.

**Standard practice.** Quantitative refinement against the maps would strengthen it (P-8).

**Strongest reading.** A qualitative constraint on atomistic models.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2; C-007
- **Summary:** The data constrain signs and displacement directions, demonstrably.

## Group F summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
