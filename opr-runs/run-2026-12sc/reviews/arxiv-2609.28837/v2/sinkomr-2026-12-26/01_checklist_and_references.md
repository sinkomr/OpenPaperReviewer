# Checklist and reference triage

## Part A: Checklist

Techniques: scanning SQUID susceptometry; four-probe transport; Josephson-junction modelling with classical XY Monte Carlo. Ad hoc items written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY 1 | Zenodo |
| P-2 | Is the code available? | C-AVAILABILITY 2 | Zenodo |
| P-3 | Is uncertainty stated on headline quantities? | C-UNCERTAINTY 1 | α, T0, ρs0 |
| P-4 | Are systematics carried into derived quantities? | C-UNCERTAINTY 2 | Fig. 3c fit |
| P-5 | Is the ρs calibration described? | C-UNCERTAINTY 3 | SI |
| P-6 | Is there a null comparison for the magnetic signal and inhomogeneity? | C-CONTROLS 1 | maps |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | interpretation |
| P-8 | Is every processing step described? | C-PROCESSING 1 | background, thresholds |
| P-9 | Do results survive processing choices? | C-PROCESSING 3 | Tc,φ, T* |
| P-10 | Is evidence proportionate for tier-3 claims, with independent lines? | C-EVIDENCE 1, 2 | quantum fluctuations |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract |
| P-12 | Do values, samples and definitions agree across sections? | C-CONSISTENCY 1, 2 | all |
| P-13 | Are independent units stated? | C-STATISTICS 1 | arrays, gate points |
| P-14 | Are analysis choices and example selection disclosed? | C-STATISTICS 3 | figures |
| P-15 | Is the junction regime (short or long) established where the short-junction EJ(T) is used? | ad hoc (Dubos et al. 2001 [C-001]) | Eqs. 1–3 |
| P-16 | Are quantum phase fluctuations compared with EJ/EC expectations? | ad hoc (Fazio and van der Zant [C-002]) | p. 9 |
| P-17 | For anomalous-metal resistance, are heating and filtering addressed? | ad hoc (Léonard et al. [C-003]; Kapitulnik et al. [C-004]) | SI |
| P-18 | Is the magnetic response shown linear where it is interpreted? | ad hoc (unverified judgement) | Figs. 11, 12 |
| P-19 | Is substrate-related (growth or lithography) inhomogeneity considered for InAs on InP? | ad hoc (Lei et al. 2026 [C-005]) | Fig. 5 |

Dropped: C-CONTROLS 2 (blinding), C-STATISTICS 2 (no significance tests), C-PROCESSING 2 is covered by P-1. C-EVIDENCE 4 (values beyond limits): no value exceeds a known limit. C-CONSISTENCY 4 (duplicated data) is covered by P-12.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [21] Han 2014 | support for Tc collapse | intro, abstract sense | matches | high |
| [23] Bøttcher 2018 | support for Tc collapse; comparison | intro, p. 10 | matches | high |
| [24] Bøttcher 2024 | support for Tc collapse | intro | matches preprint (arXiv record year 2022) | high |
| [25] Kapitulnik 2019 | anomalous metal | intro | matches | medium |
| [29] Léonard 2026 | competing heating explanation | intro, S10 | no identifier in the list; found as arXiv:2409.09835 | high |
| [35] Emery–Kivelson | phase fluctuations | p. 2 | matches | medium |
| [43] Lobb 1983 | array transition theory | p. 4 | matches | low |
| [45] Zhang 2023 | second subband, induced gap | pp. 5, 15 | matches | high |
| [55] Kjaergaard 2017 | induced-gap model | p. 7 | matches | medium |
| [58] Sasmal 2025 | comparison | p. 10 | no identifier; found as arXiv:2505.12536 | low |
| [76] Fazio–van der Zant | charging energy; theory | p. 16 | matches preprint | medium |
| [80] Zenodo | data and code | p. 23 | opened | high |
| [30] Feigel'man–Larkin | alternative theory | intro | matches | medium |

All other references with a DOI were looked up with `verify_citations.py` (records match; [71] and [80] were not resolved by that lookup because of a line-broken DOI and a DataCite DOI, and both were confirmed separately). One notice: [22] (Chen et al. 2018) carries a published correction, doi:10.1038/s41467-018-06960-1; it is background only. References without DOI were not checked unless listed above.

Incomplete citations: [74] has no arXiv identifier; [29] and [58] give no identifier.

Relevant work not cited: Dubos et al., Phys. Rev. B 63, 064502 (2001), the temperature dependence of the critical current across short and long diffusive junctions; a reader would expect it where a single junction-length limit is used to exclude other explanations.
