# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: switching-current SQUID measurement of φ0; in-plane field with out-of-plane compensation; angle-resolved magnetotransport; tight-binding modelling. Ad hoc items were written for the first, second, third and fourth.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do φ0, slopes and θ carry uncertainties with their components? | C-UNCERTAINTY | Fig. 3 |
| P-3 | Is the B⊥ = 0 reference calibrated and its error carried into φ0, slope and θ? | C-UNCERTAINTY | S V |
| P-4 | Is there a control where the anomalous shift should vanish? | C-CONTROLS | Fig. 3 |
| P-5 | Are ordinary alternatives for the shift and its angle tested by measurement? | C-CONTROLS | Fig. 3 |
| P-6 | Are background subtraction, fits and data exclusion described and robust? | C-PROCESSING | S V.F, Fig. S12 |
| P-7 | Is the evidence for tier-3 claims strong enough and from independent lines? | C-EVIDENCE | abstract |
| P-8 | Does each conclusion match a result? | C-EVIDENCE | p. 5-6 |
| P-9 | Are samples, axes and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs., S VI |
| P-11 | How many devices and cool-downs carry each result; does scatter fit the stated accuracy? | C-STATISTICS | Fig. 3 |
| P-12 | Is the orbital (flux) contribution to φ0 separated from Zeeman, for example by lead size or gate? Benchmark C-001. | ad hoc | Fig. 3 |
| P-13 | Does the spin-momentum geometry used hold on every face of a wire that carries current? Benchmarks C-002, C-009. | ad hoc | p. 2, S I |
| P-14 | Is absolute φ0 referenced with microtesla control of B⊥? Benchmark C-003. | ad hoc | S V |
| P-15 | Are model parameters that set the size of φ0 (g, L, vF) tied to the measured device or to sources on the same system? Benchmark C-004. | ad hoc | Fig. 3e, S I |

No core card was dropped. The human-subject items inside C-CONTROLS (blinding, randomization) do not apply.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` on 28 references with identifiers. All matched; [19] differs in year only (the reference gives the arXiv number). Notices: [17] has an erratum (doi:10.1038/nphys3898); [33] has a correction (doi:10.1038/s41467-018-02964-z). Neither carries a number this review relies on.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [53] Reuther 2013 | source of the g-factor range used to explain a factor-45 gap | p. 5, p. 10 | matches | high |
| [24] Assouline 2019 | benchmark for a TI-based φ0 junction | p. 1 | matches | high |
| [20] Mayer 2020, [23] Reinhardt 2024 | benchmark for the two-orders comparison | p. 1, 3 | matches | high |
| [22] Haxell 2023 | listed among Rashba 2D φ0 junctions | p. 1 | matches | high |
| [44] Kang 2024 | basis for reading θ from the field angle | p. 2, 5 | matches | high |
| [51] Himmler 2023 | basis of the numerical model | p. 4, S I | matches | medium |
| [28] Fischer 2022 | surface states carry the supercurrent | p. 1 | matches | medium |
| [49] Sochnikov 2015 | skewed CPR implies high transmission | p. 3 | matches | low |
| [54] Ganichev, Golub 2014 | generic k-linear Hamiltonian | p. 5 | matches | low |

Background, low priority: [1]-[19], [21], [25]-[27], [29]-[43], [45]-[48], [50], [52], [55]-[70]. Those among them with a DOI that was looked up match; the rest were not checked. [48] is the Supplemental Material with a placeholder URL ("URL-will-be-inserted-bypublisher").

Incomplete citations: [48] only.

Relevant work not cited: the cylinder treatment of surface Dirac states, in which spin lies in the local tangent plane (C-002, C-009). A reader would expect it because the weak link is a closed wire surface.
