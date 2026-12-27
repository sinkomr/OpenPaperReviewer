# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (Figs. 3–8) available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (TDTR model and fit, ZT computation) described well enough to repeat? | C-AVAILABILITY 2 | Sec. 2 p. 5–6; Fig. 6; Fig. 8 |
| P-3 | Does each reported quantity (S, σ, PF, κ, ZT) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Figs. 3–8; Eq. (3) |
| P-4 | Are uncertainties carried into PF and ZT? | C-UNCERTAINTY 2 | Figs. 5, 8; p. 13 |
| P-5 | Is the calibration of ZEM-3 and TDTR (reference samples, transducer) described? | C-UNCERTAINTY 3 | Sec. 2 |
| P-6 | Is there a control comparison in which the claimed effect (low-dimensional enhancement) should be absent, measured with the same setup? | C-CONTROLS 1 | bulk comparison [32]; thickness series |
| P-7 | Were steps taken against expectation bias (order of measurements, blinded fitting)? | C-CONTROLS 2 | Sec. 2 |
| P-8 | For each headline interpretation (quantum confinement, energy filtering, phonon scattering), are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Sec. 3 p. 6–13 |
| P-9 | Is each processing step from raw signals to κ, S, σ described (TDTR fitting, geometry for σ)? | C-PROCESSING 1 | Sec. 2; Fig. 6 |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Fig. 6 (TDTR raw ratio shown); ZEM-3 raw not shown |
| P-11 | Do the extracted κ values survive reasonable changes of the TDTR model inputs? | C-PROCESSING 3 | Fig. 6–7 |
| P-12 | Is the evidence for tier-3 claims (QC in 82–813 nm films; ZT ≈ 1.0 in a sputtered film; markedly superior to bulk) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract; p. 6, 13 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each concluding statement correspond to a result stated no more strongly? | C-EVIDENCE 3 | abstract; Conclusion p. 14 |
| P-15 | Does any value lie beyond established limits or far beyond values reported by others, and is it discussed? | C-EVIDENCE 4 | κ in Fig. 7; ZT in Fig. 8 |
| P-16 | Are the same samples and values used throughout (813 vs "800 nm"; 34.2 vs plotted)? | C-CONSISTENCY 1 | p. 8, 9, 10 |
| P-17 | Can PF and ZT be recomputed from plotted S, σ, κ? | C-CONSISTENCY 2 | Figs. 3–5, 7–8 |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3–8 text |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 6 panels; Figs. 3–8 curves |
| P-20 | Is the number of independent samples stated (films per thickness, repeat runs)? | C-STATISTICS 1 | Sec. 2 |
| P-21 | Are differences (film vs bulk, thickness vs thickness) judged by their size against uncertainty? | C-STATISTICS 2 | Figs. 3–8 |
| P-22 | Are analysis choices disclosed (which runs shown, which bulk dataset chosen)? | C-STATISTICS 3 | Figs. 3–8; [32] |
| P-23 | Is the scatter in the data consistent with the measurement noise? | C-STATISTICS 4 | Figs. 3–8 |

No core item was dropped. P-7 (blinding) is kept but rarely applied in materials measurements; it will be answered as stated.

### Ad hoc items

Techniques the paper uses: magnetron sputtering (preparation); SEM cross-section; SEM-EDS; ZEM-3 Seebeck and four-probe resistivity on films; TDTR; derived PF and ZT; interpretation by Boltzmann/Mott and Pisarenko arguments. Ad hoc items were written for TDTR, ZT determination in an anisotropic film, Seebeck/carrier-concentration interpretation, quantum-confinement length scale, and phase identification. None was written for SEM thickness measurement (routine and adequately shown) or for sputtering (no claim rests on its parameters).

