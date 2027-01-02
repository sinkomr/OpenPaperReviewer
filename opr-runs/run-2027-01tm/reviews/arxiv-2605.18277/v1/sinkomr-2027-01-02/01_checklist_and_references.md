# Phase 1: checklist and references

## Part A: checklist

Techniques: harmonic lock-in nonreciprocal transport (ad hoc items written); DC/AC Hall and resistivity (core items only); first-principles calculations (all in the supplement; no items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or a repository given? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY | Figs. 2-4, text |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | γ, ΔV2ω |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 2, 3; S10 |
| P-5 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | p. 5-8 |
| P-6 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Do independent lines support each headline? | C-EVIDENCE | whole |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-9 | Do quoted values exceed or trail established values, and is that stated correctly? | C-EVIDENCE | p. 6 |
| P-10 | Are processing steps (symmetrisation, γ extraction, contour interpolation) described? | C-PROCESSING | Figs. 3f, 4 |
| P-11 | Is the number of devices and their agreement shown? | C-STATISTICS | p. 4, 6 |
| P-12 | Are uncertainties stated and carried through? | C-UNCERTAINTY | γ, T_FL |
| P-13 | Is a thermoelectric second harmonic from Joule heating excluded (heating estimate, current scaling, contacts)? Benchmark: Terashima et al., arXiv:2502.08928 [C-014] | ad hoc | p. 6 |
| P-14 | Is the second harmonic in the expected lock-in phase? Benchmark: Wang et al., PRL 128, 176602 [C-009] | ad hoc | p. 4-5 |
| P-15 | Is γ normalised by cross-section before comparing materials? Benchmark: Wang et al. [C-009], Choe et al. [C-006] | ad hoc | p. 6 |
| P-16 | Does V2ω scale as I² over the currents used, and reverse on swapping probes? Benchmark: Choe et al. [C-006] | ad hoc | Figs. 2i, 2g, 4a |
| P-17 | Is the Joule temperature rise estimated? Benchmark: Yokouchi et al. [C-010] | ad hoc | p. 6 |

No core card dropped.

## Part B: reference triage

Record check: Crossref lookup by DOI (`verify_citations.py`).

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 1 | synthesis, structure, Tc | p. 2, 4 | matches | none | high |
| 9 | Nernst data, FL-SM phases, Figs. 4a,c | p. 2, 6 | matches | none | high |
| 11 | charge order 21-46 K | p. 2 | matches | none | medium |
| 14 | eMChA in centrosymmetric CsV3Sb5; monotonic T dependence | p. 3, 7 | matches | none | medium |
| 16 | monotonic T dependence | p. 7 | matches | none | medium |
| 21 | rectification; T dependence | p. 3 | not checked by DOI; opened at nature.com | none seen | high (bears on novelty claim) |
| 22 | eMChA in chiral conductors | p. 3 | matches | none | medium |
| 23 | γ of chiral organic conductor | p. 6 | matches | none | high |
| 29 | polar-like system ZrTe5 | p. 5, 7 | matches | none | medium |
| 34 | polar LAO/STO | p. 5 | matches | none | high (bears on comparison) |
| 35 | γ of "Bi helix" | p. 6 | record exists (PRL 89, 133005); it is an optics paper | none | high |
| 41 | Fermi-surface reconstruction | p. 4, 8 | matches | none | high |
| 52 | γ of Si FET | p. 6 | matches | none | medium |
| 53 | Berry-phase Nernst theory | p. 7 | matches | none | high |

Other references checked, records match unless named: 3, 4, 12, 13, 17, 32, 33, 36, 38, 40, 51 background, low. Ref. 39 carries a correction (doi:10.1073/pnas.2502291122; its text could not be opened). The rest (2, 5-8, 10, 15, 18-20, 24-28, 30, 31, 37, 42-50) are background, low, not checked (no DOI or arXiv identifier printed).

Incomplete citations: refs. 2, 8 and 26 lack page or article numbers. No placeholder in the text.

Relevant uncited work: Terashima et al., arXiv:2502.08928 [C-014], on apparent nonreciprocity from Joule heating and thermoelectricity, which a reader would expect beside the extrinsic-origin discussion.
