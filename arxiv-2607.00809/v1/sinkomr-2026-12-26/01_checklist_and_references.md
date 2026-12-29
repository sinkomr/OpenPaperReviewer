# Checklist and references

## Part A: checklist

Techniques: XRD, AFM, transport, TEM/EDS, XPS, resonator loss measurement. Ad hoc items written for resonator loss, EDS and XPS.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available and is the location given? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Eqs. 1, D1 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables I, IV |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–9 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 7, 11 |
| P-7 | Is there a control for each effect? | C-CONTROLS | Sec. II.E |
| P-8 | Blinding or pre-fixed analysis? | C-CONTROLS | fits |
| P-9 | Are ordinary alternatives tested? | C-CONTROLS | Sec. III |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | Sec. III |
| P-11 | More than one line of evidence? | C-EVIDENCE | headline claims |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Any value beyond established limits? | C-EVIDENCE | Fig. 1, Table I |
| P-14 | Every processing step described? | C-PROCESSING | Figs. 6–8 |
| P-15 | Raw data shown for headline results? | C-PROCESSING | Fig. 7 inset |
| P-16 | Robust to fit choices? | C-PROCESSING | Table IV |
| P-17 | Number of independent samples stated? | C-STATISTICS | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | Fig. 8 |
| P-19 | Exclusions and choices disclosed? | C-STATISTICS | Fig. 8 |
| P-20 | Is the scatter plausible? | C-STATISTICS | Figs. 7, 11 |
| P-21 | Uncertainty on each quantity? | C-UNCERTAINTY | all values |
| P-22 | Uncertainty propagated, including chip-to-chip spread? | C-UNCERTAINTY | p. 26 |
| P-23 | Calibration described? | C-UNCERTAINTY | ⟨nph⟩, EDS, XPS |
| P-24 | Are loss channels separated (power sweep, participation, package limit)? | ad hoc; benchmark McRae et al. 2020 [C-011] | Sec. II.E |
| P-25 | Is the TLS part constrained well enough to report FδTLS? | ad hoc; benchmark [C-011] | Table IV |
| P-26 | Is light-element EDS shown above background and specimen oxidation? | ad hoc; unverified judgement | Fig. 5 |
| P-27 | Does surface XPS reflect the state at measurement, and only the surface? | ad hoc; unverified judgement | Fig. 6 |

No core-card item was dropped.

## Part B: reference triage

Record checks by scripts/verify_citations.py (DOIs supplied by the reviewer) and OpenAlex/Crossref. None of the checked records carries a retraction.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [27] Urade 2024 | source of comparison numbers; resonator design | p. 9, 15, 18 | matches | high |
| [22] Torres-Castanedo 2024 | hydride mechanism | p. 19 | matches | medium |
| [23] Sung 2026 | hydride mechanism | p. 19 | matches (doi:10.1103/mgnw-kjps) | medium |
| [29] Lozano 2025 | hydride mechanism | p. 19 | matches | medium |
| [66] Bharadwaja 2009 | VOx hopping transport | p. 18, 20 | matches (doi:10.1063/1.3139864) | medium |
| [67] Singh 2025 | VO2 transport | p. 18 | matches; no abstract reached | low |
| [68], [69] | H diffusion in V | p. 19 | match | low |
| [70]–[72] | metallic V hydrides | p. 19 | [71], [72] match; [70] thesis not checked | medium |
| [26] Crowley 2023 | loss model | p. 16 | matches | medium |
| [46], [47] | bulk/epitaxial V Tc | p. 7 | match | low |
| [58], [59], [60] | XPS constraints | p. 12, 23 | [58] matches; others not checked | low |

Added in Phase 7: [35] (C-012), opened because a Major finding concerns it.

Background, records matching or not checked, low priority: [1]–[21], [24], [25], [28], [30]–[34], [36]–[45], [48]–[57], [61]–[65].

Citation-form points: [62] duplicates [32]; [65] duplicates [9]. No placeholder citations. No uncited work is named.
