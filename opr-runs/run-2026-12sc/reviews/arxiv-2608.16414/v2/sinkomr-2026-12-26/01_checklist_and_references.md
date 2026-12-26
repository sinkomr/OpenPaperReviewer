# Checklist and reference triage

## A. Checklist

Techniques: Josephson critical-current interference in a vector magnet (ad hoc items P-14 to P-17); tight-binding supercurrent simulation (ad hoc items P-18, P-19). Dropped from the core cards: protection against expectation (randomization and blinding, not applicable to these field sweeps); values beyond established limits (no value claims to exceed a limit).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available as stated? | C-AVAILABILITY | p. 9 |
| P-2 | Is analysis and simulation code or enough detail given? | C-AVAILABILITY | Methods, SI 4 |
| P-3 | Do symmetry statements and fields carry uncertainties or a resolution? | C-UNCERTAINTY | Figs. 1–4 |
| P-4 | Is the field calibration described and carried through? | C-UNCERTAINTY | SI 1.2 |
| P-5 | Is there a comparison in which the asymmetry is absent? | C-CONTROLS | Figs. 1a, 3b |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-7 | Is every processing step described (offset, averaging, critical-current readout)? | C-PROCESSING | SI 1.2, p. 4 |
| P-8 | Do the headline features survive the processing choices? | C-PROCESSING | Figs. S1, 4c |
| P-9 | Is each conclusion matched to a shown result? | C-EVIDENCE | abstract, Discussion |
| P-10 | Is there more than one line of evidence per headline claim? | C-EVIDENCE | SI 2, 3 |
| P-11 | Are samples, areas and values the same everywhere? | C-CONSISTENCY | Methods, SI |
| P-12 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | SI 4 |
| P-13 | Is the number of devices and repeats stated? | C-STATISTICS | SI 2 |
| P-14 | Are both current signs and both field signs measured where P, T or PT is asserted? | ad hoc; Rasmussen et al., arXiv:1510.05251 (C-001) | Figs. 1, 4, S2 |
| P-15 | Is the symmetry argument complete: which spatial and spin-orbit ingredients give the same θ dependence? | ad hoc; C-001 | Discussion |
| P-16 | Are trapped vortices and sweep history excluded? | ad hoc; Suominen et al., arXiv:1611.00190 (C-002) | SI 2.3 |
| P-17 | Is flux focusing tested by a geometry control (electrode thickness or size)? | ad hoc; C-002 | Discussion |
| P-18 | Does the simulation run in the experimental regime of flux, Zeeman energy and asymmetry? | ad hoc; C-002 (model of the same effect) | SI 4 |
| P-19 | Are model parameters given for each calculated figure? | ad hoc; unverified judgement | Figs. 2e,f, 3c,d |

## B. Reference triage

Record checks by scripts/verify_citations.py on 2026-12-26 (DOIs supplied by the reviewer and confirmed against title and first author).

| Ref | Role | Where | Record | Notices seen | Priority |
|---|---|---|---|---|---|
| [24] Suominen | source of the flux-dipole mechanism | pp. 4, 6 | matches | none seen | high |
| [11] Rasmussen | symmetry analysis background | p. 2 (and [31] context) | matches | none seen | high |
| [29] Assouline | basis for excluding spin-orbit | p. 6 | matches | none seen | high |
| [36] Sivakumar | source of bulk g factors | p. 9 | matches | none seen | high |
| [37] data record | data availability | p. 9 | not in Crossref; record opened at Zenodo | none | high |
| [22] Chen | basis of P, T relations | pp. 3, 6 | matches | none seen | medium |
| [30] Beach | excluding spin-orbit | p. 6 | matches | none seen | medium |
| [17] Chirolli | background on diode effect | p. 2 | matches | none seen | medium |
| [31] Paajaste | perpendicular flux focusing | p. 9 | matches | none seen | medium |
| [19] Yan | PtTe2 is a type-II Dirac semimetal | p. 2 | matches | none seen | medium |
| [1] Wang | "T breaking in ferromagnets" | p. 2 | matches | none seen | low |
| [4] Sakai | symmetry control of quantum states | p. 2 | matches | none seen | low |
| [23] Kashiwaya | P, T relations | p. 3 | matches | none seen | low |

Background, low priority: [2], [5], [28] match; [3], [6]–[10], [12]–[16], [18], [20], [21], [25]–[27], [32]–[35] not checked (no identifier printed). Retraction databases were not searched beyond the lookup script's notices.

Incomplete or placeholder citations: none. Relevant uncited work: none named; the closest prior work ([24], [11]) is cited.
