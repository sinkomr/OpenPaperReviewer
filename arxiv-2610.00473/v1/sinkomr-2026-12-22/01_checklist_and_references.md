# 01 Checklist and reference triage

## Part A: Checklist

Techniques: Josephson (AC-effect) spectroscopy; kinetic-inductance plasmonic cavities and circuit modelling; gate-tuned graphene plasmon spectroscopy; extraction of plasmon lifetime and light-matter coupling. Ad hoc items are written for Josephson spectroscopy, lifetime extraction and strong coupling.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree across abstract, text, figures and captions? | C-CONSISTENCY | Fig. 2-4 |
| P-3 | Can derived numbers and formulas be recomputed? | C-CONSISTENCY | p.3, p.5 |
| P-4 | Do the figures show what the text says? | C-CONSISTENCY | Fig. 2-4 |
| P-5 | Is there a comparison in which each effect should be absent? | C-CONTROLS | crossing, lifetime |
| P-6 | Are ordinary alternatives for each headline interpretation tested? | C-CONTROLS | crossing, lifetime |
| P-7 | Is the evidence proportionate to the claim; do concluding statements match results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are benchmarks against prior best values stated and accounted for? | C-EVIDENCE | lifetime, frequency resolution |
| P-9 | Is each processing step (I-V to Re Zin, fits) described and the unprocessed data shown? | C-PROCESSING | Fig. 2-4 |
| P-10 | Is the number of devices stated? | C-STATISTICS | three structures |
| P-11 | Do quoted values (vp, Lk, ε, τ) carry uncertainties, carried through the model? | C-UNCERTAINTY | p.3-6 |
| P-12 | Is the spectrometer's linewidth/resolution measured, and the Re Zin extraction's validity (small I0 Re Zin, calibration) shown? | ad hoc (Hofheinz 2011; Griesmar 2021) | p.2, Fig. 2 |
| P-13 | Is a plasmon lifetime obtained from a fitted linewidth with an uncertainty, separated from radiative, coupling and inhomogeneous broadening? | ad hoc (Graef 2018) | p.5-6 |
| P-14 | For strong coupling: are two branches resolved, and g compared with the linewidths of both modes? | ad hoc (Frisk Kockum 2019 review) | Fig. 4 |

No core card was dropped. Randomization/blinding (part of C-CONTROLS) does not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Barcons Ruiz 2023 | comparison: basis of the 30-40× lifetime statement | p.4, p.5 | matches (Crossref) | none found | high |
| [47] Lundeberg 2017 | comparison for lifetime; nonlocal method | p.4, p.5 | matches | none found | high |
| [49] Ni 2018 | benchmark for longest lifetimes | p.4, p.5 | matches (publisher page) | none found | high |
| [28] Kipp 2025 | benchmark lifetime; self-cavity background | p.1, 4, 5 | matches | none found | high |
| [30] Hofheinz 2011 | method basis (inelastic Cooper pair tunnelling) | p.2 | matches | none found | medium |
| [32] Griesmar 2021 | method basis (Josephson spectrometer) | p.1-2 | matches (arXiv 2106.02632) | none found | medium |
| [43] Potts 2026 | high-KI NbN | p.3 | matches the arXiv record opened | none found | medium |

Other references: background, low priority. Those checked in Crossref ([31], [33], [42], [45]) match; [31] has a publisher erratum (10.1038/nature12934) and nothing in the review leans on it. Records of [31], [33], [42], [43] and [45] are entries C-010 to C-014 (record only). The rest were not checked (rate limit on the lookup service, or no identifier).

Incomplete citations: [29] (Chen et al.) has no venue or identifier. No "[ref]" placeholders seen.

Uncited work a reader would expect:
- J. C. Swihart, J. Appl. Phys. 32, 461 (1961): slow mode in a superconducting parallel-plate line.
- H. Graef et al., J. Phys. Mater. 1, 01LT02 (2018): resonant graphene plasmons at about 40 GHz at cryogenic temperature.
