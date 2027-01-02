# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: KID resonator sweeps and hot/cold-load responsivity (ad hoc P-20, P-21); noise-equivalent temperature (P-22); planet-based flux calibration and atmosphere correction (P-23, P-24); beam fitting (P-25); position-switched spectroscopy (P-26).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or full description available? | C-AVAILABILITY | Sec. 3-4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Sec. 3.1, 4 |
| P-4 | Are uncertainties carried through calibration? | C-UNCERTAINTY | Sec. 4.2 |
| P-5 | Is each calibration described? | C-UNCERTAINTY | Sec. 3.1, 4.2 |
| P-6 | Is there a null where the effect should be absent? | C-CONTROLS | Figs. 11, 12 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. 3.1, 4 |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 9-12 |
| P-9 | Do features survive processing choices? | C-PROCESSING | Figs. 11, 12 |
| P-10 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. 5 |
| P-11 | Do values lie beyond established limits? | C-EVIDENCE | Figs. 9, 11 |
| P-12 | Do independent methods support headline results? | C-EVIDENCE | Fig. 10 |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | Secs. 3-5 |
| P-15 | Do figures show what the text says, with correct units? | C-CONSISTENCY | all figures |
| P-16 | Is the number of observations/detectors stated? | C-STATISTICS | Figs. 9-10 |
| P-17 | Are data selection rules disclosed? | C-STATISTICS | Secs. 4.1-4.2 |
| P-18 | Is scatter consistent with stated errors and noise? | C-STATISTICS | Figs. 9-11 |
| P-20 | Is responsivity measured at the load where NET is quoted (linearity)? Benchmark: load sweep in Karkare et al. 2020 [C-004] | ad hoc | Sec. 3.1 |
| P-21 | Are unilluminated (dark) resonators used to remove non-optical response? Benchmark: Karkare et al. 2020 [C-004] | ad hoc | Sec. 3.1 |
| P-22 | Is the NET reference stated (load or sky, beam-filling or point source, atmosphere-corrected, band of frequencies)? Benchmark: unverified judgement | ad hoc | Sec. 4.2 |
| P-23 | Does the planet calibration account for disc size relative to the beam? Benchmark: unverified judgement | ad hoc | Sec. 4.2 |
| P-24 | Is the opacity correction and its uncertainty given? Benchmark: Lapuente et al. [C-003] | ad hoc | Sec. 4.2 |
| P-25 | Is the diffraction limit defined consistently with the fitted width (FWHM)? Benchmark: Airy-pattern calculation (derivation) | ad hoc | Sec. 4.1 |
| P-26 | Are line amplitude, channel width and integration time given and checked against literature? Benchmark: Sakamoto et al. 2011 [C-001] | ad hoc | Fig. 11 |

No core card was dropped. Randomisation and blinding (part of C-CONTROLS) does not apply to an instrument commissioning.

## Part B: reference triage

| Ref | Role | Cited at | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 7 Lapuente 2026 | basis of method: calibration, reduction, NET attribution | Secs. 3.2, 4 | matches (arXiv:2608.03790) | none found | high |
| 21 Karkare 2020 | sole support for the 250 mK noise comparison | Sec. 5 | matches | none found | high |
| 10 Redford 2022 | device design, three detector groups; also cited where [8] is meant | Secs. 2, 3.1 | matches | none found | high |
| 16 Kumar 2008 | TLS noise against temperature | Sec. 2 | matches | none found | medium |
| 17 Harrison 1999 | CO detected before; outflow | Sec. 4.2.1 | matches | none found | medium |
| 18 Zapata 2011 | CO(2-1) in Orion KL | Sec. 4.2.1 | matches | none found | medium |
| 6 Kane 2026 | filter response measurement | Sec. 2, 3 | not checked (not found) | not checked | high |
| 8 Redford 2026 | noise analysis | Sec. 1 | mismatch: title as printed repeats ref 6's title, while the text describes it as noise and common-mode analysis | not checked | medium |
| 9 Savorgnano 2026 | only support for LIM scans | Secs. 3.2, 5 | not checked (not found) | not checked | high |
| 11 Tapia | MUSCAT camera description | Sec. 2 | mismatch: printed "758–765 (Mar. 2022)"; record is JATIS 10, 045003 (2024). The printed page range equals that of ref 4 | none found | medium |

Background, low priority (records matched: 1, 2, 3, 4, 19; not checked, no identifier found: 5, 12, 13, 14, 15, 20).

## Missing or incomplete citations

- Sec. 3.1 cites "Redford et al. (2026)10": number 10 is the 2022 design paper; the 2026 paper is ref 8.
- Sec. 5: "roughly consistent with values measured from other LMT instruments" has no citation.

## Relevant uncited work

- Sakamoto et al. 2011 (SMA CO(2-1) of the NGC 253 centre) [C-001]: needed to judge the Fig. 11 amplitude.
