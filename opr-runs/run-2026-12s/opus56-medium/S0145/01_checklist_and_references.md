# Checklist and reference triage

## Part A: Checklist

Techniques: sputtering on bent polyimide, MOKE, SQUID magnetometry, EDXS, DFT+U, Landau model. Ad hoc items were written for magnetometry/magnetostriction, composition and DFT.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 4 and 5 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (Ku, λ, Ms) described well enough to repeat? | C-AVAILABILITY 2 | supplement S7, S8 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | MOKE and SQUID samples |
| P-4 | Can λ, σ, Ku and the total moments be recomputed? | C-CONSISTENCY 2 | Fig. 4, Table I |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, S8, S9 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2, S7 |
| P-7 | Is there a control, such as a stoichiometric film or an unbent companion? | C-CONTROLS 1 | C-01, F-01 |
| P-8 | Randomization or blinding stated? | C-CONTROLS 2 | Ms series |
| P-9 | Are ordinary causes of an Ms change (thickness, area, growth on a curved mold) tested? | C-CONTROLS 3 | C-01 |
| P-10 | Is the evidence for the tier-3 claims strong enough? | C-EVIDENCE 1 | C-01, E-01, F-01 |
| P-11 | Is there a second, independent measurement of Ms(ε)? | C-EVIDENCE 2 | C-01 |
| P-12 | Do abstract and summary match the results? | C-EVIDENCE 3 | E-01, F-01, F-02 |
| P-13 | Is any value beyond an established limit? | C-EVIDENCE 4 | Ms with 52 at.% Al |
| P-14 | Are processing steps (substrate subtraction, normalization) described? | C-PROCESSING 1 | SQUID, MOKE |
| P-15 | Is raw data shown? | C-PROCESSING 2 | SQUID |
| P-16 | Are results robust to processing or model choices? | C-PROCESSING 3 | U values, Hs |
| P-17 | Number of independent films per point? | C-STATISTICS 1 | Fig. 4 |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 4 |
| P-19 | Were exclusions and choice of examples disclosed? | C-STATISTICS 3 | Figs. 2, S6 |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS 4 | Fig. 4 |
| P-21 | Uncertainty on λ, Ms, Ku? | C-UNCERTAINTY 1 | Fig. 4 |
| P-22 | Thickness and area carried into Ms? | C-UNCERTAINTY 2 | Fig. 4a |
| P-23 | Calibration of SQUID, thickness and field described? | C-UNCERTAINTY 3 | Fig. S8 |
| P-24 | Is λ taken from the in-plane anisotropy that bending induces, with stress from a stated modulus? | ad hoc; benchmark C-001 | C-04, C-06 |
| P-25 | Does Ms per transition-metal atom respect the Slater-Pauling maximum? | ad hoc; benchmark C-006 | A-03, C-01 |
| P-26 | Does the model cell have the ordering it is named for? | ad hoc; benchmark C-007 | D-01 |
| P-27 | Are competing magnetic solutions compared in energy near the claimed instability? | ad hoc; unverified judgement | D-05, D-08, E-06 |
| P-28 | Is the strain in the calculation comparable to the experiment? | ad hoc; unverified judgement | D-07 |

Core items dropped: none.

## Part B: Reference triage

Records were checked with `verify_citations.py` on 45 identifiers (from the source bundle's bibliography): 42 matched, 2 differed, 1 was not found.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] | support for the "conventional" Ms trend | pp. 1 | matches | none found | high |
| [25] | same | p. 1 | matches | none found | high |
| [26] | same | p. 1 | not checked by the script (malformed bibliography entry); title, journal, year confirmed on the published PDF | none found | high |
| [47] | benchmark for λ; modulus | p. 3; S2 | matches | none found | high |
| [48] | benchmark for λ | p. 3; S2 | matches | none found | high |
| [30] | stress formula, magnetoelastic energy | pp. 2, 3 | matches | none found | medium |
| [41] | magnetoelastic energy (textbook) | p. 3 | mismatch: record year 2008, cited 2011 without title | none found | low |
| [38]–[40] | choice of U | p. 2 | match | none found | medium |
| [45] | generic support; Ku formula in S7 | p. 3 | mismatch: the bibliography attaches the DOI of ref. [47]; the printed journal, volume and year were not separately checked | not checked | low |

Background, low priority: [1]–[23], [28], [29], [31]–[37], [42]–[44], [46]. All with an identifier match except [9] (identifier not found in the registry); [11] was not checked (no DOI in the entry parsed).

**Incomplete or placeholder citations.** Ref. [27], "Supplemental material,", has no content or link, and the PDF has no supplement.

**Relevant work not cited.** The definition of L2_1 and XA site occupation in Co2FeAl, arXiv:1906.06516 [C-007], bears directly on what the Al2CoFe cell should be called.
