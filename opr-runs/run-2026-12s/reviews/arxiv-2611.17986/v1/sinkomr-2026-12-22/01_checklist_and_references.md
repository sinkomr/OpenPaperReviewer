# Checklist and references

## Part A: checklist

Techniques: MBE/MOVPE growth, SEM/AFM, KOH polarity etching, STEM-HAADF, two-probe I–V, CL, XRD ω-scan. Ad hoc items written for I–V, CL, XRD and KOH.

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data available or a reason given? | whole paper |
| P-2 | C-CONSISTENCY | Are samples, values and recipes the same everywhere? | pp. 5–9, SI |
| P-3 | C-CONSISTENCY | Do figures show what the text says? | Figs. 3, 5, 6, S1 |
| P-4 | C-CONTROLS | Is there a comparison where each effect should be absent? | I–V, growth series, Si doping |
| P-5 | C-CONTROLS | Are growth variables changed one at a time? | Fig. 4 |
| P-6 | C-EVIDENCE | Are conclusions no stronger than results? | abstract, conclusion |
| P-7 | C-STATISTICS | Are N and the unit of replication stated; how were examples chosen? | histograms, I–V, CL, STEM |
| P-8 | C-UNCERTAINTY | Do reported quantities carry uncertainties? | densities, RMS, diameter, FWHM |
| P-9 | C-PROCESSING | Are processing steps described? | Fig. 6 offsets and smoothing, counting |
| P-10 | ad hoc; unverified judgement | Is contact resistance separated from series paths (area dependence or TLM, same-surface probe pair)? | Fig. 5 |
| P-11 | ad hoc; C-002 (studies luminescence bands against doping and excitation density) | Are CL comparisons made at stated, comparable excitation, with doping control? | Fig. 6 |
| P-12 | ad hoc; C-005 (reports symmetric and skew rocking curves for N-polar GaN) | Is in-plane disorder measured as well as tilt? | Fig. S2 |
| P-13 | ad hoc; C-014 (review of polarity assessment methods) | Is polarity determined on the samples it is claimed for? | Fig. 3(d) |

Dropped: the blinding and randomization part of C-CONTROLS (not applicable to this growth study).

## Part B: reference triage

Record check by `verify_citations.py` on the references with DOIs: the records match apart from [30] (year field) and [63] (accented first-author spelling), neither affecting use. [31] and [32] print no DOI. The DOIs of [8], [49] and [62] are printed but were split from their entries by the column layout ([49] and [62] found by search and opened; [8] record confirmed in Phase 7). One lookup ([29]) was rate-limited and resolved through its OpenAlex record. Corrections exist on [20] and [25], both background.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [28] | basis of seed method and density control | p. 2–3 | matches | high |
| [48] | sole support for seed polarity | p. 6 | matches | high |
| [56] | support for CL broadening | p. 8 | matches | medium |
| [58] | support for Si quenching and broadening | p. 8 | matches | medium |
| [59]–[61] | defect assignment and growth dependence | p. 8 | matches | medium |
| [62], [63] | Si-related deep levels | p. 8 | matches | medium |
| [49] | grain reorientation | p. 7 | matches | medium |
| [50], [52] | contact behaviour | p. 8 | matches | medium |
| [21] | epitaxy of GaN on TiN | p. 7 | matches | medium |
| [38] | hybrid approach precedent | p. 3 | matches | low |
| [47] | polarity by etching | p. 6 | matches | low |

Background, low priority: all other references.

Incomplete citations: none in the text. [32] is listed with a year and no venue. No uncited work is proposed.
