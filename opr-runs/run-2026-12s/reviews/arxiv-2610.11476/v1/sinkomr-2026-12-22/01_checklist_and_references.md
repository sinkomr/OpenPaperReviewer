# Phase 1: Checklist and reference triage

## A. Checklist

Techniques that matter to the headline: soft X-ray absorption spectroscopy (XAS), laboratory automation, research-data management, and machine-learning classification of spectra. Ad hoc items (P-20 to P-25) are written for all four. Dropped core items: propagation of uncertainty (no derived quantity carries the argument), blinding and randomisation (no treatment comparison), effect sizes against thresholds (no significance tests).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1 and 5 available, with a location? | C-AVAILABILITY | Figs. 1, 5 |
| P-2 | Are the analysis code, and OMNES itself, available or described well enough to rebuild? | C-AVAILABILITY | Secs. III, IV |
| P-3 | Do quoted performance numbers carry an uncertainty or a range and a basis? | C-UNCERTAINTY | p. 3 |
| P-4 | Is the energy calibration and instrument calibration described? | C-UNCERTAINTY | Figs. 1, 5 |
| P-5 | Is there a comparison where the identification should fail, and does it fail? | C-CONTROLS | Fig. 5 |
| P-6 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Sec. IV |
| P-7 | Is each processing step from raw spectrum to plotted point described? | C-PROCESSING | Figs. 1, 5 |
| P-8 | Are unprocessed experimental spectra shown or available? | C-PROCESSING | Fig. 5 |
| P-9 | Does the classification survive reasonable changes in processing and hyperparameters? | C-PROCESSING | Figs. 4, 5 |
| P-10 | Is the evidence in proportion to each claim? | C-EVIDENCE | all |
| P-11 | Does more than one independent line support each headline claim? | C-EVIDENCE | all |
| P-12 | Does each conclusion match a result in the body? | C-EVIDENCE | Abstract, Sec. V |
| P-13 | Does any value lie beyond established limits? | C-EVIDENCE | p. 3 |
| P-14 | Are the same samples, sources and descriptions given everywhere? | C-CONSISTENCY | Abstract, Sec. IV, Fig. 5 |
| P-15 | Do quoted numbers follow from one another? | C-CONSISTENCY | p. 3 |
| P-16 | Does each figure show what the text says, with scales and legends? | C-CONSISTENCY | Figs. 1–5 |
| P-17 | Are panels or figures presented as new measurements different from previously shown data? | C-CONSISTENCY | Figs. 4, 5 |
| P-18 | Are the numbers of independent samples and spectra stated? | C-STATISTICS | Fig. 5, p. 3 |
| P-19 | Are selection rules for shown data disclosed, and does the scatter fit the measurement? | C-STATISTICS | Figs. 1, 5 |
| P-20 | XAS: are detection mode, flux normalisation and background subtraction stated? | ad hoc; benchmark: ref. [37], which states total electron yield and step-function background correction [C-001] | Figs. 1, 5 |
| P-21 | XAS: are incidence angle and polarisation stated for anisotropic h-BN? | ad hoc; unverified judgement | Figs. 1, 5 |
| P-22 | ML: is the placing of measured spectra into an embedding of calculated spectra described (grid, alignment, resolution, transform)? | ad hoc; benchmark: ref. [37] [C-001] | Fig. 5 |
| P-23 | ML: is there a tested criterion for "outside all known classes"? | ad hoc; unverified judgement | p. 6 |
| P-24 | Data management: are persistent identifiers, vocabularies, licence and access protocol described? | ad hoc; benchmark: FAIR principles [C-003] | p. 6 |
| P-25 | Automation: are unattended run length, success rate and repeatability reported? | ad hoc; unverified judgement | pp. 3, 6 |

## B. Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [37] Hasegawa et al., Sci. Rep. 15, 37736 (2025) | sole support for the ML analysis; source of Fig. 4 and the calculated points of Fig. 5 | pp. 6, 7 | matches | none seen | high |
| [16] Murano et al., ACS Omega 10, 58238 (2025) | support for the BL08U beamline | p. 2 | matches | none seen | medium |
| [26] Hanai et al., IEEE BigData (2024) | basis of the storage system | p. 5 | matches | none seen | medium |
| [32] Wilkinson et al., Sci. Data 3, 160018 (2016) | FAIR principles, benchmark for the FAIR statement | p. 6 | record lookup failed (HTTP 429); paper opened at nature.com and agrees | none seen on the PDF | medium |
| [17] H. Ando et al., e-J. Surf. Sci. Nanotechnol. 21, 200 (2023) | one of several supports for micro-beam mapping | pp. 2, 3 | matches | none seen | low |
| [25] Broman and Woo, Am. Stat. 72, 2 (2018) | separate value and unit | p. 4 | matches | none seen | low |
| [5] Y. Ando, Vac. Surf. Sci. 68, 320 (2025) | three-stage data cycle | p. 2 | record lookup failed (HTTP 429); record found in OpenAlex | none seen | low |

Background, low priority (records and notices checked by the lookup script unless noted): [1], [3], [4], [20], [21], [29], [30], [31] (no DOI; not checked); [2], [6]–[12], [14], [15], [18], [19], [22]–[24], [27], [28], [33], [34], [36]. Ref. [6] was not returned by the lookup (not checked). Mismatch: [13], cited year 2026, record year 2027 (probably online date against issue date); its printed DOI link has a doubled "https://doi.org/" prefix and it has no volume. Not found: [35] (the lookup registry has no record for the DOI; not checked further).

Incomplete or placeholder citations: [13] as above.

Uncited relevant work: none named.