| Item | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Does the TDTR analysis report a sensitivity analysis and the model inputs (spot size, interface conductance, thickness, heat capacity, cross- and in-plane κ of each layer, phase), as standard TDTR practice does? | ad hoc | Jiang, Huang, Koh, Rev. Sci. Instrum. 87, 075101 (2016) [C-005] | Sec. 2 p. 6; Fig. 6 |
| P-25 | Is the thermal penetration depth d_p = sqrt(D/(πf)) compared with the film thickness, so that it is clear whether the film or the substrate dominates the signal? | ad hoc | [C-005] | Fig. 6–7 |
| P-26 | For an anisotropic material, are S, σ and κ in ZT measured along the same direction (TDTR gives cross-plane κ; ZEM-3 on a film gives in-plane S, σ)? | ad hoc | Guo et al., Phys. Rev. B 92, 115202 (2015) [C-003] for SnS anisotropy; [C-005] for TDTR measuring cross-plane κ | Eq. (1); Fig. 8 |
| P-27 | Is the carrier concentration (and mobility) measured, so that a change in S can be attributed to band-structure or filtering effects rather than to a different carrier concentration? | ad hoc | [C-003] (S of SnS as a function of carrier concentration, Fig. 10 there) | p. 6, 8, 9 |
| P-28 | Is the confinement length compared with the carrier thermal de Broglie wavelength before quantum confinement is invoked? | ad hoc | Hung et al., Phys. Rev. Lett. 117, 036602 (2016) [C-004] | p. 6, 13; abstract |
| P-29 | Is the phase (XRD/Raman) and stoichiometry of the films established, and is the substrate's contribution to in-plane S and σ excluded? | ad hoc | unverified judgement: no benchmark source was opened in this run | Sec. 2 |

## Part B: Reference triage

Record checks: Crossref bibliographic queries for every reference, then `verify_citations.py` on the 58 references with a DOI (run log in the work folder). Result: 54 match, 3 mismatch, 1 lookup failed (rate limit); [1] not found. No correction, expression of concern or retraction was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] He et al., Science 365, 1418 (2019), doi:10.1126/science.aax5123 | comparison or benchmark: the only bulk dataset; called "undoped bulk SnS" | p. 6, 8, 9, 10; Figs. 3–5, 7, 8 | matches | none found | high |
| [56] Li W T, Yang C X, Physica E 145, 115521 (2023), doi:10.1016/j.physe.2022.115521 | source of a number: phonon MFP distribution of SnS (10–300 nm, 50–150 nm peak, 70–80 % below 200 nm) | p. 12 | matches (record title: "Suppressed thermal conductivity of bilayer SnS: A comparative study among the monolayer, bilayer and bulk SnS") | none found | high |
| [18] Hung et al., Phys. Rev. Lett. 117, 036602 (2016), doi:10.1103/physrevlett.117.036602 | theoretical basis: quantum confinement alters DOS; low-dimensional materials outperform bulk | p. 3 | matches | none found | high |
| [8] Tan et al., J. Mater. Chem. A 2, 17302 (2014), doi:10.1039/c4ta04462b | sole support: "inherently low thermal conductivity and high Seebeck coefficient of SnS" | p. 3 | matches | none found | high |
| [9] Zhu et al., Mater. Res. Lett. 12, 140 (2024), doi:10.1080/21663831.2024.2307372 | theoretical basis: grain boundaries, energy filtering, barrier overcoming at high T | p. 3, 8 | matches (record: SnTe nano-films) | none found | high |
| [33] Meng et al., Adv. Energy Mater. 7, 1602582 (2017) | one of several supports: energy filtering at grain boundaries | p. 6 | matches | none found | medium |
| [34] Wu, Yu, Eur. Phys. J. Plus 135, 472 (2020) | one of several supports: DOS peak enhances S | p. 6 | matches | none found | medium |
| [40] Meng et al., Appl. Phys. Lett. 125, 044003 (2024), doi:10.1063/5.0213563 | one of several supports: QC and filtering act together | p. 7 | matches (record: ErAs:InGaAs) | none found | medium |
| [41] Ding et al., Mater. Today Commun. 37, 107449 (2023) | sole support: thinner films have more defects and higher carrier concentration | p. 8 | matches (record: 2D WS2) | none found | medium |
| [44] Gong et al., PCCP 18, 16566 (2016) | sole support: bipolar effect | p. 8 | matches (record: CaMg2Bi2) | none found | medium |
| [30] Selestina et al., J. Mater. Sci.: Mater. Electron. 34, 255 (2023) | one of several supports: p-type; mobility far below bulk in films | p. 6, 9 | matches | none found | medium |
| [52] Chen Q Y, Hao Q, J. Appl. Phys. 134, 045103 (2023), doi:10.1063/5.0158778 | sole support: thickness-dependent boundary scattering in polycrystalline films | p. 11 | matches (record: "In-plane lattice thermal conductivity predictions of thin films within columnar grains") | none found | medium |
| [51] Goyal, Physica B 677, 415727 (2024) | one of several supports: κ_e minimal; boundary scattering dominant | p. 11, 12 | matches | none found | medium |
| [55] Shu et al., npj Comput. Mater. 10, 2 (2024) | sole support: phonon–phonon scattering truncates MFP; mechanism summary | p. 12, 13 | matches | none found | medium |
| [25]–[29] TDTR method papers | basis of a method | p. 5–6 | [25], [26], [28], [29] match; [27] Sun & Koh, RSI 87, 064901 (2016) matches by targeted query (doi:10.1063/1.4952579) | none found | medium |
| [42], [43] Xiao 2014; Shakouri 2011 | theoretical basis for Eq. (4) | p. 8 | match | none found | low |
| [45] Zhang L, Liu F, npj Comput. Mater. 10 47 (2024) | one of several supports: "metal-like conductive behavior" | p. 9 | mismatch: article number cited as 47; record gives 78 (doi:10.1038/s41524-024-01267-w, a high-throughput study of "cold metals") | none found | low |

