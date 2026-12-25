# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: STM/STS, constant-height THz-current imaging, photoemission sampling (PES), THz cross-correlation, electro-optic sampling, cryogenic thermometry, tilted-pulse-front THz generation. Ad hoc items written for PES, cross-correlation, field calibration, THz imaging and thermal stability.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available or their absence explained? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, FFT windows, map processing) repeatable? | C-AVAILABILITY | Figs. 2, 4, 5, 7 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | time resolution, temperatures, fields |
| P-4 | Are calibrations (thermometer, field, scanner) described? | C-UNCERTAINTY | pp. 4–7 |
| P-5 | Is there a comparison where each effect should be absent (unmodified STM, THz off, pristine region)? | C-CONTROLS | Figs. 3, 7 |
| P-6 | Are alternatives for headline readings tested? | C-CONTROLS | Fig. 7e |
| P-7 | Is every processing step described? | C-PROCESSING | Figs. 4, 7e |
| P-8 | Is evidence in proportion, and are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are values the same everywhere and recomputable? | C-CONSISTENCY | pp. 5–7 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 7e |
| P-11 | Is the number of independent traces, maps and defects stated? | C-STATISTICS | Figs. 5, 7 |
| P-12 | Does PES demonstrate linearity (bias, field amplitude) and state the gate width? | ad hoc [C-001] | Fig. 4 |
| P-13 | Does the cross-correlation satisfy the weak-probe condition and return the known waveform? | ad hoc [C-002] | Fig. 5 |
| P-14 | Is the junction voltage or field calibrated in a way that can be compared with other work? | ad hoc [C-003] | pp. 6–7 |
| P-15 | Is lattice resolution shown by an identifiable periodicity of the right size? | ad hoc [C-004] | Fig. 7e |
| P-16 | Is thermal behaviour measured under every illumination claimed? | ad hoc, unverified judgement | Fig. 3 |

No core card was dropped. Protection against expectation (blinding) does not apply to an instrument demonstration.

## Part B: Reference triage

Record checks used Crossref bibliographic search and OpenAlex; `verify_citations.py` is run on the citations table in Phase 7.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 66 (Trainer 2022) | sole support for Mo-vacancy assignment | p. 7 | matches | high |
| 19 (Li 2024) | method of cross-correlation; waveform background | pp. 5–6 | matches | high |
| 62 (Krane 2016) | basis for pit interpretation | p. 6 | matches | high |
| 25 (Yoshida 2019) | basis of PES method | pp. 3, 5 | matches | high |
| 58 (Peller 2021) | method of cross-correlation | p. 6 | matches | medium |
| 59 (Grønborg 2015) | growth recipe, moiré | p. 6 | matches | medium |
| 60, 61, 63 | growth, moiré, band onsets | p. 6 | matches | medium |
| 16 (Abdo 2021) | LiNbO3 linearity | p. 4 | matches | medium |
| 14 (Müller 2020) | tip transfer function; other THz source | pp. 5, 7 | matches | medium |
| 64, 65 | S-vacancy appearance | p. 7 | 65 matches; search for 64 returned its preprint record, not the Nat. Commun. record | medium |
| 6–19 | simultaneous resolution claim | p. 1 | matches where found | medium |
| 20–22 | junction-mixing resolution | p. 1 | matches | low |

All other references are background, low priority. Records of 13, 37 and 57 were not confirmed or resolved to a reprint; 31 and 50 search results returned conference records rather than the cited arXiv items; none is leaned on.

- Incomplete citations: refs 30 and 32 give no volume or pages.
- Uncited work a reader would expect: none named.
