# Phase 1: Checklist and reference triage

Techniques that matter: swap-spectroscopy TLS detection; automated image-based detection; between-group treatment comparison. Ad hoc items were written for all three. All seven core cards apply; none of their items was dropped.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the code available or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. III, Table I |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract to conclusions |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eqs. 9, 19, A9-A15, footnote 1 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3-11 |
| P-6 | Do separate panels show different data and agree where they should? | C-CONSISTENCY 4 | Figs. 4, 10, 11 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | treatment comparison |
| P-8 | Randomisation, blinding or an analysis fixed in advance? | C-CONTROLS 2 | group assignment |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | headline interpretations |
| P-10 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | loss and mechanism |
| P-11 | Independent lines of evidence? | C-EVIDENCE 2 | 1D vs 2D |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | loss and T1 values |
| P-14 | Every processing step described? | C-PROCESSING 1 | Sec. III |
| P-15 | Unprocessed data shown or available? | C-PROCESSING 2 | Figs. 6-8 |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | Table I |
| P-17 | Sample size and unit of replication? | C-STATISTICS 1 | peaks vs qubits vs chips |
| P-18 | Effect sizes with intervals? | C-STATISTICS 2 | counts, loss |
| P-19 | Analysis choices and exclusions disclosed? | C-STATISTICS 3 | A >= sigma cut, outlier |
| P-20 | Scatter consistent with the noise? | C-STATISTICS 4 | Fig. 2, Fig. 6 |
| P-21 | Uncertainty stated? | C-UNCERTAINTY 1 | 6.9, 3.1 kHz, r |
| P-22 | Uncertainty carried through? | C-UNCERTAINTY 2 | fits to I |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | frequency axis, readout |
| P-24 | Is the fit model (single exponential, weak-coupling Lorentzian) valid for the fitted features? | ad hoc; benchmark [C-004] | Secs. III A, D |
| P-25 | Is detection validated against known or injected defects? | ad hoc; unverified judgement | Sec. III |
| P-26 | Do conclusions survive other detection thresholds? | ad hoc; benchmark [C-001] | Table I |
| P-27 | Is density given per bandwidth above a stated coupling? | ad hoc; benchmark [C-001] | Fig. 3 |
| P-28 | Is the treatment compared on the same devices, or at least the same wafer? | ad hoc; benchmark [C-003] | Secs. IV, App. F |

## Part B: Reference triage

Record check by `verify_citations.py` on the entries with identifiers; no correction or retraction notice was reported.

| Ref | Role and where | Record | Priority |
|---|---|---|---|
| [12] Colao Zanuz 2025 | conservation of density (I, V); 1D reduction | matches | high |
| [22] Pappas 2024 | introduces ABAA (I, V, F) | matches | high |
| [23] Wang 2024 | ABAA frequency tuning (I) | matches | high |
| [29] Lisenfeld 2019 | basis of 1D-DRF (III A) | matches | high |
| [26] Müller, Shnirman, Makhlin 2009 | theory basis of Lorentzian (III D) | matches | medium |
| [14] Béjanin 2021 | SWAP sequence; example of 1D reduction (I, III) | matches | medium |
| [15], [16] | ML on spectroscopy (I) | match | low (read) |
| [24] Tyner and Balatsky 2025 | ABAA mechanism (V) | matches | medium |
| [21] McRae 2020 | inherent density of states (V) | **mismatch**: cited as Appl. Phys. Lett. 117, 190501; matching work is Rev. Sci. Instrum. (doi:10.1063/5.0017378) | medium |
| [20] Otsu 1979 | cited for projecting the activity mask (III B); it is a histogram threshold-selection method by title | matches | low (not opened) |
| [4] Müller, Cole, Lisenfeld 2019 | background on TLS | matches | low (opened) |
| [11] Klimov 2018 | 1D T1 spectroscopy | matches | low (opened) |

Background, low priority, record matches: [1], [2], [3], [5], [6], [7], [8], [9], [10], [13], [19], [28], [30], [31]. Not checked (no DOI or arXiv identifier given): [17] thesis, [18], [25] "in press", [27] book, [32] repository.

Incomplete citations: [25] "Nature Materials (2025), in press" with no title; no matching record was found by a title-less Crossref query.

Relevant uncited work: none named. The paper cites [22] but not its report of TLS spectroscopy on treated devices.
