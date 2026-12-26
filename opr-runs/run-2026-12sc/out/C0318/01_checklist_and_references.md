# Checklist and reference triage

## Part A: Checklist

Techniques: cryogenic noise-temperature calibration (Y-factor plus SNR improvement); parametric amplification in phase-preserving and phase-sensitive modes. Ad hoc items were written for both.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the noise values available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Eqs. 11–12 |
| P-3 | Does each headline value have an uncertainty with a stated origin? | C-UNCERTAINTY | 351, 94, 17, 200 mK |
| P-4 | Is the calibration uncertainty carried into derived values? | C-UNCERTAINTY | ±1 dB |
| P-5 | Is the calibration described? | C-UNCERTAINTY | p. 5 |
| P-6 | Is there a reference state where the effect is absent? | C-CONTROLS | JPA off |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | noise analysis |
| P-8 | Are alternatives to the headline reading tested? | C-CONTROLS | PS values |
| P-9 | Is every processing step described? | C-PROCESSING | ΔSNR, T_N |
| P-10 | Are unprocessed data shown? | C-PROCESSING | noise spectra |
| P-11 | Is evidence in proportion to values beyond usual limits? | C-EVIDENCE | 94 mK |
| P-12 | Is there a second independent method? | C-EVIDENCE | noise values |
| P-13 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, conclusion |
| P-14 | Are values and definitions the same everywhere? | C-CONSISTENCY | T_S,TWPA, T_Q |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 11–12, photons |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–3, Table 1 |
| P-17 | Are repetitions and independent units stated? | C-STATISTICS | noise values |
| P-18 | Does scatter fit the measurement? | C-STATISTICS | Figs. 2–3 |
| P-19 | Is the noise temperature referred to a stated source convention (value of source vacuum in PS mode)? Benchmark: Malnou et al., arXiv:2312.14900 [C-006] | ad hoc | pp. 5–8 |
| P-20 | Does a broadband-source calibration account for the idler input? Benchmark: C-006 | ad hoc | Y-factor |
| P-21 | Is added noise compared with the loss-model prediction and quantum limit? Benchmark: Clerk et al. [C-001] | ad hoc | Eqs. 6, 10 |
| P-22 | Are literature values compared in one unit and convention? Benchmarks: C-003, C-005 | ad hoc | p. 9 |

The separate-measurements card item (duplicate panels) was checked under P-16; no core card was dropped.

## Part B: Reference triage

All 34 references with a DOI or arXiv identifier were looked up with `verify_citations.py`: all match; no correction or retraction was reported. Ref. 35 ("To be submitted") cannot be looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 4 | theoretical basis (quantum limit) | pp. 1–2 | matches | medium |
| 7 | basis of method (Eq. 12); half-photon limit | pp. 2, 6 | matches | high |
| 8 | basis of the noise approach; comparison | pp. 2, 5, 9 | matches | high |
| 11 | comparison; SQL | pp. 3, 9 | matches | medium |
| 13 | PS adds no vacuum noise | p. 4 | matches | medium |
| 27 | 6 dB PS gain | p. 7 | matches | medium |
| 28 | comparison | p. 9 | matches | medium |
| 35 | sole support for a TWPA remark | p. 10 | not checked | low |

Background, low priority, records match: 1, 2, 3, 5, 6, 9, 10, 12, 14–26, 29–34.

Incomplete citations: Ref. 35 is unpublished ("To be submitted").

Uncited work: none that the review can name with a specific reason.
