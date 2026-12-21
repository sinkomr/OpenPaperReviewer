# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: magnetron sputtering (film growth); SEM cross-section and SEM-EDS; ZEM-3 (Seebeck coefficient and four-probe conductivity); time-domain thermoreflectance (TDTR) with a diffusion-model fit; calculation of PF and ZT; comparison with digitized literature data.

Ad hoc items were written for TDTR (P-22 to P-24), for the combination of in-plane and through-plane transport data into ZT (P-25), for the low-dimensional mechanisms the headline invokes (P-26, P-27) and for thin-film sample and transport characterization (P-28 to P-30). No ad hoc items were written for sputtering or SEM.

No user concerns: standard review.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3-8 available, with a location and form? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (TDTR model and inputs, ZT calculation, digitization of the bulk curves) described well enough to repeat? | C-AVAILABILITY 2 | Sec. 2, Figs. 6-8 |
| P-3 | Does each reported quantity (S, σ, PF, κ, ZT, thickness) carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Figs. 1, 3-5, 7, 8 |
| P-4 | Are uncertainties carried into PF and ZT, including model assumptions of the TDTR fit? | C-UNCERTAINTY 2 | Figs. 5, 8; Eq. (3) |
| P-5 | Is the calibration of the ZEM-3 and the TDTR system described (reference samples, thermocouples, transducer)? | C-UNCERTAINTY 3 | Sec. 2 |
| P-6 | Is there a comparison in which the claimed low-dimensional effect should be absent (a like-for-like bulk or thick reference made and measured the same way)? | C-CONTROLS 1 | Figs. 3-5, 7, 8 |
| P-7 | Were steps taken against expectation shaping the data or fits (repeat runs, fixed analysis)? | C-CONTROLS 2 | Figs. 6-8 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | Sec. 3 |
| P-9 | Is each step between raw data and plotted result described (TDTR fitting, geometry factors for σ)? | C-PROCESSING 1 | Sec. 2, Fig. 6 |
| P-10 | Are unprocessed data shown for the results that carry the headline? | C-PROCESSING 2 | Fig. 6 |
| P-11 | Do the fitted κ values survive reasonable changes of the fit inputs? | C-PROCESSING 3 | Figs. 6, 7 |
| P-12 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Figs. 5, 8; Sec. 3 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-14 | Does each conclusion in the abstract and Sec. 4 match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. 4 |
| P-15 | Does any value lie far beyond the best values reported by others, and does the paper say so and account for it? | C-EVIDENCE 4 | Figs. 4, 5, 8 |
| P-16 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can PF and ZT be recomputed from the plotted S, σ and κ? | C-CONSISTENCY 2 | Figs. 3-5, 7, 8 |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Sec. 3 against Figs. 3-8 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 6 |
| P-20 | Is the number of independent samples per thickness stated, and are measurements repeated? | C-STATISTICS 1 | Sec. 2 |
| P-21 | Is the scatter of the data what the stated measurement should give, and are differences judged against uncertainties? | C-STATISTICS 2, 4 | Figs. 3-8 |
| P-22 | TDTR: is the measured direction stated? With a large spot and MHz modulation the signal is mainly sensitive to through-plane conductivity and the transducer interface conductance. | ad hoc; benchmark [C-005] | Sec. 2, Fig. 7 |
| P-23 | TDTR: are the interface conductances (Al/film, film/substrate), heat capacities, transducer thickness and substrate properties stated, and is a sensitivity analysis shown? | ad hoc; benchmark [C-005] | Sec. 2, Figs. 6, 7 |
| P-24 | TDTR: are the thinnest films thick enough, against the thermal penetration depth, for the fit to be sensitive to the film's own conductivity and not to interfaces and substrate? | ad hoc; benchmark [C-005] | Fig. 7 (82 and 199 nm) |
| P-25 | Are S, σ and κ in ZT measured along the same direction, given that SnS transport is anisotropic? | ad hoc; benchmark [C-004] | Sec. 2, Fig. 8 |
| P-26 | Is the film dimension below the carrier thermal de Broglie wavelength, the condition under which confinement enhances the power factor? | ad hoc; benchmark [C-003] | Sec. 3 (quantum confinement) |
| P-27 | Is the film thickness comparable to the phonon mean free paths that carry heat in SnS? | ad hoc; benchmark [C-004] | Sec. 3, pp. 12-13 |
| P-28 | Is the crystal phase of the sputtered films identified (diffraction or Raman) and the Sn:S ratio quantified? | ad hoc; unverified judgement (no benchmark source opened) | Sec. 2, Figs. 1-2 |
| P-29 | Are carrier concentration and mobility measured (Hall) where the argument rests on them? | ad hoc; unverified judgement (no benchmark source opened) | Sec. 3 |
| P-30 | Is the substrate identified and its parallel electrical conduction excluded over 300-600 K? | ad hoc; unverified judgement (no benchmark source opened) | Sec. 2, Fig. 4 |

Core-card items dropped: C-STATISTICS 2 as a separate item (no significance tests are used; its substance, differences judged against uncertainties, is folded into P-21); C-STATISTICS 3 (no stated exclusions or stopping rules to audit; the choice of representative data is covered by P-10 and P-20).

## Part B: Reference triage

