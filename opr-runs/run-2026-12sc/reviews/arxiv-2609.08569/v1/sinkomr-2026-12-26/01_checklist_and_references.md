# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: CMP planarisation (ad hoc items P-12, P-13), 4.2 K IV characterisation of tunnel junctions (P-14 to P-17), Fraunhofer analysis (P-18, P-19). Sputtering, etching and lithography have no ad hoc items. No core card was dropped; C-CONTROLS is applied as "comparison with a CMP-free process".

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | data statement |
| P-2 | Do headline quantities carry uncertainties that include correlations and corrections? | C-UNCERTAINTY | 4.1, 4.4 |
| P-3 | Are calibrations and constants (κ, gain, resistor) stated? | C-UNCERTAINTY | 3 |
| P-4 | Is there a CMP-free control made and measured alike? | C-CONTROLS | 4.2, 4.3 |
| P-5 | Are alternatives to "CMP does not degrade" tested? | C-CONTROLS | 4 |
| P-6 | Are fitting and area corrections described and robust? | C-PROCESSING | Figs. 12, 13, 17, 18 |
| P-7 | Does each conclusion match a shown result? | C-EVIDENCE | abstract, 5 |
| P-8 | Do any values exceed or fall short of established limits without comment? | C-EVIDENCE | Vgap, Vc |
| P-9 | Do numbers agree between text, figures and recomputation? | C-CONSISTENCY | whole paper |
| P-10 | Are sample numbers, unit and exclusion rules given? | C-STATISTICS | yield, histograms |
| P-11 | Do fitted summaries represent the whole distribution? | C-STATISTICS | Figs. 14, 15, 19, 20 |
| P-12 | Is WIWNU defined, computed on removed or remaining film, with edge exclusion stated? | ad hoc; benchmark [13] (not opened: unverified judgement) | 2.1 |
| P-13 | Is planarisation shown at the production recipe and on the step (not only radial thickness)? | ad hoc; unverified judgement | 2.1 |
| P-14 | Are Vgap, Rsg/RN, IcRN reported as usual and compared with the same group's baseline? | ad hoc; C-001 | 3, 4 |
| P-15 | Are RN area fits done with ρN and Δw fitted jointly, with correlated errors? | ad hoc; C-001 | 4.1 |
| P-16 | Is Ic determined independently of RN when IcRN is used as a quality test? | ad hoc; C-001 | 4.1 |
| P-17 | Is yield given as working/tested with a criterion? | ad hoc; C-001 | 2.1, 4 |
| P-18 | Does λ from the Fraunhofer period use the finite-thickness magnetic thickness? | ad hoc; C-003 | 4.3 |
| P-19 | Is the fitted current profile shown to be unique or constrained? | ad hoc; unverified judgement | 4.3 |

## Part B: Reference triage
All 25 references have a DOI match in Crossref with first author, year and title agreeing (scripts/verify_citations.py); no notices reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [10] Adam 2024 | baseline process, κ, Rsg/RN 44.3, profile comparison | 1, 3, 4 | matches | high |
| [23] Novotny 1975 | bulk Nb gap | 4.2 | matches | high |
| [24] Gubin 2005 | λ(thickness) | 4.3 | matches | medium |
| [14] Anders 2017 | support structures in CMP cross-type | 2.1 | matches | medium |
| [25] Hidaka 2021 | other CMP processes | 5 | matches | medium |
| [22] Yamamori 2008 | CMP pressure damage | 3 | matches | medium |
| [8] Kempf 2013 | trilayer reliability | 1 | matches | low |
| [13] Zhao 2013 | retainer-ring pressure | 2 | matches | low |
| [21] Tolpygo 2013, [20] Du 2007 | subgap leakage as quality measure | 3 | matches | low |

Background, low priority, records matching: [1]-[7], [9], [11], [12], [15]-[19].

Incomplete citations: none. Uncited work: the finite-thickness magnetic thickness formula, needed for λ; the form used here was checked in C-003.
