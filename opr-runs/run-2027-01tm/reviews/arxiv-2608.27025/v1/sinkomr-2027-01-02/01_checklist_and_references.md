# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply):

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code available? | C-AVAILABILITY | p. 5 |
| P-2 | Do values carry uncertainties, carried through, with calibrations (flux, thickness)? | C-UNCERTAINTY | pp. 2–5 |
| P-3 | Are there controls (bare Pt/Al2O3, known CoSn film, substrate SQUID signal) and alternatives tested by measurement? | C-CONTROLS | Results |
| P-4 | Is each processing step described (OHE subtraction, antisymmetrization, normalization, shunting)? | C-PROCESSING | p. 4 |
| P-5 | Is the evidence in proportion for the tier-3 synthesis claim; are there independent lines? | C-EVIDENCE | abstract |
| P-6 | Do values and figures agree across the paper; do separate panels show separate data? | C-CONSISTENCY | all |
| P-7 | Number of films/devices; scatter and effect sizes; analysis choices | C-STATISTICS | pp. 2–4 |

Dropped: blinding/randomization (C-CONTROLS 2), not meaningful for a film-growth study.

Ad hoc items. Techniques: MBE phase synthesis, XRD, magnetotransport/AHE analysis, DFT+Wannier AHC. Items were written for the first three and for DFT.

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-8 | Is the composition of a new phase measured quantitatively (EDS, RBS, XRF, XPS quantification), and is it consistent with the fluxes used? | M3Sn kagome layers are grown with 3:1 flux (Cheng et al., APL Mater. 10, 061112 (2022); arXiv:2203.08092) | p. 2 |
| P-9 | Do diffraction data exclude competing phases with the same peak positions (CoSn)? | CoSn c = 4.260 Å at 300 K (Meier et al., arXiv:2005.14119) | p. 3 |
| P-10 | Is conduction through a metallic buffer quantified? | Same buffer's shunt corrected for in Sankar et al., Nat. Commun. 17, 423 (arXiv:2501.13602) | pp. 2, 4 |
| P-11 | Is the AHE mechanism separated by scaling ρAH against ρxx over a useful range, against the regime boundaries? | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) | pp. 4–5 |
| P-12 | Does the DFT state magnetization direction, structure and moment, and compare moments with experiment? | unverified judgement | p. 2, Fig. 4 |

## Part B: Reference triage

All DOIs were supplied by the reviewer from the printed citation (the paper prints none) and checked with `verify_citations.py` and Crossref.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Kang, CoSn | CoSn background | pp. 1, 5 | matches | none | medium |
| [7] Liu, Co3Sn2S2 | comparison; Fig. 4c | pp. 1, 5 | matches | none | medium |
| [10] Sankar, Fe3Sn | Pt buffer method; ρ comparison | pp. 2–3 | matches (10.1038/s41467-025-67111-x) | none | medium |
| [12]/[44] Nagaosa | regime classification | p. 4 | matches | none | high |
| [18] Ye, Fe3Sn2 | ρ comparison; stacking | pp. 1, 3 | matches | none | medium |
| [21] Prodan, Fe3Sn | isostructure, easy plane | pp. 2, 5 | matches | none | low |
| [31] Jain, Materials Project | source of predicted c | p. 3 | matches | none | high (cannot be opened for the Co3Sn entry) |
| [32] Biesinger | XPS metallic assignment | p. 3 | matches | none | medium |
| [34] McGuire & Potter | AMR | p. 4 | year printed 2003; record 1975 | none | medium |

Background, low priority (record checked, no mismatch unless noted): [1], [2], [4], [5] (10.1103/c93j-k53f), [6], [8] (has a publisher correction, doi:10.1038/s41467-018-06643-x), [9], [11], [13]–[17], [19], [20], [22]–[27], [29], [33], [35]–[43] ([36] 10.1039/d4mh00480a). [28] (book), [30] (supplement, absent).

Incomplete or placeholder citations: the Zenodo URL "XXXXX"; [30] points to a supplement not provided; [44] duplicates [12]; [34] wrong year.

Relevant work not cited: CoSn thin-film growth showing CoSn(0002) at 42.57° (Cheng et al., arXiv:2307.15828), which a reader would expect because it is the competing phase; Meier et al. on CoSn lattice constants and Pauli paramagnetism (arXiv:2005.14119).
