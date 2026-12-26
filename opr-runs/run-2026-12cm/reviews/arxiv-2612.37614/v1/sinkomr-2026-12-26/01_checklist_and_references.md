# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: sputtered multilayers, laser gradient annealing, GISAXS, GIWAXS, XANES, SEM and STEM-EDS, Gaussian-process autonomous sampling. Ad hoc items were written for GIWAXS, GISAXS, XANES, gradient annealing and autonomous sampling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SI S2 |
| P-3 | Do samples and values agree everywhere? | C-CONSISTENCY | p. 5, Figs. 3, 6, S8 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | layer ratios, q values |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–7 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 3, S3, S6 |
| P-7 | Is there a control or baseline comparison? | C-CONTROLS | AE efficiency, oxidation |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanisms |
| P-9 | Does more than one kind of measurement support each headline? | C-EVIDENCE | headlines |
| P-10 | Are conclusions no stronger than results? | C-EVIDENCE | Sec. 4 |
| P-11 | Are processing steps robust to choices? | C-PROCESSING | GP maps |
| P-12 | Are raw data shown for headline results? | C-PROCESSING | Figs. 3, 4, 7 |
| P-13 | Is the number of independent films stated? | C-STATISTICS | all |
| P-14 | Does scatter fit the measurement noise? | C-STATISTICS | GP maps |
| P-15 | Are uncertainties given and propagated? | C-UNCERTAINTY | temperatures, d, q |
| P-16 | Is each calibration described? | C-UNCERTAINTY | temperature, energy, q |
| P-17 | Are diffraction peaks assigned from more than one reflection, with overlaps checked? | ad hoc (GIWAXS); unverified judgement | Figs. 2, 4, S1, S2 |
| P-18 | Is the probed depth compared with the depth of the feature discussed? | ad hoc (grazing incidence); benchmark: NIST attenuation table for Cr | p. 7 |
| P-19 | Are scattering lengths cross-checked against real-space images? | ad hoc (GISAXS); unverified judgement | Figs. 2, 6 |
| P-20 | Are XANES shifts attributed only after other causes of the same shift are excluded? | ad hoc (XANES); benchmark: Liu et al. 2021 | Fig. 5 |
| P-21 | Is time varied at fixed temperature in ex-situ comparisons? | ad hoc (gradient annealing); unverified judgement | Figs. 5, 7 |
| P-22 | Is the autonomous loop compared with a non-adaptive design? | ad hoc (autonomous sampling); unverified judgement | pp. 11–12 |

No core card was dropped.

## Part B: Reference triage

DOIs are not printed for most entries; records were looked up with `verify_citations.py` using identifiers supplied by the reviewer and, where those failed, a Crossref bibliographic search.

| Ref | Role | Cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] | basis of method (gradient, calibration) | Secs. 1, 2.1 | matches | none reported | high |
| [27] | source of mixing enthalpies | 3.1 | matches | none reported | high |
| [28] | sole support: Mn-Sc intermetallics exist | 3.1 | matches (10.1016/j.jallcom.2004.05.075) | none reported | high |
| [29] | sole support: Ni-Cr solid solution | 3.1 | matches | none reported | high |
| [30] | support for Ni incorporation reading | 3.2 | matches (10.1016/j.matchemphys.2009.05.025) | none reported | high |
| [31] | support for lattice expansion on Cr uptake | 3.2 | matches (10.3390/ma17102335) | none reported | medium |
| [32] | support for reading the Ni K-edge shift | 3.5 | matches | none reported | high |
| [33] | support for oxidation-driven decomposition | 3.8 | matches | none reported | high |

All other references ([1]–[18], [20]–[26], [34], [35]) are background or software, low priority. Their records matched where a DOI was checked ([4] is at 10.1007/s11837-017-2571-8); [23]–[25] and [36] were not checked (no DOI). No notices were reported for those checked.

- Incomplete citations: SI S2 has "Figures Error! Reference source not found. and 4". Reference [36] is cited only in the SI.
- Relevant work not cited: Maffettone et al., "Self-driving Multimodal Studies at User Facilities", arXiv:2301.09177, an earlier autonomous study coupling two NSLS-II beamlines, one of them BMM.
