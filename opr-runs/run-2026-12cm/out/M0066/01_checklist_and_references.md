# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: axial-geometry lattice-strain (Singh) analysis, modified Williamson–Hall analysis, RDAC strain-kinetics analysis, texture/OR analysis, Raman grain-stress modelling, high-pressure EXAFS. Ad hoc items were written for all six.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data and analysis code available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties and calibrations, carried into derived values? | C-UNCERTAINTY | Figs. 3–6, 9, 11, 13 |
| P-3 | Is there a control in which the effect should be absent, and are alternatives tested? | C-CONTROLS | HHP vs RDAC; rotation |
| P-4 | Are processing steps described and robust? | C-PROCESSING | XRD, Raman, EXAFS |
| P-5 | Is the evidence in proportion to each claim, and do values respect established limits? | C-EVIDENCE | Figs. 11c, 13 |
| P-6 | Do text, figures and tables agree, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent loadings stated? | C-STATISTICS | RDAC runs |
| P-8 | Do the differential stresses follow from the stated equation, elastic constants and data? | ad hoc; Singh 1993 (doi:10.1063/1.352809), Singh et al. 1998 (doi:10.1063/1.367872) | Eqs. 1–12, Fig. 5 |
| P-9 | Are line widths corrected for instrument, in consistent units, with contrast factors and cut-off stated? | ad hoc; Ungár et al. 1999 (doi:10.1107/S0021889899009334) | Fig. 6 |
| P-10 | Is the kinetic law tested over distinct p–q paths, with all parameters given? | ad hoc; Pandey & Levitas 2020 (arXiv:1912.03259) | Eqs. 21–22, Fig. 9 |
| P-11 | Is the OR established grain by grain, or tested against a null when derived from bulk texture? | ad hoc; unverified judgement | Eqs. 19–20 |
| P-12 | Is the Raman stress inversion validated on a known case, with other broadening sources excluded? | ad hoc; unverified judgement | Fig. 11 |
| P-13 | Do EXAFS distances agree with diffraction, and are mixed-phase fits constrained? | ad hoc; Yoshiasa et al. 1999 (doi:10.1107/S0909049598011947) | Figs. 12–13 |

No core card was dropped.

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py) for the 57 references with a DOI.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | basis of kinetics and radial-independence argument; number for Zr | intro, III.1 | not checked (no DOI given); opened as arXiv:1912.03259 | none found | high |
| [32] | comparison: Si strain-induced PT | intro, III.1 | matches | none | high |
| [65] | attributed source of the Σ3-Bain OR | III.1, IV | matches | none | high |
| [69] | ideal strengths of Ge | III.3 | matches | none | high |
| [72] | thermal σ² values, Ge-II distances | III.3 | matches | none | high |
| [50] | P–V comparison and literature Ge-I→II pressure | III.1 | matches | none | medium |
| [54] | Ge bulk modulus; behaviour in coexistence range | Table I | matches | none | medium |
| [57, 58] | Singh method | III.1 | match; [57] has a published correction (doi:10.1063/1.355347) | correction on [57] | medium |
| [60, 61, 68] | pressure-dependent elastic constants | III.1–III.3 | [60], [61] match; [68] not checked (no DOI) | none | medium |
| [62, 63] | modified Williamson–Hall | III.1 | match | none | medium |
| [66] | DC→β-Sn under nonhydrostatic stress | III.1 | matches | none | medium |
| [31] | Si under shear | intro | mismatch: the DOI given belongs to the silicon carbide paper listed as [6]; no work with the printed title was found by a Crossref title query | none | medium |
| [59] | review of Singh framework | III.1 | not found: doi:10.1107/S0909049504032460 has no record; the article of that title is doi:10.1107/S0909049504034417, by Hemley, Mao and Struzhkin, not Duffy | none | low |

Background, low priority (records match where a DOI is given; [24] flagged by the script for year, which on inspection agrees with the DOI record 2020): [1]–[8], [10]–[30], [33]–[49], [51]–[53], [55], [56], [64], [67], [70], [71].

Placeholder or malformed entries: [24], [25] carry trailing "chatgpt-content-referenceindex" strings. [49] has no title. No "[ref]" placeholders.

Relevant uncited work: none proposed. The most relevant prior result, a lower transition pressure on direct compression without medium, is in the paper's own Ref. [50] and is not discussed.
