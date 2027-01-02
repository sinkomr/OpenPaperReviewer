# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: STM topography, STS (point spectra, line maps, dI/dV maps), Luttinger-liquid line-shape analysis, SPA-LEED, DFT. Ad hoc items were written for STS and the TLL analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties and calibrations given for energies, gaps and α? | C-UNCERTAINTY | Figs. 3-5 |
| P-3 | Is there a control in which each effect should be absent? | C-CONTROLS | Fig. 5 |
| P-4 | Are processing steps (normalization, shifting, averaging, fitting) described and robust? | C-PROCESSING | Figs. 3-5 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, Discussion |
| P-6 | Do values and labels agree across text, captions and figures? | C-CONSISTENCY | whole paper |
| P-7 | How many samples, islands and edges stand behind each result? | C-STATISTICS | Figs. 3-5 |
| P-8 | Is lock-in and thermal broadening applied to the model, and are features wider than it? Benchmark: C-004, C-005 | ad hoc (STS) | Fig. 5f |
| P-9 | Is the Luttinger-liquid reading tested by temperature and bias scaling, with the alternatives excluded? Benchmark: C-004, C-008 | ad hoc (TLL) | Fig. 5 |
| P-10 | Is the graphene inelastic gap separated from sample features? Benchmark: C-011 | ad hoc (STS) | Figs. 3-5 |
| P-11 | Where does E_F sit relative to the bulk bands, and what follows for edge-only conduction? Benchmark: C-006, C-007 | ad hoc (QSH) | Figs. 3, 5 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with verify_citations.py on the references given a DOI by this review.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [20] Reis 2017 | basis for edge states, comparison | pp. 1, 6, 7 | matches | high |
| [21] Stühler 2022 | support for TLL at both edge types | pp. 1, 3 | matches | medium |
| [22] Gehrig 2025 | weak coupling, protection | pp. 1, 4 | matches | high |
| [23] Tilgner 2025 | p-doping, weak coupling, Dirac point | pp. 3-5 | matches | high |
| [25] Stühler 2020 | TLL benchmark, α = 0.41 | pp. 1, 7 | matches | high |
| [41] Jia 2022 | screening argument and large α | p. 7 | matches | high |
| [50] Cai 2025 | large α elsewhere | p. 7 | matches (DOI 10.1063/5.0248239) | medium |
| [37] Zhang 2008 | inelastic gap | p. 4 | matches | medium |
| [38] Goler 2013 | Dirac point of EG/H/SiC | p. 4 | matches | medium |
| [40] Li 2016 | TLL-type suppression | p. 6 | matches | medium |
| [12] Liu 2011 | QSH "realized" in silicene | p. 1 | matches | low |
| [19] Lodge 2021 | edge conductance at elevated temperature | p. 1 | matches | low |

Background, low priority, records matching where checked: [8], [14], [31], [35], [36], [39]; [30] matches by title search (DOI 10.1088/1367-2630/ad7f7d). Not checked (no DOI looked up): [1]-[7], [9]-[11], [13], [15]-[18], [24], [26]-[29], [32]-[34], [42]-[49]. No notice was seen on any record checked.

Incomplete citations: [22] lacks a year; [29] lacks the journal name ("78, 157").

Relevant work not cited: none added. [22] (already cited) reports armchair-edge signal in graphene-capped bismuthene, which bears on novelty.
