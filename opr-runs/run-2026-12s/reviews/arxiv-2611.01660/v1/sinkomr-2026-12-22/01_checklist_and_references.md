# Checklist and reference triage

## Part A: checklist

Techniques that matter: XRD/Scherrer, FTIR, EDS, TEM sizing, UV-Vis/Tauc, temperature-dependent Raman and PL, dye-decolorization testing. Ad hoc items were written for Scherrer, Tauc, EDS, PL and dye testing. None of the core cards was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, or a place to get them, stated? | C-AVAILABILITY | all |
| P-2 | Are analysis steps described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | fits, Tauc, PL, MB |
| P-3 | Do headline quantities carry uncertainties, carried through? | C-UNCERTAINTY | sizes, gaps, losses |
| P-4 | Are instrument calibrations and responses described? | C-UNCERTAINTY | XRD, Raman, PL |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | MB, EDS |
| P-6 | Are alternative explanations tested by measurement? | C-CONTROLS | Tauc, PL, MB |
| P-7 | Do raw data survive reasonable processing choices? | C-PROCESSING | XRD widths, MB baseline, Raman window |
| P-8 | Does each conclusion match a result, no stronger? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do independent methods agree? | C-EVIDENCE | sizes, PVP presence |
| P-10 | Are values and samples consistent across text, tables, figures? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed from the plotted data? | C-CONSISTENCY | Table 2, Table 3, Fig. 5, Fig. 6, Fig. 14 |
| P-12 | Is the number of independent samples and runs stated? | C-STATISTICS | all |
| P-13 | Is instrumental broadening removed, with profile and baseline stated? (benchmark: Langford and Wilson 1978, doi:10.1107/S0021889878012844, not opened; unverified judgement) | ad hoc | XRD |
| P-14 | Is sub-gap absorption treated as a baseline and the Tauc fit range given? (benchmark: Makuła et al. 2018, doi:10.1021/acs.jpclett.8b02892, record only; unverified judgement) | ad hoc | Fig. 6 |
| P-15 | Are blank or substrate C and O accounted for in EDS? (no benchmark opened; unverified judgement) | ad hoc | Fig. 2 |
| P-16 | Are PL spectra corrected for instrument response, under fixed excitation and collection? (no benchmark opened; unverified judgement) | ad hoc | Fig. 9 |
| P-17 | Are dye-specific pathways (sensitization, adsorption, direct photolysis) separated from photocatalysis? (benchmark: Rochkind et al. 2015, doi:10.3390/molecules20010088, read) | ad hoc | Sec. 3.8 |

## Part B: reference triage

Record checks by `verify_citations.py` (Crossref/arXiv lookup) on all 73 entries. All resolve. Five reported mismatches are name spelling, an affiliation string in the first-author field of the record, or a year differing by one ([4], [6], [42], [61], [66]); none affects identification. No notice was reported on any.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] | free-PVP carbonyl position; PVP effect on size | 3.1, intro | matches | none | high |
| [22] | sole support for the 1428 cm-1 N–Zn assignment | 3.1, Table 1 | matches | none | high |
| [42] | basis of the Tauc method | 3.5 | name spelling | none | high |
| [51] | sulfur Raman positions | 3.6 | matches | none | medium |
| [61] | comparison for the UV-only control | 3.8 | year differs | none | medium |
| [67] | comparison: PVP-ZnS faster MB removal | 3.8 | matches | none | medium |
| [13] | comparison: PVP-capped ZnS on methyl orange | 3.8 | matches | none | medium |
| [55] | PL sub-peak assignments | 3.7 | matches | none | medium |
| [28], [32], [33] | Scherrer equation and K = 0.91 | 3.3 | match | none | medium |

Background, low priority (records match or differ only as above): [1]–[11], [14]–[21], [23]–[27], [29]–[31], [34]–[41], [43]–[50], [52]–[54], [56]–[60], [62]–[66], [68]–[73].

Incomplete or placeholder citations: none found. Several citations do not bear on the sentence they follow by their titles: [29], [32], [33] (Si/Ni multilayers) for the Scherrer equation and shape factor; [34]–[36] (magnetic oxides and multilayers) for ring patterns of polycrystals; [38], [39] (superparamagnetism) for log-normal size distributions. These were judged from titles only.

Relevant work not cited: Rochkind et al., Molecules 20, 88 (2015), on limits of dyes as photocatalysis probes.
