# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Items are asked of the whole paper unless a location is given.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability |
| P-2 | Is the analysis (vortex counting, image processing) described or coded well enough to repeat? | C-AVAILABILITY 2 | Methods; Figs. 3-6 |
| P-3 | Do reported quantities (counts, temperatures, fields, margins) carry uncertainties? | C-UNCERTAINTY 1 | Figs. 3-8 |
| P-4 | Are uncertainties carried into derived limits (clearing range, windows)? | C-UNCERTAINTY 2 | pp. 8-11 |
| P-5 | Are thermometry, field and SQUID calibrations described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control in which clearing should not happen (no current, reversed order)? | C-CONTROLS 1 | Figs. 1, 3, 8 |
| P-7 | Were counting and run selection protected against expectation? | C-CONTROLS 2 | Figs. 3-8 |
| P-8 | Are ordinary alternatives (thermal redistribution, moved flux in other layers, run-to-run scatter) tested? | C-CONTROLS 3 | Figs. 7, 8 |
| P-9 | Is each processing step (background subtraction, colour scaling, counting, exclusion) described? | C-PROCESSING 1 | Figs. 3-7, S15-S16 |
| P-10 | Are unprocessed images shown for headline results? | C-PROCESSING 2 | Figs. S15-S16 |
| P-11 | Do conclusions survive the exclusion choices? | C-PROCESSING 3 | Figs. 4, S2 |
| P-12 | Is the evidence proportionate to "deterministic", "unsolvable before" and "scalable"? | C-EVIDENCE 1 | abstract, p. 4 |
| P-13 | Is each headline claim supported by more than one kind of measurement? | C-EVIDENCE 2 | Figs. 6-8 |
| P-14 | Does each concluding statement match a result, at the same scope? | C-EVIDENCE 3 | pp. 15-18 |
| P-15 | Does any value lie beyond an established limit (vortex number against B A / Phi0)? | C-EVIDENCE 4 | Figs. 3-6 |
| P-16 | Are samples, geometries, fields, temperatures and layer counts the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY 2 | pp. 6-7, 11 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4a/S2a, S-mosaics |
| P-20 | How many independent runs or devices stand behind each result? | C-STATISTICS 1 | Figs. 3-8 |
| P-21 | Are effect sizes given with their spread? | C-STATISTICS 2 | Figs. 3-8 |
| P-22 | Are choices of representative runs and excluded points disclosed? | C-STATISTICS 3 | Figs. 4, 8 |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3-6 |

Ad hoc items. Techniques used: scanning SQUID vortex imaging; current-pulse vortex transport with London-model calculation; SFQ circuit margin testing; thin-film fabrication. Items were written for the first three; none for fabrication, on which no headline turns.

| Item | Question | Source and benchmark | Where |
|---|---|---|---|
| P-24 | Does the counted vortex number match applied field times counted area over Phi0, apart from an offset? | ad hoc (imaging); flux quantization, and the field dependence of vortex density in Stan et al. [40] (C-002) | Figs. 3-6 |
| P-25 | Is the pulse temperature measured and consistent between data sets? | ad hoc (transport); unverified judgement | Figs. 4, 5, S3-S10 |
| P-26 | Is the pulse current enough, by the paper's own force estimate, to move vortices at the stated temperature? | ad hoc (transport); the paper's Fig. 2h and Fig. 5, pinning picture of Shapoval et al. [47] (C-009) | Figs. 7, 8 |
| P-27 | Are circuit margins measured over repeated cooldowns, with the spread shown, against a stable reference? | ad hoc (margins); Robertazzi et al. [12] (C-011), Narayana et al. [11] (C-010) | Figs. 8, S18, S19 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references with a DOI or arXiv identifier (DOIs not printed in the paper were found through Crossref). No registry notice was reported for any of them.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [33] Kapur et al., thermal-gradient defluxing | comparison with the closest competing method | p. 3 | matches | high |
| [32] Petrelli et al., Nb single-vortex manipulation | basis / prior own work | p. 3 | matches | high |
| [37] Semenov & Khapaev | basis of the Gibbs criterion | p. 7 | matches | high |
| [40] Stan et al. | basis of the Gibbs criterion | p. 7 | matches | high |
| [22] Polyakov et al. | sole support for the shielding-limit statement | p. 3 | matches | medium |
| [30] Keren et al. | comparison (single-vortex shuttling) | p. 3 | matches | medium |
| [44, 45] Thuneberg et al. | theoretical basis of the pinning potential | p. 10 | matches | medium |
| [47] Shapoval et al. | NbN pinning | p. 10 | matches | medium |
| [48] Yohannes et al. | fabrication process | p. 12 | matches | medium |
| [20] Jeffery et al. | vortices remaining between moats | p. 3 | matches | medium |
| [10-13] | flux trapping degrades circuits | pp. 2 | match | low |

Background, low priority, record matches: [14], [15], [18], [19], [21], [28], [38], [39], [46], [50], [54]. Record not found at Crossref: [34] (doi:10.25827/QTSC-KR91, a non-Crossref DOI prefix; the other registry was not reachable, so treat as not checked). Not checked (no identifier looked up): [1-9], [16], [17], [23-27], [29], [31], [35], [36], [41-43], [49], [51-53], [55-57].

Incomplete or placeholder citations: none found. The DOI of [15] and [50] is printed twice (formatting).

Relevant work not cited: none asserted as a finding. A web search surfaced a patent describing a higher-Tc flux-directing layer (US 12367412); it could not be opened and is not relied on.
