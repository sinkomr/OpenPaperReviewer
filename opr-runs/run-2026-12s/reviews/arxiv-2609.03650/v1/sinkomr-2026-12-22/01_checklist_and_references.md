# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is code or a full analysis description available? | C-AVAILABILITY 2 | Figs. 1-4 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | S1, γ, σ, T1, T2 |
| P-4 | Are uncertainties propagated into derived values? | C-UNCERTAINTY 2 | qubit estimates |
| P-5 | Is calibration (lever arm, gain, resonator) described? | C-UNCERTAINTY 3 | all spectra |
| P-6 | Is there a control where the effect should be absent (peak top, blockade)? | C-CONTROLS 1 | flank method |
| P-7 | Were selection and ordering protected from expectation? | C-CONTROLS 2 | sweeps |
| P-8 | Are ordinary alternatives tested (noise floor, drift, gate noise)? | C-CONTROLS 3 | tuning, intrinsic noise |
| P-9 | Are processing steps described? | C-PROCESSING 1 | PSDs, fits |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 1, 4 |
| P-11 | Do results survive other fit ranges and cut-offs? | C-PROCESSING 3 | S1, σµ |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1, 3 | abstract, conclusion |
| P-13 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-14 | Values beyond established limits, acknowledged? | C-EVIDENCE 4 | T1, T2* |
| P-15 | Same values and samples everywhere? | C-CONSISTENCY 1 | resonator, medians |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | T1, Tφ, T2*, σ |
| P-17 | Do figures show what the text says, with units? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 1, 3, 4 |
| P-19 | Is n stated with the unit of replication (spectra, dots, devices)? | C-STATISTICS 1 | all |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | "consistent", "no increase" |
| P-21 | Are exclusions and selections disclosed? | C-STATISTICS 3 | histogram, spectra |
| P-22 | Is scatter in keeping with the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-23 | Flank method: is current noise checked against the peak top and blockade, and the floor removed? | ad hoc (C-012) | S1, σµ |
| P-24 | Is the 1/f exponent known before extrapolating over many decades? | ad hoc (C-007) | T1, Tφ |
| P-25 | Is T1 computed from S(f) at the qubit frequency with a stated spectral convention? | ad hoc (C-001) | T1 |
| P-26 | Are coherence times compared at the same operating point and measurement protocol? | ad hoc (C-004) | T2* comparisons |

Techniques: transport flank-method noise spectroscopy, resonator-based noise spectroscopy, charge-qubit decoherence estimates. Ad hoc items were written for the first and third; none for the resonator method. No core card was dropped.

## Part B: Reference triage

Record check: a DOI or arXiv record was looked up for all 55 entries (the PDF embeds the identifiers). All records agree with the printed entries; the script's "year" flags arise because the printed list gives no years.

Notices: corrections are attached to the records of [10], [28], [35], [39] and [40]. No retraction or expression of concern was found. The corrections were not read; none of these references carries a number on which a finding rests except [10] (the 0.1-10 µeV/√Hz range) and [39] (screening).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [52] | high-frequency noise in BLG; bounds the estimate | p. 6 | high |
| [6] | tunnel coupling and measured BLG T2* | p. 6 | high |
| [22] | GaAs T2* comparison | p. 6 | high |
| [53] | GaAs T2* comparison | p. 6 | high |
| [10] | benchmark range | p. 3 | medium |
| [28], [36] | validity of 1/f over decades | p. 6 | medium |
| [25] | bias-induced noise; | p. 3 | medium |
| [39], [26] | screening | p. 3 | medium |
| [20] | flank method | p. 2 | medium |
| [23] | GaAs literature point | Fig. 2 | medium |
| [44], [47], [19] | device descriptions | pp. 2, 5 | medium (not opened) |

Background (low): [1-5], [7-9], [11-18], [21], [24], [27], [29-35], [37], [38], [40-43], [45], [46], [48-51], [54], [55]; records match.

Incomplete citations: none found in the text. Uncited work: none named.
