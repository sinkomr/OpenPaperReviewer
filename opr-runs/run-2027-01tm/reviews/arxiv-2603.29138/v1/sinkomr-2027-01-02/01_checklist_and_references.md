# Checklist and reference triage

Techniques behind the headlines: SAED structure determination, low-temperature and high-field magnetotransport (Hall, MR, angular MR, planar Hall), DFT with Wannier AHC. Ad hoc items were written for SAED, anomaly-related MR, planar effects, the resistivity power law and computed-versus-measured AHC.

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available to check the results? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties and calibration? | C-UNCERTAINTY | lattice constant, MR, AHC, n, A |
| P-3 | Are derived transport quantities obtained with the competing terms removed? | C-UNCERTAINTY | AHC, two-carrier fit |
| P-4 | Are controls or nulls shown that would separate the mechanism from ordinary ones? | C-CONTROLS | chiral anomaly, flat MR |
| P-5 | Are processing and fit ranges stated and justified? | C-PROCESSING | Figs. 2d, 3, 4 |
| P-6 | Does a fitted parameter rest on a change larger than the noise, with an interval? | C-STATISTICS | n, two-carrier fit |
| P-9 | Is structural order and lattice constant shown with indexed superlattice reflections and a calibration? (benchmark: Sakai et al., Nature 581, 53, Methods and Extended Data Fig. 1 [C-001]) | ad hoc | Fig. 1c, S1 |
| P-10 | Is the evidence in proportion to the claim? | C-EVIDENCE | tier-3 claims |
| P-11 | Do the same samples and values appear everywhere? | C-CONSISTENCY | text, tables, figures |
| P-12 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | fits, ratios |
| P-13 | Are novelty and record claims backed by a comparison? | C-EVIDENCE | Summary |
| P-14 | Do citations support what they are cited for? | C-EVIDENCE | references |
| P-15 | Is a calculation compared with experiment in the same quantity, temperature and cell, with sensitivity to EF shown? (no separate benchmark: matter of logic) | ad hoc | Figs. S13, S15 |
| P-16 | For chiral-anomaly MR: are current jetting (spine/edge test), magnetic scattering and AMR excluded, and does the negative MR have the expected field and angle dependence? (benchmarks: Ong & Liang review [C-003]; Burkov [C-002]; magnon MR [C-004]) | ad hoc | Fig. 3, S8 |
| P-17 | Do PHE and PLMR obey one resistivity-tensor anisotropy, with wiring, sign convention and both field polarities stated? (benchmark: Burkov Eq. 15 [C-002]) | ad hoc | Figs. 3b, 4 |
| P-18 | Is a non-Fermi-liquid exponent or a Kadowaki–Woods placement based on resolvable data, zero field, and measured γ? (benchmark: Jacko et al. [C-005]) | ad hoc | Fig. 1f, S9 |

Core-card items on randomisation or subject sampling do not apply and were dropped. P-7 and P-8 are not used.

## B. Reference triage

Record check: one batch lookup (verify_citations) of 15 references with DOIs, all matching.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Sakai 2020 | benchmark, basis of comparisons, DFT predecessor | throughout | matches | correction 10.1038/s41586-020-2584-2 (grant number only [C-009]) | high |
| [20] Burkov 2017 | theoretical basis of Eqs. 1–2 | p. 7 | matches | none | high |
| [22] Nandy 2017 | theoretical basis | p. 7 | matches | none | medium |
| [29] Ong & Liang | squeeze test | pp. 5, 7 | matches | none | high |
| [58] Tan 2015 | cited as binary phase diagram | p. 10 | matches (an in-memory database paper) | none | medium |
| [37] Kawamiya 1972 | earlier Tc value | p. 5 | matches | none | low |
| [13], [14], [15], [17] | chiral-anomaly background | p. 6 | [14], [15], [17] match | none | medium |

Background, low priority: [1]–[9], [11], [12], [16], [18], [19], [21], [23]–[28], [30]–[36], [38]–[57], [59]–[63] and the SI list. Of these [11], [32], [35], [40], [51] were checked and match; the others were not checked.

Incomplete citations: none found as placeholders. Reference 58 is the wrong work for the statement it supports.

Relevant work not cited: none named.
