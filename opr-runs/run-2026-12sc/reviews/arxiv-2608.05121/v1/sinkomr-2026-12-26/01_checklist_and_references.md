# Phase 1: Checklist and reference triage

## Part A: Checklist

Core items (all cards apply).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Figs. 7, 11, 12 |
| P-3 | Do samples and values agree everywhere? | C-CONSISTENCY | arrays, attenuators, cross-references |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY | Table 2, Fig. 7, yield |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 6, 9, 11, 12 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 8, 12 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | noise, passband, mapping |
| P-8 | Are alternatives tested by measurement? | C-CONTROLS | 1/f reduction, radial pattern, cutoff shift |
| P-9 | Every processing step described? | C-PROCESSING | FTS, beam map, peak finding |
| P-10 | Unprocessed data shown? | C-PROCESSING | VNA, spectra |
| P-11 | Robust to processing choices? | C-PROCESSING | yield, mapping cuts |
| P-12 | Evidence proportional to claim? | C-EVIDENCE | headline claims |
| P-13 | Conclusions matched to results? | C-EVIDENCE | abstract, Sec. 4 |
| P-14 | Values beyond established limits? | C-EVIDENCE | cutoffs, backshort, temperatures |
| P-15 | Number of independent samples stated? | C-STATISTICS | noise, passband, yield |
| P-16 | Selection rules disclosed? | C-STATISTICS | 30 detectors, cut resonators |
| P-17 | Scatter fits the measurement? | C-STATISTICS | Figs. 9, 12 |
| P-18 | Uncertainty stated and propagated? | C-UNCERTAINTY | cutoffs, temperatures, yields |
| P-19 | Calibration described? | C-UNCERTAINTY | thermometers, FTS frequency scale |

Ad hoc items. Techniques used: KID VNA yield and collision analysis, FTS passband measurement, near-field beam mapping, KID noise, cryogenic thermometry. Items written for the first three; none for noise and thermometry, which the core cards cover.

| Item | Question | Applies to | Benchmark |
|---|---|---|---|
| P-20 | Is the passband compared with the design edges, and is the feedhorn cutoff measured before and after plating? | Sec. 3.1.3 | C-001 (arXiv:2604.22075), design and measured cutoffs |
| P-21 | Is position reconstruction compared with the design geometry, with the scan step stated? | Sec. 3.1.2 | C-004 (arXiv:2510.06491), 280 GHz beam map shown against the expected geometry |
| P-22 | Is thermal stability turned into a detector-equivalent signal? | Sec. 3.1 | C-002 (arXiv:2509.25018) |

Dropped: none.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] CCAT science forecasts | sole support of forecast claims and of r ≥ 0.002 | Abstract, p. 2 | matches (preprint year 2021, published 2023) | none found | high |
| [24] silicon-platelet feedhorns | cutoff measurement, re-plating | pp. 8, 13, 14 | matches | none found | high |
| [11] Mod-Cam cryogenics | comparison for cooldown and stability; basis of "trivial" shifts | pp. 9, 10 | matches | none found | high |
| [14] metamaterial absorber | basis of absorption claim | p. 4 | matches (preprint year 2020) | none found | medium |
| [18] 280 GHz Al arrays | 0.5 Hz knee comparison, design heritage | p. 6 | matches by DOI | none found | medium |
| [10] 280 GHz readout | beam mapper and FTS heritage | pp. 10-13 | matches (arXiv title differs: "Design, Implementation, and Testing of a System to Read Out...") | none found | medium |

Background, low priority, record not checked (no DOI or arXiv identifier in the list): [2]-[9], [12], [13], [15]-[17], [19]-[23], [25]-[29]. [2] and [25] are manuscripts in preparation; [25] is the sole support for the statement that Prime-Cam cooling is sufficient.

Incomplete citations: [2] and [25] (in preparation). Cross-references: "Tab. 2.4" (p. 7).

Relevant work not cited: none that a reader needs. A later preprint on laser-micromachined feedhorns (arXiv:2608.12577, posted after this paper's submission date) is used by this review for the design band and plating history; it could not have been cited.