Record check: the paper's reference list gives no DOIs. A DOI was found for 58 of 59 references by a Crossref bibliographic search, and `scripts/verify_citations.py` was run once on that list: 55 match, 2 differ in year, 1 was flagged on author-name format only ([37], "Peng Wen-Bo" against "Peng W B": not a real mismatch), and 1 lookup failed with HTTP 429 ([12]; its record had matched in the search step). No record carries a correction, retraction or expression of concern in Crossref.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] He et al., Science 365, 1418 (2019) | Source of every "bulk" comparison curve (S, σ, PF, κ, ZT); described as "undoped bulk SnS" | pp. 7-10, 13; Figs. 3-5, 7, 8 | matches (doi:10.1126/science.aax5123; title "High thermoelectric performance in low-cost SnS0.91Se0.09 crystals") | none | high |
| [18] Hung et al., Phys. Rev. Lett. 117, 036602 (2016) | Theoretical basis for confinement enhancing thermoelectric performance | p. 3 | matches (doi:10.1103/PhysRevLett.117.036602) | none | high |
| [56] Li and Yang, Physica E 145, 115521 (2023) | Source of numbers: phonon mean-free-path distribution of SnS | p. 12 | matches (doi:10.1016/j.physe.2022.115521; title "Suppressed thermal conductivity of bilayer SnS: A comparative study among the monolayer, bilayer and bulk SnS") | none | high |
| [8] Tan et al., J. Mater. Chem. A 2, 17302 (2014) | Support for SnS as a thermoelectric candidate (low κ, high S) | p. 3 | matches (doi:10.1039/C4TA04462B) | none | medium |
| [9] Zhu et al., Mater. Res. Lett. 12, 140 (2024) | Support for energy filtering at grain boundaries and its weakening at high temperature; "maintaining high electrical conductivity" under confinement | pp. 3, 8 | matches (doi:10.1080/21663831.2024.2307372; title concerns SnTe nano-films) | none | medium |
| [34] Wu and Yu, Eur. Phys. J. Plus 135, 472 (2020) | Support for a DOS peak from confinement enhancing S | p. 6 | matches (title concerns bulk semiconductors) | none | medium |
| [33], [36], [50] | Energy filtering at grain boundaries (skutterudites, oxide ceramics, TiNiSn) | pp. 6, 10 | match | none | medium |
| [40] Meng et al., Appl. Phys. Lett. 125, 044003 (2024) | Confinement and filtering acting together (InGaAs) | p. 7 | matches | none | medium |
| [41] Ding et al., Mater. Today Commun. 37, 107449 (2023) | Thinner films have more defects and higher carrier concentration | p. 8 | matches (title concerns 2D WS2) | none | medium |
| [42], [43] | Eq. (4), S against carrier concentration | p. 8 | match | none | medium |
| [44] Gong et al., Phys. Chem. Chem. Phys. 18, 16566 (2016) | Bipolar effect | p. 8 | matches (title concerns CaMg2Bi2) | none | medium |
| [45] Zhang and Liu, npj Comput. Mater. 10 (2024) | "metal-like conductive behavior" | p. 9 | mismatch: article number 78 as found, 47 as cited (doi:10.1038/s41524-024-01267-w; title concerns "cold metals") | none | medium |
| [30] Selestina et al., J. Mater. Sci.: Mater. Electron. 34, 255 (2023) | p-type SnS; low mobility from defects | pp. 6, 9 | matches | none | medium |
| [52] Chen and Hao, J. Appl. Phys. 134, 045103 (2023) | Boundary scattering in polycrystalline films | p. 11 | matches (doi:10.1063/5.0158778) | none | medium |
| [51] Goyal, Physica B 677, 415727 (2024) | Electronic contribution minimal; boundary scattering dominant below the mean free path | pp. 11, 12 | matches (title concerns Kapitza resistance in nanomaterials) | none | medium |
| [25]-[29] | TDTR method | pp. 5-6 | match | none | medium |

### Background, low priority

[1]-[7], [10]-[17], [19]-[24], [31], [35], [37]-[39], [46]-[49], [53]-[55], [57]-[59]: records match except as follows.

- [1] Choudhary et al., J. Inf. Syst. Eng. Manage. 10, 919 (2025): not found in Crossref; not checked further.
- [6] Long et al., Nano Energy 120, 109130: year 2024 as found, 2023 as cited.
- [7] Peng et al., Chin. Phys. B 31, 047307: year 2022 as found, 2021 as cited.

Several background references concern a different material or system from the sentence they are attached to; none is the sole support of a headline claim: [31] (YbB6, cited for SnS films being p-type), [54] (heat conduction in classical one- and two-dimensional lattices, cited for boundary scattering lowering κ), [55] (2D silicon and germanium, cited for phonon-phonon scattering in SnS films), [57] (GaP nanowires), [58] (nano-engineered germanium), [59] (Ψ-graphene nanotubes, cited for diffusive transport in thick SnS films), [12] (the SnSe crystal paper, cited for properties and sustainability of SnS).

### Incomplete or placeholder citations

None found. The first-page footnote prints the published DOI with three extra digits ("…20251794500").

### Relevant work the paper does not cite

- R. Guo, X. Wang, Y. Kuang and B. Huang, "First-principles study of anisotropic thermoelectric transport properties of IV-VI semiconductor compounds SnSe and SnS", Phys. Rev. B 92, 115202 (2015), arXiv:1505.02601 [C-004]. It gives the anisotropy of SnS transport and the phonon mean-free-path spectrum of SnS, both of which the paper's thermal argument (pp. 11-13) and its ZT (p. 13) depend on.
- P. Jiang, X. Qian and R. Yang, "Tutorial: Time-domain thermoreflectance (TDTR) for thermal property characterization of bulk and thin film materials", J. Appl. Phys. 124, 161103 (2018), arXiv:1807.01258 [C-005]. Used here as the benchmark for the TDTR checklist items; the paper cites other TDTR method papers ([25]-[27]) which were not opened.

### Reading list candidates

High priority: [32], [18], [56]. Fixed at the end of Phase 2.
