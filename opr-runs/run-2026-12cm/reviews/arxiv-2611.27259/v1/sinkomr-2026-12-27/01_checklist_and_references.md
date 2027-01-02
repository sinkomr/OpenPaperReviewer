# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: temperature-dependent uniaxial tensile testing (ad hoc items written), small-angle X-ray scattering (ad hoc items written), effective-medium analysis (ad hoc item written). EDS mapping is only reported by citation; no items.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do derived quantities carry propagated uncertainties (slopes, intercepts, ζphase, ξ)? | C-UNCERTAINTY | Figs. 2-6 |
| P-3 | Is calibration or the reference used stated for load, temperature, q? | C-UNCERTAINTY | methods |
| P-4 | Is there a control for effects of processing (solvent, grafted chains, cure state)? | C-CONTROLS | Figs. 1-5 |
| P-5 | Are ordinary alternatives for each headline interpretation tested? | C-CONTROLS | Figs. 2, 4, 6 |
| P-6 | Are processing steps (linear fits, power-law subtraction, peak picking) described and robust? | C-PROCESSING | Figs. 2, 4 |
| P-7 | Does the evidence match the size of each claim? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do values agree between figures, text and equations; can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-9 | Is the unit of replication and number of specimens clear; is scatter consistent with error bars? | C-STATISTICS | Figs. 1-3 |
| P-10 | Is E(T) shown to be reversible (heating and cooling, or fully post-cured specimens) before dE/dT is read as equilibrium thermoelasticity? Benchmark: Sylgard 184 modulus depends on cure temperature [C-001]. | ad hoc | Figs. 2, 5 |
| P-11 | Is the matrix's own filler content taken into account when "pure PDMS" is used as the unfilled reference [C-002]? | ad hoc | Figs. 1-6 |
| P-12 | Is the scattering feature attributed to the network separated from particle form and structure factors (particle-only reference, fit model)? Unverified judgement (no benchmark source opened). | ad hoc | Fig. 4 |
| P-13 | Is the q*-to-length convention stated and applied consistently? Unverified judgement (logic check). | ad hoc | Fig. 4d |
| P-14 | Is the interphase volume fraction defined so that ζphase is a density? Unverified judgement (logic check). | ad hoc | Fig. 6 |

No core card dropped (no image-duplication concern beyond P-8).

## Part B: Reference triage

The list gives no DOIs. Records were found by a Crossref bibliographic query and checked with `verify_citations.py`: 48 of 52 match; the four "mismatch" results are year or matched-record differences ([9] year 2005/2004 online; [17] year; [43] Crossref returned a chapter of the book; [47] Crossref returned a book review of the textbook), none of which indicates a wrong citation.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Huang 2017 | sole source of dphase ≈ 80-100 nm | p. 5 | matches | none | high |
| [40] Majhi 2026 | sole support for homogeneous dispersion; sample protocol | p. 2 | matches | none | high |
| [47] Rubinstein & Colby | theory basis (affine modulus, Cn, mesh size) | pp. 4, 5 | textbook; Crossref hit is a review of it | none | high |
| [48] McKenna 2018 | basis for T-independent enthalpy term | p. 3 | matches | none | high |
| [37] Murphy 2020 | matrix material | p. 2 | matches | none | medium |
| [46] Wolf & Allen 1975 | rubber thermoelasticity | p. 2 | matches | none | medium |
| [19], [52] | interparticle-separation relation | p. 5 | matches | none | medium |
| [38], [39] | grafting procedure | p. 2 | matches | none | medium |
| [44], [45] | prior modulus increase | p. 2 | matches | none | medium |
| [50], [51] | chain constants; mass-fractal scattering | p. 4 | matches / book | none | medium |

Background, low priority (all found): [1]-[11], [13]-[18], [20]-[36], [41]-[43], [49]. Notice: [25] has a published correction (doi:10.1038/nature17673); it is cited as background only.

Incomplete or placeholder citations: none found.

Relevant work not cited: none named; no literature search for omissions was made.
