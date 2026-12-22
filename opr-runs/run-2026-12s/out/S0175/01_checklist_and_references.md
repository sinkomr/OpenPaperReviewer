# Phase 1: Checklist and reference triage

## Part A: Checklist
| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code for the main results available with identifiers? | C-AVAILABILITY | Data/code statements |
| P-2 | Do quantities carry uncertainties and calibration (thermometry, correlation lengths, ΔH, PL)? | C-UNCERTAINTY | Figs. 1g, 2, 3f, 4 |
| P-3 | Is there a control for each rate-dependent effect (repeat cycles, order of runs, same temperature)? | C-CONTROLS | Fig. 4 |
| P-4 | Are ordinary alternatives (thermal lag, baseline, drift, degradation, beam dose, T offset) tested? | C-CONTROLS | Fig. 4 |
| P-5 | Are processing steps described (DSC baseline, PL integration and normalisation, symmetrisation)? | C-PROCESSING | Methods |
| P-6 | Is evidence proportionate for the tier-3 claims? | C-EVIDENCE | D-01, E-01 |
| P-7 | Are headline claims supported by independent methods? | C-EVIDENCE | all |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | Conclusions |
| P-9 | Same samples, rates, temperatures and values everywhere? | C-CONSISTENCY | all |
| P-10 | Do derived numbers recompute from figures (ΔH, ratios, Voc)? | C-CONSISTENCY | Fig. 4 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-12 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 4a |
| P-13 | Are numbers of independent crystals and runs stated? | C-STATISTICS | all |
| P-14 | DSC: are rate-dependent Tpeak and ΔH corrected for thermal lag, with heating and cooling and rate-wise temperature calibration? | ad hoc (DSC) [unverified judgement] | Fig. 4c,f,h |
| P-15 | DSC: are signals at different rates compared after normalising by rate, with sensitivity shown adequate at the slowest rate? | ad hoc (DSC) [unverified judgement] | Fig. 4c |
| P-16 | XDS: is "dynamic" shown by energy resolution rather than energy-integrated intensity? | ad hoc (diffuse scattering) [Weadock] | Figs. 1–3 |
| P-17 | XDS: are space-group or tilt assignments shown by the allowed and forbidden superstructure reflections? | ad hoc (diffraction) [unverified judgement] | Fig. 4b |
| P-18 | PL: is PLQY measured absolutely or is intensity shown to be proportional to it (same spot, fixed collection, reversibility)? | ad hoc (PL) [unverified judgement] | Fig. 4g |

No core card was dropped. Ad hoc items were written for DSC, diffuse scattering/diffraction and PL; none for MD.

## Part B: Reference triage
Record check with `verify_citations.py` and Crossref where an identifier was available.

| Ref | Role | Cited for | Record | Priority |
|---|---|---|---|---|
| [4] Almora | source of numbers | percent of detailed-balance limit | matches (abstract) | medium |
| [13] Weadock | basis of nanodomain interpretation | dynamic pancakes | matches | high |
| [14] Dubajic 2025 | basis; previous link to PLQY/Urbach | nanodomains, shapes | matches | high |
| [18] Laurita | framing of off-centering debate | cubic-phase off-centering | matches | medium |
| [19] Kopecký | analogue | SrTiO3 flower scattering | matches (DOI 10.1107/S0021889812011867) | medium |
| [29] Shahrokhi | comparison | prior phase coexistence | matches (abstract) | medium |
| [30] Bari | sole support | MAPbBr1.5Cl1.5 cubic to 50 K | matches (abstract) | high |
| [37] Liang | FAPbI3 MD and quench | thermal-history FAPbI3 | matches | high |
| [38] Dutta | support | kinetic trapping in FAPbI3 | matches | medium |
| [39] Fransson | support | a0a0a+ metastability | matches | medium |
| [42] Zia | source of numbers | chloride device limit | matches (abstract) | medium |
| [48] Holzhey | source of numbers | IEC rates | matches (not opened) | low |
| [49] Yilmaz | source of numbers | space cycling range and count | matches | high |
| [21], [26], [27] | support | incommensurate, CsPbI3 MD, CsPbBr3 rods | match | low |

Other references ([1]–[3], [5]–[12], [15]–[17], [20], [22]–[25], [28], [31]–[36], [40], [41], [43]–[47], [50]–[79]) are background or method tools and were not checked individually.

- **Incomplete or placeholder citations:** none in the reference list; the data DOI and code link are placeholders. [24] and [25] are a preprint and journal version of the same work.
- **Relevant work not cited:** Whitfield et al., Sci. Rep. 6, 35685 (2016), neutron study of the MAPbI3 cubic–tetragonal transition, near tricritical, cubic above ~329 K.
