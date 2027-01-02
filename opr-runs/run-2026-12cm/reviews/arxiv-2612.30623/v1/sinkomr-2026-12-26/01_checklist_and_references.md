# Phase 1: Checklist and references

## Part A: Checklist

Techniques that matter to the headline: XRD and SAED phase identification, APT/TEM decomposition analysis, nanoindentation, DFT vacancy-formation and migration energies. Ad hoc items were written for each.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Are energies and structures or scripts given in enough detail to recompute? | C-AVAILABILITY | DFT |
| P-3 | Does each headline quantity carry a defined uncertainty? | C-UNCERTAINTY | Ea, Ef, E, H |
| P-4 | Are uncertainties propagated and calibrations described? | C-UNCERTAINTY | ERDA, indentation, lattice parameter |
| P-5 | Is there a comparison isolating oxygen from other process differences? | C-CONTROLS | deposition |
| P-6 | Is each ordinary alternative to the interpretation tested? | C-CONTROLS | mechanism |
| P-7 | Are processing steps (peak fitting, isosurfaces, indentation analysis) described? | C-PROCESSING | XRD, APT, Fig. 6 |
| P-8 | Does the headline survive the choice of averaging (which sites, which environment)? | C-PROCESSING | Ea |
| P-9 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | predictor claim |
| P-10 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-11 | Are samples, values and figures consistent everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Can quoted numbers be recomputed from the figures and table? | C-CONSISTENCY | Table 1, Fig. 5, 6 |
| P-13 | Are replicate numbers stated? | C-STATISTICS | films, APT tips, indents |
| P-14 | Are differences judged against their uncertainties? | C-STATISTICS | E, H |
| P-15 | Is the hexagonal-phase onset checked with a method sensitive at the nanometre scale at each temperature near the limit? Benchmark: Hans et al. 2022 [C-001] | ad hoc (XRD/SAED) | stability limits |
| P-16 | Do APT/EDX composition claims state sampled volume and tip count? Benchmark: unverified judgement | ad hoc (APT/TEM) | Fig. 3, 4 |
| P-17 | Are the indentation errors, indent count and depth-to-thickness ratio given? Benchmark: Oliver and Pharr 2004, unverified judgement [C-015] | ad hoc (indentation) | Fig. 6 |
| P-18 | Were NEB saddle points converged (climbing image or convergence test)? Benchmark: Henkelman et al. 2000 [C-013] | ad hoc (DFT) | Eb |
| P-19 | Are supercell defect energies tied to stated chemical potentials, with size effects considered? Benchmark: Freysoldt et al. 2014 [C-014] | ad hoc (DFT) | Ef |

No core card was dropped.

## Part B: References

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [24] Hans 2022 | comparison for onset temperatures, hardness interpretation | intro, XRD, mechanics | matches | high |
| [28] Holzapfel 2021 | theoretical basis of O-mobility mechanism; method | intro, DFT, mechanism | matches | high |
| [30] Kümmerl 2026 | prior O effect (Cr,Al) | intro | matches | medium |
| [44] Perdew 2008 | basis of DFT functional | methods | matches | medium |
| [53] Shaha 2013 | metal vacancies from O | composition, DFT | matches | high |
| [25] Schoof 2023 | comparison for E, H | intro, mechanics | matches | medium |
| [21] Greczynski 2017 | comparison for E; stress explanation | mechanics, XRD | matches | medium |
| [19] Zhu 2013 | comparison for H | intro, mechanics | matches | medium |
| [55] Paier 2006 | supports DFT-experiment deviation | XRD | matches; correction doi:10.1063/1.2403866 on record | medium |
| [50] Nayak 2021 | justifies single-image NEB | DFT | matches | medium |
| [22] Rueß 2020 | Poisson ratio, E literature | intro, methods | matches | medium |
| [26] Karimi Aghda 2021 | ion-energy independence of E | intro | matches | low |

Background, low priority, records checked: [1]-[9], [12]-[14], [16]-[18], [20], [23], [27], [29], [31]-[34], [36]-[43], [45]-[49], [51], [52], [54]. [33] carries a correction (doi:10.1063/1.5030502). Records of [10], [11], [35] and [50] were not matched cleanly or not submitted by the automatic extraction of the reference list; [50] was checked separately through OpenAlex; [10], [11], [35], and [15] (no DOI) are background and not checked beyond that.

- Incomplete citations: none seen.
- Uncited work: none named.
