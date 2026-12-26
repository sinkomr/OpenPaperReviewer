# Phase 1: Checklist and reference triage

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Are measured and fitted values given with uncertainties and calibration (α, Teff, g, η)? | C-UNCERTAINTY | Figs. 2, 4; p.7 |
| P-3 | Do controls and nulls isolate the claimed effect? | C-CONTROLS | Fig. 2(g,h), S4, S5 |
| P-4 | Is processing (B⊥ maximum selection, resonance fits, curve rescaling) stated and harmless? | C-PROCESSING | SI III, VIII |
| P-5 | Is the evidence in proportion to "first", "definitive", "excellent agreement"? | C-EVIDENCE | abstract, summary |
| P-6 | Are numbers consistent between text, figures, captions and SI? | C-CONSISTENCY | whole paper |
| P-7 | Are sample size and replication adequate (three resonators, one wafer)? | C-STATISTICS | Figs. 2, 4, S6 |
| P-8 | Are vortices excluded: field compensation, wire width, dependence on cooling? | ad hoc (in-plane field microwave resonators; benchmark: Fuchs et al., PRX 12, 041020) | SI III |
| P-9 | Is the 2DEG contribution separated from the Al parent (angle and field dependence, Al-only reference)? | ad hoc (hybrid-resonator superfluid density; benchmark: Phan et al., PRL 128, 107701) | Fig. 2, S4 |
| P-10 | Is non-magnetic disorder in the 2DEG included when comparing superfluid density with theory? | ad hoc (benchmark: Babkin et al., SciPost Phys. 16, 115) | Fig. 4 |
| P-11 | Can the fit discriminate between mechanisms (distinct predictions, parameter count)? | ad hoc (same benchmark as P-9) | Fig. 4 |

Techniques listed: lumped-element microwave resonators (P-8, P-9), BdG stiffness modelling and fitting (P-10, P-11), nanofabrication and MBE growth (no ad hoc item). No user items. No core card dropped.

## B. Reference triage

Record check: identifiers taken from the PDF's links, looked up with `verify_citations.py` on 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Yuan, Fu 2018 | theoretical basis | p.1, p.3 | matches | none found | high |
| [28] Phan et al. 2022 | prior work; comparison | p.1–2 | matches | none found | high |
| [29] Babkin et al. 2024 | sole support for disorder explanation | p.7 | matches | none found | high |
| [37] Chauhan et al. 2022 | source of m and n | p.6 | matches | none found | high |
| [16] Baumgartner et al. 2021 | source of material parameters | p.6, SI | matches | none found | high |
| [23] Baumgartner et al. 2022 | source of SOC strength | p.1, p.6, SI | matches | none found | high |
| [30] Fuchs et al. 2022 | support for vortex caveat | p.2 | matches | none found | medium |
| [39] Ramshaw, Kivelson 2025 | cited for momentum relaxation | p.7 | matches the identifier; the title on record is "Emergence of Fermi-liquid and BCS physics in overdoped cuprates" | none found | medium |

Background, low priority (records matching unless named): [1], [3], [4], [6], [8]–[13], [15], [17]–[21], [24]–[27], [31], [32], [35], [40]–[43], [45], [46], [48]–[54], [56], [58], [59]. Named:

- [7] book chapter: identifier not found in the registry.
- [14]: the linked identifier 10.1038/s41467-020-20835-0 is not registered; a title search returns 10.1038/s41467-020-20690-3.
- [22]: the listed authors (Mayer et al.) do not match the record for this title and identifier (first author Fornieri).
- [25]: the record carries a correction (doi:10.1126/sciadv.adk3281); background only.
- [47]: listed as "M. Nadeem, L. Fu, and X. Wang"; the record has Nadeem, Fuhrer, Wang.
- [57]: the linked identifier 10.1007/BF00681607 belongs to another article; the title resolves to 10.1007/BF00618215.
- [5], [33], [34], [36], [38], [44], [55]: no identifier or a note; not checked.

Incomplete citations: the source of Δ0 = 0.08 meV ("a separate experiment") has no reference.

Relevant work not cited: none named.
