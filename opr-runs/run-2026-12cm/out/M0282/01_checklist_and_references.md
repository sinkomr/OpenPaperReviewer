# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: C-CONTROLS 2 (blinding, randomization), which does not apply to this kind of optical measurement.

Techniques: pump-probe transient reflectivity; transient polarization rotation; Fresnel inversion of angle-resolved reflectivity; exponential kinetics fitting; lattice-heating estimate. Ad hoc items are written for the first four (as pump-probe optics of a ferroelectric).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | 0.56 ± 0.04, 610 ± 40 |
| P-3 | Is the polarimeter and reflectometer calibration described? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Is there a control where the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | Fig. 4, (001) crystal |
| P-5 | Is every processing step described and the result robust to it? | C-PROCESSING | Fig. 3d fit, Fig. 4 subtraction and fit |
| P-6 | Is the evidence proportionate to the tier-3 claims (near-zero P, phase transition), with independent lines? | C-EVIDENCE | Abstract, Results |
| P-7 | Do abstract and summary match the results, and do values agree between figures and text? | C-CONSISTENCY | Whole paper |
| P-8 | Are the numbers of crystals, spots and repeats stated, and is the scatter consistent with the error bar? | C-STATISTICS | Figs. 2b, 3d |
| P-9 | Are probe wavelength and fluence, repetition rate, spot sizes and fluence definition given? (benchmark: Hoang et al. methods [C-001]) | ad hoc | Methods |
| P-10 | Is the carrier contribution to the optical anisotropy separated from that of the order parameter by a measurement? (benchmark: Hoang et al., separate SHG and reflectivity [C-001]) | ad hoc | Figs. 2-3 |
| P-11 | Is the kinetic model stated, with time resolution and time zero? (benchmark: Hoang et al., multi-exponential convolved with the response [C-001]) | ad hoc | Fig. 4 |
| P-12 | Is heating-induced birefringence, including cumulative heating, assessed? (benchmark: Kwaaitaal et al., strong temperature dependence of BaTiO3 birefringence [C-009]) | ad hoc | p. 5 |
| P-13 | Is the measured polarization rotation checked against the static anisotropy of the same spot at the same wavelength? (unverified judgement) | ad hoc | Figs. 2b, 3b |

## Part B: Reference triage

Record check was run with `verify_citations.py` on DOIs. The paper prints no DOIs; they were assigned by this review from the printed journal references.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Lian 2019 | theory basis: PES, threshold, sub mJ/cm2 | pp. 1, 2, 5 | matches | none | high |
| [26] Hoang 2025 | PES mechanism; SHG probe fluence | pp. 1, 5 | matches | none | high |
| [10] Merz 1949 | Δn ∝ P2; Tc | pp. 1-4 | matches | none | high |
| [31] Kaminow 1967 | Δn ∝ P2 | p. 3 | matches | none | medium |
| [34] Sabbah 2002 | pump and probe depths | p. 3 | matches | none | high |
| [38] Lv 2025 | Tc and earlier results of the method | p. 5 | matches | none | medium |
| [33] Cardona 1965 | band gap, transition | p. 3 | matches | none | medium |
| [23] Paillard 2019 | PES modification | pp. 1, 5 | matches | none | medium |
| [39] Wang 2024 | strain-engineering comparison | p. 5 | matches | none | medium |
| [41] Kwaaitaal 2024 | photothermal pathway | p. 5 | matches | none | medium |
| [42] Wong 2026 | carrier screening | p. 5 | not found in the registry (PRB 114, 034309); preprint arXiv:2606.27494 by the same authors exists, identity with the cited article not confirmed | not checked | medium |
| [36] Wemple 1968 | spontaneous Kerr relation | p. 4 | matches | none | low (no open copy) |
| [37] Rubano 2013 | SHG probe fluence | p. 5 | matches | none | low |

Background, low priority, record matching: [1]-[9], [11]-[21], [24], [25], [27]-[30], [32], [35], [40], [43]. Notes: [15] carries a published correction (doi:10.1038/s41578-018-0028-5), background use only. [34] is a study of silicon by its title and abstract. [14] is a study of tin sulfide, [31] of LiNbO3 and LiTaO3.

Incomplete or placeholder citations: none seen. [42] could not be confirmed in Crossref.

Relevant work not cited: none named beyond what Phase 4 covers. Note that the cited [26] bears directly on the paper's novelty statement.
