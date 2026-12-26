# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 (blinding or randomization; not meaningful for this physical measurement). Techniques in the headline: thickness series of IcRN; Fraunhofer (Airy) patterns; IcRN(T); CPP ARN analysis. Ad hoc items were written for the first four. Benchmarks: Birge and Satchell review (C-003), Ambegaokar and Halperin (C-040), Ouassou et al. (C-006).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, with identifier? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | III, SM |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | III, SM |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | all figures |
| P-7 | Is there a control for each main result? | C-CONTROLS 1 | junction series |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | IV |
| P-9 | Is evidence in proportion to the claims? | C-EVIDENCE 1, 3 | abstract, V |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | III |
| P-11 | Do values exceed established limits? | C-EVIDENCE 4 | ξ, 2AR |
| P-12 | Are processing steps described and robust to choices (fit range)? | C-PROCESSING 1, 3 | Eqs. 4-6 |
| P-13 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | I-V, patterns |
| P-14 | Are number of samples and unit of replication stated? | C-STATISTICS 1 | Fig. 3, 4 |
| P-15 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | III |
| P-16 | Are exclusions and analysis choices disclosed? | C-STATISTICS 3 | fit ranges |
| P-17 | Does the scatter fit the stated uncertainty? | C-STATISTICS 4 | Figs. 3, 4 |
| P-18 | Are uncertainties stated, propagated and calibrations described? | C-UNCERTAINTY 1-3 | ξ, ρ, 2AR, thickness, area |
| P-19 | Are junctions in the short-junction limit (width below about 4 λJ) where the decay and Airy analysis are applied? Benchmark: C-003. | ad hoc (thickness series, Fraunhofer) | III |
| P-20 | Is the flux response (first node) consistent with the nominal junction size and barrier magnetization? Benchmark: C-003. | ad hoc (Fraunhofer) | Fig. 2 |
| P-21 | Is the smallest detectable Ic set against thermal fluctuations at the measurement temperature? Benchmark: C-040. | ad hoc (thickness series) | 4.5 nm |
| P-22 | Is the normal-state resistance budget (normal spacers plus interfaces) consistent with known Nb-based junctions? Benchmark: C-003, C-026. | ad hoc (CPP ARN) | Eq. 5 |
| P-23 | Is the T-dependence sampled and analysed so that a 0-π cusp would be seen? Benchmark: C-006. | ad hoc (IcRN(T)) | Fig. 4 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` (DOIs supplied by this review, then checked against the reference text) and Crossref searches.

| Ref | Role and where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [3] Birge and Satchell 2024 | theoretical basis, fit forms, ξF ranges (III, IV, SM) | matches | none | high |
| [6] Ouassou et al. 2023 | theoretical basis of the 0-π predictions (I, III, IV) | matches | none | high |
| [9] Bell et al. 2003 | comparison value (Table I) | matches | none | high |
| [10] Weides et al. 2009 | comparison value; parity statement | matches | none | high |
| [11] Klaes et al. 2023 | comparison value | matches (doi:10.1109/TASC.2023.3257769) | none found | high |
| [17] Reichlova et al. 2024 | magnetic phase, T_N | matches | none | high |
| [25] Sprungmann; [26] Satchell 2021; [27] Loving | ξ comparison; mean-free-path argument | matches | none | medium |
| [5] Andersen et al. 2006 | parity theory | matches | none | medium |
| [24] Sapkota et al. 2026 (APL); SM [1] | offset-field origin; self-field model | matches (doi:10.1063/5.0317028; arXiv:2611.13157) | none found | medium |
| [31] dataset | data | DOI resolves to the Texas Data Repository; not in the registries the script queries | none | medium |

Background, low priority: [1], [2], [4], [7], [8], [12], [13], [14], [15], [16], [18], [19], [20], [21], [22], [23], [28], [29], [30], SM [2]-[4]. [8] (Fukaya et al.) carries a publisher correction (Crossref, 16 January 2026); it is one of several background citations for orientation dependence and no claim leans on it. [21] is a placeholder. [12] and [22] were not checked (no identifier looked up).

Incomplete citations: [21] "[URL will be inserted by publisher]".

Relevant work not cited: none that a finding depends on. Ambegaokar and Halperin (1969) on thermal smearing of the dc Josephson effect bears on the 4.5 nm detection limit (C-040).