### Background references, low priority

[1]–[7], [10]–[17], [19]–[24], [31], [35]–[39], [46]–[50], [53], [54], [57]–[59]: records checked. Exceptions: [1] Choudhary et al. 2025, J. Inf. Syst. Eng. Manage. 10 919: not found. [6] Long et al.: year cited 2023, record 2024 (online 2023). [7] Peng et al., Chin. Phys. B 31 047307: year cited 2021, record 2022. [37] Peng W B et al.: matches (the script flags only the format of the first author's name). [2] Artini et al.: record year 2023, cited 2024 (volume 35, 2024). [16] lookup rate-limited; record found by query (Biswas et al., Nature 489, 414, doi:10.1038/nature11439). [54] Lepri et al., Phys. Rep. 377, 1 (2003): matches (doi:10.1016/S0370-1573(02)00558-6).

Several supports are for other materials than SnS: [31] (YbB6) for p-type sign; [37] (microcrystalline Si), [38] (Er-doped SiC), [46] (Bi2Te3), [49] (MCoSb), [50] (TiNiSn), [57] (GaP nanowires), [59] (Ψ-graphene nanotubes) for general mechanisms. These are noted, not deep-dived.

### Incomplete or placeholder citations

- None of the "[ref]" kind. The footnote DOI on p. 1 ("10.7498/aps.75.20251794500") differs from the DOI line on p. 2 ("10.7498/aps.75.20251794").

### Relevant work not cited

- R. Guo, X. Wang, Y. Kuang, B. Huang, "First-principles study of anisotropic thermoelectric transport properties of IV-VI semiconductor compounds SnSe and SnS", Phys. Rev. B 92, 115202 (2015), arXiv:1505.02601 [C-003]. A reader would expect it because it gives the directional lattice thermal conductivity of SnS and its cumulative distribution over phonon mean free path, which bear directly on the paper's MFP argument (p. 12) and on combining in-plane and cross-plane quantities in ZT.
- Jiang, Huang, Koh, "Accurate measurements of cross-plane thermal conductivity of thin films by dual-frequency time-domain thermoreflectance (TDTR)", Rev. Sci. Instrum. 87, 075101 (2016), arXiv:1511.04852 [C-005]: TDTR practice for thin films (sensitivity, penetration depth, cross-plane quantity).
