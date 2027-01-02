# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplement available and do they match the figures? | C-AVAILABILITY | Data availability |
| P-2 | Are derived quantities (ρT, σT, Hs, γ, θP) given with uncertainties? | C-UNCERTAINTY | Figs. 2-6 |
| P-3 | Are there controls or nulls that separate the proposed mechanisms (field angle, second sample, non-magnetic analogue)? | C-CONTROLS | Sec. VI |
| P-4 | Are symmetrization, background subtraction and decomposition described and robust to the choices made? | C-PROCESSING | Sec. VI, S4 |
| P-5 | Is the evidence in proportion to each mechanism claimed? | C-EVIDENCE | Abstract, Sec. VII |
| P-6 | Do values and trends agree between text, figures, tables and supplement? | C-CONSISTENCY | whole paper |
| P-7 | Are sample numbers and reproducibility stated; are fitted trends supported by enough points? | C-STATISTICS | Sec. II, Fig. 5a |
| P-8 | Hall decomposition: is ρxy antisymmetrized, is the ordinary term (single band, field-independent R0) justified, and is ρT tested against alternative AHE scalings? Benchmark: Nagaosa et al. [C-001] | ad hoc: Hall-effect analysis | Sec. VI |
| P-9 | AHE scaling: is the conductivity regime identified correctly and the exponent fitted with its sign? Benchmark: [C-001] | ad hoc: Hall-effect analysis | Fig. 5a |
| P-10 | Chiral-anomaly inference: is negative MR specific to H ∥ E (angle dependence, current jetting, spin-disorder scattering excluded)? Benchmark: unverified judgement | ad hoc: magnetotransport | Sec. V |
| P-11 | Topological Hall from chirality: is the field dependence derived, is the spin texture observed or independently constrained? Benchmark: the calculation of Ref. [18] [C-004] | ad hoc: magnetometry and Hall | Sec. VI |

Techniques with ad hoc items: Hall-effect decomposition and AHE scaling, longitudinal magnetoresistance, spin-chirality modelling. Heat capacity and magnetometry are covered by the core cards. No core card was dropped.

## Part B: Reference triage

Records with an identifier were checked with `verify_citations.py` (the identifiers were supplied by this review; the paper gives none except for [10] and [36]).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Nagaosa RMP | basis of decomposition and scaling | Sec. VI | matches | none found | high |
| [14] Su | Dirac/Weyl mechanism, comparison values | Intro, III, V, VI | matches | none found | high |
| [15] Xu | EuCd2As2 comparison | Intro, VI | matches | none found | medium |
| [17] Yi | EuZn2As2 comparison | Intro, VI | matches | correction (publisher, 2023-09-18, on Crossref; content not opened) | medium |
| [18] Singh | basis of the chirality mechanism | Intro, VI | matches | none found | high |
| [21] Ma | fluctuation-induced Weyl states, ARPES | VI | matches | none found | high |
| [22] Soh | Dirac-point mechanism, θP, MR comparison | III, V, VI | matches | none found | high |
| [24] Nakamura | thin-film humps | Intro, VI | matches | none found | high |
| [35] Singh | sign of Weyl-point AHE | VI | matches (doi:10.1103/6yv6-kf97) | none found | medium |
| [36] Zenodo | raw data | Data availability | record opened at Zenodo | none found | high |
| [33] Suzuki | GdPtBi scaling comparison | VI | matches | none found | medium |

Background, low priority: [1], [2], [4]-[13], [16], [19], [20], [23], [25]-[32], [34], [37], [38]. Of these, [7], [11], [16], [23], [29], [34] match by identifier; the rest were not checked (no identifier given). No mismatch or notice was found among those checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: none named.
