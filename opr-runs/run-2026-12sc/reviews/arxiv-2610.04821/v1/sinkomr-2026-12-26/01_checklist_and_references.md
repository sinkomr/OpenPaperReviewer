# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: thin-film junction fabrication; resonator spectroscopy and two-tone spectroscopy with Hamiltonian fitting; time-domain T1/T2 measurement; resonator loss analysis. Ad hoc items are written for spectroscopy fitting and time-domain coherence.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Tables 1, 2; Figs. 4, 5 |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | A, g, χ |
| P-5 | Is there a control in which an effect should be absent? | C-CONTROLS | material and design comparisons |
| P-6 | Are alternative explanations tested by measurement? | C-CONTROLS | why T1 is long; what limits T2 |
| P-7 | Are processing and fitting steps described? | C-PROCESSING | fits |
| P-8 | Do features survive other fit windows and choices? | C-PROCESSING | T1 fits |
| P-9 | Is evidence in proportion, with conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are values and samples consistent across the paper, and numbers recomputable? | C-CONSISTENCY | whole paper |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–5 |
| P-12 | Is the number of independent samples stated? | C-STATISTICS | one device |
| P-13 | Are exclusions of data disclosed, and does the scatter fit the measurement? | C-STATISTICS | Fig. 4b |
| P-14 | Is T1 shown to be exponential, or the model adapted if not? Benchmark: quasiparticle fluctuations give a fast initial decay and then a slower one in flux qubits [C-010]. | ad hoc | Fig. 4a |
| P-15 | Is T1 characterised over repeated runs, since it fluctuates in time? Benchmark: [C-011]. | ad hoc | Fig. 4b |
| P-16 | Is the source of dephasing tested (photon shot noise, flux noise)? Benchmark: [C-006]. | ad hoc | Fig. 5 |
| P-17 | Are lifetime comparisons made at comparable frequency, or as quality factors? Benchmark: quality factor as used to compare devices in [C-005]. | ad hoc | p.8 |
| P-18 | Do fitted parameters reproduce the spectra and derived quantities from the stated Hamiltonian? (judgement; no external benchmark) | ad hoc | Tables 1, 2 |

No core card was dropped. Items of the cards on image manipulation and blinding do not bear on this paper.

## Part B: Reference triage

Record checks by DOI or arXiv identifier (identifiers supplied by the review; the reference list mostly gives none).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] Kim 2021 | comparison for footprint, T1, Qi | pp.2, 5, 8 | matches | high |
| [11] Chang 2022 | comparison: Al flux qubit T1, junction size | p.8 | matches | high |
| [12] Bylander 2011 | comparison: Al flux qubit T1 | p.8 | matches | high |
| [22] Kamenov 2023 | sole support: NbTiN gap below NbN | p.5 | matches | medium |
| [4] Mamin 2021 | number: MET T1 > 200 µs | p.1 | matches | medium |
| [8] Yan 2016 | number: 55 µs | p.2 | matches | medium |
| [9] Abdurakhimov 2019 | number: 90 µs | p.2 | matches | medium |
| [20] Kim 2024 | support: NbN C-shunt T1 > 10 µs | p.2 | matches | medium |
| [24] Tominaga 2025 | benchmark: resonator loss | p.6 | matches | medium |
| [13] Uchida 2024 | theoretical basis of the design | p.2 | not checked: the identifier tried was not found in the registry, and a web search did not surface the record | high |

Background, low priority: [1], [2], [3], [5], [6], [7], [14], [15], [16], [18], [19], [23] match. [17] matches (doi:10.35848/1882-0786/abbfde). [21] not checked (no identifier tried). No notices were reported by the lookups.

Incomplete or placeholder citations: none in the text. Several entries lack page or article numbers ([3], [4], [11], [13], [20], [23], [24]).

Uncited work a reader would expect: none required.
