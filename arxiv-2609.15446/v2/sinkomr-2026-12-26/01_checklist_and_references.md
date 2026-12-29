# Checklist and reference triage

## Part A: Checklist

Techniques used: scanning tunneling spectroscopy (two geometries), STM topography, resistivity, DFT electron-phonon with anisotropic Migdal-Eliashberg. Ad hoc items are written for STS, disorder and transport, and the Eliashberg calculation. Core cards used in full except "Protection against expectation" (C-CONTROLS 2) and "Separate measurements" beyond Fig. 4 (no repeated images found), dropped as not applicable.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties and calibration (energy resolution, electron temperature)? | C-UNCERTAINTY | Fig. 4 |
| P-3 | Is there a control in which the claimed effect should be absent, and are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3-4 |
| P-4 | Are processing, normalization and fit parameters stated and raw data shown? | C-PROCESSING | Fig. 4 |
| P-5 | Are conclusions matched to results and backed by independent lines of evidence? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are samples, values and units consistent across text, figures and SI, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many crystals, junctions and spectra, and how were shown examples chosen? | C-STATISTICS | Fig. 4 |
| P-8 | Is the tunneling-direction argument tied to a calculated or measured tunneling weight per Fermi-surface sheet, given that in 2H-NbSe2 the c-axis spectra are reported to be dominated by the larger gap? | ad hoc; benchmark Noat et al., doi:10.1103/PhysRevB.92.134510 | Sec. II B |
| P-9 | Is the surface layer probed representative of bulk doping? | ad hoc; benchmark Samuely et al., doi:10.1103/PhysRevB.104.224507 | Figs. 3a, 4e |
| P-10 | Can conventional multiband s-wave pairing with disorder give the observed Tc suppression? | ad hoc; benchmark Cho et al., doi:10.1038/s41467-018-05153-0 | Fig. 4a |
| P-11 | Is the resistivity consistent with metallic transport (mean free path not below the Ioffe-Regel scale)? | ad hoc; benchmark Gunnarsson, Calandra and Han, arXiv:cond-mat/0305412 | Fig. 4a, d |
| P-12 | How sensitive are calculated Tc and gaps to mu*, spin-orbit coupling and other choices? | ad hoc; benchmark Sanna et al., doi:10.1038/s41535-021-00412-8 | Sec. II C |

## Part B: Reference triage

Record check: the 26 references with a DOI found were looked up with verify_citations.py; all match first author, year and journal. Several entries in the paper's list give only one author for multi-author works ([10]-[12], [20]-[22]) or are garbled ([14], [16]); this is cosmetic. No notices reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [12] Samuely T. 2023 | charge transfer, ARPES, quasi-2D, Ising | p. 1, 2, 6 | high |
| [11] Samuely P. 2021 | previous Tc, Ising | p. 1, 2 | high |
| [19] Noat 2015 | tunneling direction method | p. 4 | high |
| [32] Haniš 2024 | candidate order parameters | p. 6 | high |
| [8], [9] Das 2023; Wickramaratne 2020 | theory of Gamma/K gaps | p. 1 | medium |
| [7], [10] Ugeda 2016; Kuzmanović 2022 | prior unconventional signatures | p. 1 | medium |
| [5], [6] Qian 2014; Fei 2017 | Ising-driven unconventional pairing | p. 1 | medium |
| [30] Sanna 2022 | value of mu* | p. 5 | medium |

Background, low priority, record matches: [1]-[4], [14]-[16], [20], [22]-[26], [28], [29]. Not checked (no identifier determined): [13], [17], [18], [21], [27], [31].

Incomplete or placeholder citations: none in the text; [27] is listed without venue (unpublished work, 2026). Relevant work not cited: Cho et al., Nat. Commun. 9, 2796 (2018), which reports Tc suppression by non-magnetic disorder in bulk NbSe2 explained with multiband s-wave pairing; a reader would expect it where the paper says such a correlation is not expected for conventional pairing.
