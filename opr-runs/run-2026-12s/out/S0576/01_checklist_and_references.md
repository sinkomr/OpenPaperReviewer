# Phase 1: Checklist and references

## Part A: Checklist

Techniques: 13C NMR spectroscopy (angle, temperature), Knight-shift/K–χ analysis, 13C 1/T1, SQUID susceptibility. Ad hoc items written for the first three; SQUID is covered by them.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values carry uncertainties, propagated? | C-UNCERTAINTY | Table I, A, χ, Δ |
| P-3 | Are calibrations and references described? | C-UNCERTAINTY | shift reference, angle, SQUID |
| P-4 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS | Secs. III–IV |
| P-5 | Are processing steps described and robust? | C-PROCESSING | spectral fits, recovery fits |
| P-6 | Is evidence proportional and conclusions matched to results? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Are values and labels consistent; can numbers be recomputed? | C-CONSISTENCY | all |
| P-8 | Is the number of samples stated? | C-STATISTICS | Sec. II A |
| P-9 | Is the NMR resolution converted to a bound on charge or internal field? | ad hoc; benchmark: Hirata et al. 2011 [C-002] | Sec. III A |
| P-10 | Are hyperfine constants fixed with a spin susceptibility free of core and orbital terms, with stated normalisation? | ad hoc; benchmark: Hirata et al. 2011 [C-002]; Fujiyama et al. 2022 [C-001] | Sec. III C |
| P-11 | Are site dependences of hyperfine and chemical-shift tensors determined, not assumed? | ad hoc; benchmark: Hirata et al. 2011 [C-002] | Sec. III C, D |
| P-12 | Is the relaxation-curve model and gap fit range justified against other laws? | ad hoc; benchmark: Fujiyama et al. 2022 [C-001] | Sec. III E |

No core card was dropped. Blinding and randomisation do not apply.

## Part B: Reference triage

Record check used `verify_citations.py` or a registry query; entries marked "not checked" had no identifier looked up.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Hirata 2016 | comparison (ET susceptibility, Dirac interpretation) | Secs. I, III D, IV B | matches | none found | high |
| [6] Tajima 2006 | source of ET coupling constants; background | Secs. I, III C | matches | none found | high |
| [28] Hirata 2011 | source of chemical-shift relations, quartet analysis | Secs. II B, III A | matches | none found | high |
| [25] Kitou 2021 | one of several supports (symmetry) | Secs. II A, IV A | matches | none found | high |
| [30] Hiraki 2011 | one of several supports (symmetry) | Sec. IV A | matches | none found | high |
| [31] Priya 2025 | one of several supports (symmetry) | Sec. IV A | matches (DOI 10.1103/vksv-5b9b) | none found | high |
| [23] Konoike 2022 | prior magnetic evidence | Sec. I | matches; article number should be 043703 | none found | high |
| [19] Tsumuraya–Suzumura 2021 | theoretical basis (Dirac bands, SOC gap) | Secs. I, IV B | matches | none found | medium |
| [36] Nomoto 2023 | topological proposal | Sec. IV D | matches | none found | medium |
| [22] Ohki 2022 | topological proposal | Secs. I, IV D | matches | none found | low |

Background, low priority: [1], [2], [4], [5], [7]–[18], [20], [21], [24], [26], [27], [29], [32]–[35], [37]; records other than those in the table not checked beyond [11] (article number is 113702, printed "18"), [13], [18], [21], which match.

Incomplete citations: [11], [18], [21], [22], [23], [30], [34], [35] carry wrong or placeholder page fields.

Relevant work not cited: Fujiyama et al., Phys. Rev. Lett. 128, 027201 (2022) [C-001], which reports SQUID susceptibility by field direction and 13C 1/T1 on the same compound.
