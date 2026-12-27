# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: DPC/4D STEM centre-of-mass imaging, multislice electron ptychography, CD-SHG, continuum elasticity and piezoelectric modelling, tight-binding transport. Ad hoc items were written for all five.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available with an identifier? | C-AVAILABILITY | Methods |
| P-2 | Are the same samples (twist, polarity) named for each result? | C-CONSISTENCY | all figures |
| P-3 | Is each headline observation tested where it should be absent (untwisted or bulk control)? | C-CONTROLS | DPC, ptychography, SHG |
| P-4 | Do quantities carry uncertainties and do numbers recompute? | C-UNCERTAINTY, C-CONSISTENCY | periods, rotations, displacements |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2a, 4a |
| P-6 | How many samples and regions; how were examples chosen? | C-STATISTICS | all |
| P-7 | Were instrumental alternatives tested by measurement? | C-CONTROLS | Figs. 1, 3, S4 |
| P-8 | DPC: was the scan–detector rotation calibrated, and were thickness, mistilt and descan addressed? Benchmark: logic (a rotation offset maps a radial field into a swirl). | ad hoc | Methods p.9 |
| P-9 | Dislocations: g·b / g∥u analysis of Burgers vectors. | ad hoc (the paper's own S1 cites Williams and Carter; not opened, unverified judgement) | S1 |
| P-10 | Ptychography: is depth resolution stated and is the displacement profile checked against a simulation of an unrelaxed bilayer? Benchmark: Chen et al. 2021; Sha et al. 2024. | ad hoc | S7 |
| P-11 | Strain mapping: method, reference lattice and registration with the deflection map. | ad hoc (logic) | Fig. 2a, S5 |
| P-12 | Image contrast modelling: fast-electron propagation (multislice or Bloch wave) with the experimental parameters. Benchmark: standard practice as used by Sha et al. 2024. | ad hoc | S8 |
| P-13 | SHG: bulk reference, depth response, analyser and calibration reference stated. | ad hoc (logic) | Figs. 3g,h, S10 |
| P-14 | CD-SHG: does the signal transform as a chiral quantity under rotation, on the same spot, with tilt excluded? Benchmark: symmetry. | ad hoc | S10 |
| P-15 | Modelled polarisation: coefficients sourced, result follows from the stated fields. | ad hoc (logic) | S9 |
| P-16 | Do statements about other systems agree with published work? Benchmark: Kazmierczak et al. 2021. | ad hoc | Abstract, p.6–7 |

No core card was dropped. Blinding and randomisation do not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Rogers et al., Nat. Commun. 17, 1842 (2026) | sole source for bonding method | p.3, p.4 | matches | none found | high |
| [33] Read, Dislocations in Crystals (1953) | cited for DPC sensitivity and dislocation theory | p.4 | not checked (book) | not checked | medium |
| [35] Addiego et al., APL Mater. 11, 051106 (2023) | possible explanation of BF/DF senses | p.5 | matches (doi:10.1063/5.0146713) | none found | medium |
| [25] Sanchez-Santolino et al., Nature 626, 529 (2024) | prior flexoelectric vortices | p.3, p.7 | matches | none found | medium |
| [26] Sandholt et al., arXiv:2603.27272 | prior dislocation networks | p.3, p.7 | matches (arXiv; the list gives no year) | none found | medium |
| [41] Chen et al., Science 372, 826 (2021) | ptychography method | p.9 | matches | none found | medium |
| [42] Lee et al., PtyRAD (2025) | reconstruction code | p.9 | matches | none found | low |
| [43] McEniry et al. (2007) | transport method | p.9 | matches | none found | medium |
| [4] Catalan et al. (2007), [13] Tong et al. (2025), [28] Lun et al. (2026), [40] Íñiguez-González and Aramberri (arXiv:2412.15074) | background | p.3, p.8 | match | none found | low |

Background, low priority, record not checked (no identifier in the list): [1]–[3], [5]–[12], [14]–[24], [27], [29], [30], [32], [34], [36]–[39].

**Incomplete citations.** [44] (dataset) has no DOI or URL. The methods cite the SHG set-up by a bare DOI in the text (10.1063/5.0037286), outside the reference list. S6 cites "[Landoldt1981]", a key with no list entry. The supplement's inline citations are not in the list.

**Relevant work not cited.** Kazmierczak et al., Nature Materials 20, 956 (2021): local rotation and strain in relaxed twisted van der Waals bilayers, directly relevant to the contrast the paper draws with them. Sha et al., Nat. Commun. (2024), arXiv:2404.08145: ptychographic depth mapping of a twisted SrTiO3 bilayer with a rigid-bilayer simulation control.
