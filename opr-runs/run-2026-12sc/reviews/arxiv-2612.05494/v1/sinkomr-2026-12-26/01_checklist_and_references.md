# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (all seven apply; the protection-against-expectation item of C-CONTROLS is dropped as not informative for a materials transport study).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described enough to repeat? | C-AVAILABILITY | p. 5 |
| P-2 | Do headline values carry uncertainties that include model assumptions? | C-UNCERTAINTY | pp. 3-4 |
| P-3 | Are thermometry, field and geometry calibrations stated? | C-UNCERTAINTY | p. 3 |
| P-4 | Is there a control (V on SiO2 or a V-only film) isolating the overlayer? | C-CONTROLS | pp. 2-4 |
| P-5 | Is every processing step (shunt removal, fits) described and robust? | C-PROCESSING | pp. 3-4 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, p. 5 |
| P-7 | Are samples and values the same everywhere and do separate panels agree? | C-CONSISTENCY | Figs. 1-4 |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 4 |
| P-9 | How many devices per condition? | C-STATISTICS | p. 3 |

Techniques: TEM/EDS, XRD, four-probe transport R(T,H), I-V. Ad hoc items written for XRD, upper-critical-field analysis and critical current.

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-10 | Are all expected reflections, including those of the residual V, accounted for, and do V3Si positions fit one lattice constant? (ad hoc) | Zhang et al. [C-001]; V3Si a = 4.724 Å [C-006] | Fig. 2a |
| P-11 | Is Hc2(T) measured close enough to Tc to give the slope at Tc, and are paramagnetic effects assessed with the Maki parameter? (ad hoc) | WHH/Maki relations as given in [C-004]; [C-003] | Fig. 3c, Eq. 1 |
| P-12 | Is supercurrent in the metal overlayer accounted for in the cross-section used for J? (ad hoc) | Zhang et al. [C-001] | Fig. 4 |

## B. Reference triage

Record checks were run with `verify_citations.py` on the references for which an identifier was found by title search. No retraction or correction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Zhang 2021 | method basis; main comparison (thickness, Tc, Hc2, Jsw) | pp. 1-4 | matches | high |
| [8] Orlando 1979 | vF, λ, Pauli limit | p. 4 | matches (title compared by hand) | high |
| [24] Manzo-Perez 2025 | novelty and comparison | pp. 1-3 | matches | medium |
| [27] Nava 1986 | secondary phases not superconducting | p. 2 | matches (title by hand) | medium |
| [30] WHH 1966 | basis of Eq. (1) | p. 4 | matches (title by hand) | medium |
| [4], [5] | 17 K and 23.5 T benchmarks | pp. 1, 3, 4 | [4] matches, [5] matches | medium |
| [11], [12], [17] | solid-phase and MBE Tc benchmarks | p. 3 | match | medium |
| [36] Kogan 2020 | λ estimate | p. 4 | matches | medium |

Background, low priority: [1]-[3], [6], [9], [10], [13]-[16], [19]-[23], [25], [26], [29], [31]-[34] match; [7] not checked (no identifier confirmed); [28], [35] are books, not checked.

Incomplete or placeholder citations: none. [34] (a YBa2Cu3O7 study) is cited for the Ginzburg-Landau coherence-length formula; the formula is textbook. Uncited work: none that a claim depends on.
