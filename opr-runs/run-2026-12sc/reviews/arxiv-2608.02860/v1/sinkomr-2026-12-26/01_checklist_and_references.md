# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: tone-based noise spectroscopy of converters and IF chain; common-mode (PCA) removal; KID noise in frequency and dissipation bases. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code behind the results available? | C-AVAILABILITY 1–2 | whole paper |
| P-2 | Do numbers carry uncertainties and calibration? | C-UNCERTAINTY 1–3 | §4 |
| P-3 | Is there a control for each effect claimed? | C-CONTROLS 1 | §4 |
| P-4 | Are alternative explanations tested by measurement? | C-CONTROLS 3 | §4.3, §4.4 |
| P-5 | Is every processing step described? | C-PROCESSING 1 | §3.5.3, §4.2–4.4 |
| P-6 | Are raw data shown beside processed data? | C-PROCESSING 2 | Figs. 7–9 |
| P-7 | Do results survive other processing choices? | C-PROCESSING 3 | PCA order |
| P-8 | Is the evidence proportionate and matched to conclusions? | C-EVIDENCE 1–4 | abstract, §5 |
| P-9 | Are values consistent across text and figures? | C-CONSISTENCY 1, 3 | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | §2, §4 |
| P-11 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 7–9 |
| P-12 | Are replication and analysis choices stated? | C-STATISTICS 1, 3 | §4 |
| P-13 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs. 6–9 |
| P-14 | Is the noise PSD quadrature and normalisation defined? (benchmark: Sinclair et al. 2022, Eq. 11, doi:10.1117/12.2629722) | ad hoc | §4 |
| P-15 | Does detector noise exceed off-resonance noise by at least 3 dB? (benchmark: Sinclair et al. 2024, doi:10.1117/12.3020557) | ad hoc | §4.4 |
| P-16 | Is common-mode removal shown not to bias few-tone or sky data? (unverified judgement) | ad hoc | §4.2–4.4 |

Dropped: blinding and randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply to instrument noise spectra.

## Part B: Reference triage

Records were checked with `verify_citations.py` on 22 of the references with a DOI or arXiv identifier.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| Sayers et al. 2025 | requirements; on-sky test case | §1, §2, §4.4 | matches | none found | high |
| Sinclair et al. 2022 | basis of firmware method | §3.1, §3.2 | matches | none found | high |
| Hempel-Costello et al. 2025 | dark test case; 10 dB on-sky factor | §4.4 | matches | none found | high |
| Sinclair et al. 2024 | background; comparison for detector-noise criterion | §1 | matches | none found | medium |
| Smith et al. 2024 | background: other open RFSoC readout | §1 | matches | none found | medium |

Background, low priority: Adam 2018, Baudry 2012, Bourrion 2016, Duan 2010, EBEX 2018 (the script reports a first-author mismatch, "The EBEX Collaboration" in the record against "EBEX Collaboration, Abitbol" as cited: a form difference), Filippini 2010, Gordon 2016, Hattori 2016, Heaton 2023, Paiella 2019, Reyes 2026, Rowe 2023, Schillaci 2023, Stefanazzi 2022, Wilson 2020, Yu 2023, Zhu 2021 (the record carries a correction, doi:10.3847/1538-4365/ac2e95; no claim leans on it). Jolliffe 1986 (book) not checked.

**Incomplete citations:** "the Xilinx white paper on converter performance" (§4.1) and "the published specifications from Xilinx" (§4.1) have no entry in the reference list.

**Uncited work:** none named.
