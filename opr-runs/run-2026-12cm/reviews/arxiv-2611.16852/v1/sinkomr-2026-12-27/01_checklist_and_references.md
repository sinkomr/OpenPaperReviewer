# Phase 1: checklist and reference triage

## Part A: checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Do σ, R, MR carry uncertainties, propagated? | C-UNCERTAINTY | Table 1, Fig. 4 |
| P-3 | Are instruments and thicknesses calibrated/described? | C-UNCERTAINTY | EOD, OSV |
| P-4 | Is there a control where the MR should be absent? | C-CONTROLS | OSVs |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | spin-valve and interface claims |
| P-6 | Are processing steps (ΔR, guide lines) described; raw data shown? | C-PROCESSING | Fig. 4, S6–S9 |
| P-7 | Do features survive processing choices? | C-PROCESSING | MR peaks |
| P-8 | Is evidence proportional; more than one line per headline claim? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-10 | Do values agree across text, table, figures and SI; recomputable? | C-CONSISTENCY | all |
| P-11 | Do separate measurements show different data? | C-CONSISTENCY | S7–S10 |
| P-12 | Number of devices and unit of replication stated? | C-STATISTICS | all |
| P-13 | Does scatter fit the measurement; is noise considered in nulls? | C-STATISTICS | Fig. 4c |
| P-14 | Do MR switching fields match the electrode coercive fields? | ad hoc (MR spin valve) | Fig. 4, S4, S5, S7–S9 |
| P-15 | Are TAMR/AMR/OMAR artefacts excluded by controls (single or no FM electrode, field angle)? | ad hoc (MR); benchmark Grünewald et al., arXiv:0905.4573 [C-001] | OSVs |
| P-16 | Is transport through the spacer (not shorts) shown, by T dependence, I–V, thickness? | ad hoc (MR); unverified judgement | OSVs |
| P-17 | Is single-carrier conductivity taken in an ohmic, bulk-limited regime with thickness scaling? | ad hoc (J–V); unverified judgement | Fig. 2b, S2c |

All core cards apply. Blinding/randomization (part of C-CONTROLS) was dropped as not applicable. Ad hoc items cover magnetotransport in vertical organic junctions and J–V analysis; none were written for AFM, XRR or DSC.

## Part B: reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 16 Guo 2024 | support for transfer reducing damage | intro, p. 4, 6 | matches | none found | medium |
| 17 Ding 2018 | architecture basis; support for penetration and contact definition | intro, p. 2, 4–7 | matches | none found | high |
| 33 Liu 2026 | reorganization and n-type transport of EH | p. 3 | found on arXiv as 2610.32456 (no identifier in the paper) | none seen | high |
| 36 Ke 2026 | transfer procedure; T dependence of MR | p. 2, 6, 9 | matches (doi:10.1002/smll.74195, confirmed in Phase 7; full text not read) | not checked | high |
| 43 Wagemans 2011 | hysteretic spin-valve response | p. 6 | matches | none found | medium |
| 32 Matsidik 2023 | synthesis, Tc | p. 3, 8 | not checked | not checked | low |
| 39 Coropceanu 2007 | order improves transport | p. 4 | matches | none found | low |
| 42 Vinzelberg 2008 | metal penetration | p. 5 | matches | none found | medium |
| 44 Willenbockel 2015 | contact nonuniformity | p. 7 | matches | none found | medium |

Background, low priority: refs 1, 2 (erratum on record, doi:10.1038/nmat2544), 4, 8, 13, 15, 21, 40, 47: records match. Refs 3, 5–7, 9–12, 14, 18–20, 22–31, 34, 35, 37, 38, 41, 45, 46: not checked (the paper gives no identifiers).

**Incomplete citations:** ref 33 has a title and year but no venue or identifier.

**Relevant work not cited:** Grünewald et al., "Tunneling anisotropic magnetoresistance in organic spin valves" (arXiv:0905.4573) [C-001], which shows spin-valve-like traces that do not need two ferromagnetic electrodes and the controls that identify them.
