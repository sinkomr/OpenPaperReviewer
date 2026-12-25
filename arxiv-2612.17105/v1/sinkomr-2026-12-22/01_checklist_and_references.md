# Checklist and reference triage

## Part A: checklist
Techniques: SPA-LEED (ad hoc items written), momentum-resolved EELS plasmon spectroscopy (ad hoc items written), Au deposition with quartz-microbalance calibration (covered by core cards).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data availability |
| P-2 | Is the Au coverage calibrated with a stated uncertainty? | C-UNCERTAINTY | Sec. II |
| P-3 | Do derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 4, 5 |
| P-4 | Are fit parameters and resolutions reported? | C-UNCERTAINTY | Sec. II, Eq. (1) |
| P-5 | Are processing steps (backgrounds, fits) described and robust? | C-PROCESSING | Fig. 3(b) |
| P-6 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY | throughout |
| P-7 | Are unprocessed spectra shown? | C-PROCESSING | Fig. 3 |
| P-8 | Do the figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 1-5 |
| P-9 | Do text, captions and figures agree? | C-CONSISTENCY | throughout |
| P-10 | Are there controls or references where an effect should be absent? | C-CONTROLS | facet markers, (111) silence |
| P-11 | Are alternatives to each headline interpretation tested? | C-CONTROLS / C-EVIDENCE | Sec. III |
| P-12 | Do cited works say what they are cited for? | C-EVIDENCE | throughout |
| P-13 | Are preparations repeated and the unit of replication stated? | C-STATISTICS | all figures |
| P-14 | Are facet orientations established from the energy dependence of spot positions? | ad hoc; Horn-von Hoegen 1999 [C-012] | Sec. III B |
| P-15 | Are all peaks of a claimed facet pattern indexed? | ad hoc; unverified judgement | Fig. 2(c) |
| P-16 | Are plasmon widths corrected for energy resolution and finite momentum window? | ad hoc; unverified judgement | Figs. 5, S3 |
| P-17 | Do abstract and conclusions match specific results? | C-EVIDENCE | Abstract, Sec. IV |

Dropped: randomization and blinding, and significance thresholds (not applicable to these measurements).

## Part B: reference triage
Record checks by DOI lookup (scripts/verify_citations.py), plus OpenAlex records for some.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 | structure model, bands | I, III | matches | none found | high |
| 29 | earlier Si(775)-Au work | I | matches | none found | high |
| 54 | dispersion fit; earlier (553)/(775) comparison | III C | matches | none found | high |
| 6 | (775) faceting; (331) sentence | I, III C | matches | none found | high |
| 45 | correlation length | III A | matches | none found | high |
| 40 | instrument resolution | II | registry has no record for the DOI as split from the PDF link; full SICI DOI found on OpenAlex | none found | medium |
| 46 | Si(553) surplus tolerance | III B, C | matches | none found | medium |
| 44 | correlation length | III A | matches | none found | medium |
| 23 | band structure of (553) | III C | matches | none found | medium |
| 5 | faceting, (331) | I, III B | matches | none found | medium |
| 28, 30, 42, 47 | structure, surplus Au, dispersion, √3 | III | match | none found | medium |
| 50-52 | 2D plasmon widths | III C | match | none found | low |

Background, low priority: refs 1-4, 7-22, 24-26, 31-39, 41, 43, 48, 49, 53, 55. Mismatches: 13 (first author "Jalochowski" spelled "Jałochowski" in the record; same work), 31 (cited year 2018, record 2019). Lookup failed (rate limit): 14 and 38, both later confirmed to exist on OpenAlex. No record at the registry: 55 (thesis DOI, registered outside Crossref; found on OpenAlex). Refs 1 and 32 have no identifier (not checked).

## Incomplete citations and uncited work
- No placeholder citations.
- Uncited and expected: angle-resolved photoemission of √3 Au/Si(111) (Zhang et al. 2002 [C-008]; Bondarenko et al. 2013 [C-009]), which bears directly on the insulating-(111) conclusion.
