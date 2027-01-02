# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: solid-state HHG spectroscopy with thickness series; two-colour THz-assisted HHG; MBE topological-insulator films; SBE simulation.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY 1 | Data statement |
| P-2 | Code or analysis detail enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, text, SI |
| P-4 | Quoted numbers recomputable? | C-CONSISTENCY 2 | Figs. 3–5 |
| P-5 | Figures show what text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3, 5, 6, S3 |
| P-7 | Control where effect should be absent? | C-CONTROLS 1 | Figs. 3, 5, 6 |
| P-8 | Alternatives tested by measurement? | C-CONTROLS 3 | headline interpretations |
| P-9 | Evidence proportional; independent lines? | C-EVIDENCE 1, 2 | headline claims |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Processing steps described and robust? | C-PROCESSING 1–3 | yields, integration, normalization |
| P-12 | Number of films and spots stated? | C-STATISTICS 1, 3 | Fig. 4 |
| P-13 | Scatter consistent with stated noise? | C-STATISTICS 4 | Figs. 4, 5 |
| P-14 | Uncertainty and calibration stated (thickness, fields, transmission)? | C-UNCERTAINTY 1–3 | Figs. 4, 5 |
| P-15 | Is the gap or topology of films near 6 QL verified? | ad hoc; benchmark Y. Zhang et al., Nat. Phys. 6, 584 (2010), doi:10.1038/nphys1689 [C-001] | 6 nm film |
| P-16 | Are twin domains quantified, since they cancel even-order responses? | ad hoc; benchmark J. Stensberg et al., arXiv:2301.05271 [C-006] | even harmonics |
| P-17 | Is a topologically trivial surface control measured before attributing to TSS? | ad hoc; benchmark J. Stensberg et al. [C-006] | B-06, C-05, D-05 |
| P-18 | Are interface and band-bending fields considered as sources of even orders? | ad hoc; benchmark for thickness-dependent DC-field contributions: Y. D. Glinka et al., arXiv:1504.05621 [C-005] | thickness series |

C-CONTROLS 2 (blinding, randomization) dropped: not meaningful for these optical measurements.

## Part B: Reference triage

Record checks by DOI or arXiv lookup (verify_citations.py) where an identifier was found.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 44 (Zhang 2010) | basis for 6 nm choice | p. 6 | matches | erratum doi:10.1038/nphys1779 | high |
| 46 (Wang 2012) | support for bulk–surface scattering | p. 7, SI §1 | matches | none found | high |
| 45 (Kim 2011) | support for bulk–surface scattering | p. 7 | matches | none found | high |
| 47 (Wang Z. 2017) | carrier-doping suppression of HHG | p. 7 | matches | none found | medium |
| 13 (Bai 2021) | source of even/odd ratio | p. 3 | matches | none found | medium |
| 15 (Heide 2022) | source of even/odd ratio; comparison | p. 3, SI | matches | none found | medium |
| 14 (Schmid 2021) | below-gap TSS selectivity | p. 3 | matches | none found | medium |
| 39 (Parks 2023) | formalism; ZnO statement | pp. 8, 12 | matches | none found | medium |
| 28 (Humlíček 2014) | absorption lengths | p. 3 | not checked (title as printed repeats "Bi2Te3") | — | medium |
| 29 (Zhang W. 2010) | TSS penetration depth | p. 3 | not checked | — | low |
| 27 (Neufeld 2023) | doubt on topological signatures | p. 3 | mismatch: year printed 2019, record 2023 [C-009] | none found | low |

Background, low priority, not checked (no identifier in the reference list): main refs 1–12, 16–26, 30–38, 40–43, 48–58 and SI refs not listed above.

- Placeholder or missing citations: none found.
- Record slips: ref 27 year; ref 28 title reads "Bi2Te3 and Bi2Te3".
- Relevant work not cited: Glinka et al., thickness-dependent SHG of Bi2Se3 films, arXiv:1504.05621 [C-005]; Baykusheva et al., HHG of Bi2Se3 films and bulk, arXiv:2109.15291 [C-007] (the theory paper, ref 20, is cited); Jiang et al., Chin. Opt. Lett. 21, 043801 (2023), on distinguishing surface and bulk HHG in topological insulators [C-008, record only]; Stensberg et al., twin domains and TSS harmonic generation, arXiv:2301.05271 [C-006].
