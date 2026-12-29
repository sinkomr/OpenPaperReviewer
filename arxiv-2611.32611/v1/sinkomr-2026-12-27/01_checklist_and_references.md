# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headlines: conducting-AFM I-V statistics on SAMs, single-energy-level (SEL) fitting, photoisomerization and its kinetics read from current, DFT+NEGF transport, organic synthesis. Ad hoc items were written for all five. No user concerns (standard review).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, with enough analysis detail to repeat? | C-AVAILABILITY | p. 17, pp. 31-34 |
| P-2 | Do samples, conditions and values agree between abstract, text, tables, figures and SI? | C-CONSISTENCY 1 | whole paper |
| P-3 | Can quoted ratios, fits and derived numbers be recomputed? | C-CONSISTENCY 2 | Tables 1-3, S2, S4-S6 |
| P-4 | Do figures show what the text and captions say? | C-CONSISTENCY 3, 4 | Figs. 1-7, S7-S11 |
| P-5 | Is there a comparison in which photoswitching should be absent? | C-CONTROLS 1 | C-AFM |
| P-6 | Were the ordinary alternatives to each interpretation tested? | C-CONTROLS 3 | pp. 11-16 |
| P-7 | Do abstract and conclusions go no further than the results? | C-EVIDENCE 2, 3 | pp. 1, 16-17 |
| P-8 | What is the independent unit, and how many per molecule? | C-STATISTICS 1 | Table S3 |
| P-9 | Are rejection rules and their effect on the distributions disclosed? | C-STATISTICS 3, C-PROCESSING 1, 3 | pp. 31-32 |
| P-10 | Do reported quantities carry uncertainties, carried into ratios and rankings? | C-UNCERTAINTY 1, 2 | Tables 1-3 |
| P-11 | Are current amplifier range and light dose calibrated and described? | C-UNCERTAINTY 3 | pp. 31, 34 |
| P-12 | Are junction current distributions summarized and compared between samples with statistics suited to log-normal data with outliers? | ad hoc: Reus et al. 2012 (doi:10.1021/jp210445y) | Tables 1, 2 |
| P-13 | Can the SEL fit determine the parameters that are interpreted, in particular Γ1 and Γ2 separately? | ad hoc: Feng et al. 2025 (doi:10.1021/jacsau.4c01128) | Eq. S4, Figs. 6, 7 |
| P-14 | Is the isomer population established, with irradiation wavelength and thermal relaxation taken into account? | ad hoc: Bandara & Burdette 2012 (doi:10.1039/c1cs15179g) | pp. 9-10, 17 |
| P-15 | Is a change in tunnelling distance separated from a change in contact coupling? | ad hoc: Mativetsky et al. 2008 (doi:10.1021/ja8018093) | pp. 11, 16 |
| P-16 | Is the accuracy of the DFT functional for transport respected when comparing with experiment? | ad hoc: Darancet et al. 2012 (doi:10.1021/nl3033137) | section 3 |
| P-17 | Are NMR integrals, shifts and HRMS errors consistent with the structures? | ad hoc: unverified judgement (no benchmark document opened) | pp. 23-27 |

Dropped: C-CONTROLS 2 (blinding and randomization) is kept only as part of P-9 (tip positions are random; no blinding is meaningful here). C-EVIDENCE 1 and 4 do not apply (no tier-3 claim; no value beyond an established limit found).

## Part B: Reference triage

Record checks used `verify_citations.py`. Numbers are the main-text reference list.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Feng 2025 | sole support for "interface feedback" reading of Γ1 ≈ Γ2 | p. 16 | matches | none found | high |
| [29] Osella 2014 | support for top-contact orientation mechanism and for ratio range 1-77 | pp. 14, 16 | matches | none found | high |
| [18] Wu 2024 | introduction: prior DFT and STM-BJ result motivating the gap | p. 2 | matches | none found | medium |
| [30] Pace 2007 | assumption that bottom anchoring is unchanged on isomerization | p. 16 | matches | none found | medium |
| [28] Darancet 2012 | DFT-GGA imprecise but trends correct | p. 14 | matches | none found | medium |
| [24] Niebel 2015 | synthesis of building blocks 3 and 4; TMSE chemistry | p. 3, p. 23 | matches | none found | medium |
| [16] Smaali 2010 | example of butyl-bithiophene spacer | p. 2 | matches | none found | low |
| [23] Yamaguchi 2009 | synthesis of building block 2 | p. 3 | matches | none found | low |
| [25] Magoga 1999 | cooperative effects (with [26], [27]) | p. 14 | matches | none found | low |
| [15] Mativetsky 2008 | example of phenyl spacer | p. 2 | matches | none found | medium (alternative mechanism, P-15) |
| [7] / [14] Ferri 2008 | background; the same article is listed twice | p. 2 | matches | none found | low |
| [3] Jerca | background | p. 2 | mismatch: year 2022 as cited, record dated 2021 (online date) | none found | low |

Background, low priority, not checked (no identifier given by the paper): [1], [2], [4], [5], [6], [8]-[13], [17], [19]-[22], [26], [27].

- Placeholder or incomplete citations: the SI link reads "available free of charge at...." (p. 17). Reference [21] has no year-volume detail beyond "1957, (July)". Refs [7] and [14] are duplicates.
- Uncited relevant work: none is asserted. [15] is cited but its tunnelling-length explanation of azobenzene switching in C-AFM junctions is not discussed.
