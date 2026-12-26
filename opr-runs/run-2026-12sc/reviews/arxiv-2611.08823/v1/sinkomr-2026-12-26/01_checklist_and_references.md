# Checklist and reference triage

## Part A: Checklist

Techniques: cross-section STEM of interfaces and surfaces; Coulomb-diamond lever-arm spectroscopy; quantized-conductance transport; protective capping and removal; finite-element capacitance. Ad hoc items were written for the first four. All core cards apply.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available and sufficient? | C-AVAILABILITY | whole paper |
| P-2 | Do the same quantities and conditions agree across text, captions, methods and data? | C-CONSISTENCY | all |
| P-3 | Can derived numbers (lever arms, g, 3.6-fold) be recomputed? | C-CONSISTENCY | Figs. 2, 3, 7 |
| P-4 | Is there a control for each effect (with/without mask, capped/uncapped, in situ/ex situ)? | C-CONTROLS | Figs. 2, 4, 5 |
| P-5 | Are alternatives to each headline interpretation tested? | C-CONTROLS | Secs. II-IV |
| P-6 | Is the evidence proportional to each claim, with independent lines? | C-EVIDENCE | abstract, summary |
| P-7 | Are processing steps (series resistance, offsets, false colour) described and reversible? | C-PROCESSING | Figs. 1-5 |
| P-8 | Are numbers of devices, sections and yield stated? | C-STATISTICS | all |
| P-9 | Do quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3, 7 |
| P-10 | Is an interface-quality claim tested by several sections and a functional (induced-gap) measurement, against an in-situ reference? Benchmark: ref. [20] preprint (several-region STEM and a hard gap), C-001 | ad hoc (STEM) | Fig. 5 |
| P-11 | Is surface cleanliness after decapping tested by a surface- or chemistry-sensitive probe (RHEED, XPS, EDS), not only imaging? Benchmark: Hoefer et al. on Te capping of Bi2Te3, C-009 | ad hoc (capping) | Fig. 4 |
| P-12 | Is a lever-arm comparison made between devices matched in wire size, gate layout, dielectric and field? Benchmark: ref. [39] preprint, lever arms across device geometries, C-002 | ad hoc (QD spectroscopy) | Figs. 2, 7 |
| P-13 | Is a ballistic-quality claim backed by channel length and device count comparable with the reference it is compared to? Benchmark: ref. [20] preprint, C-001 | ad hoc (transport) | Fig. 3 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs found through Crossref, or on arXiv identifiers for [21] and [31] (these identifiers were supplied by the review, the paper prints none). Full-text use is reported in `04_references/`.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] | design of SAG wires; "identical" growth; comparison of lever arms and dip | Secs. I-III | matches | none | high |
| [39] | dip in narrow wires; charging energy; same device as Fig. 3 [36] | Secs. II, III | matches | none | high |
| [23], [24] | "robust zero modes" | Sec. I | matches | none | medium |
| [14], [19] | g-factor, subband spacing, ballistic comparison; lever arms | Sec. II | matches | none | medium |
| [40] | oxide degrades the PbTe-Pb interface | Sec. III | matches | none | medium |
| [37], [38] | dissipative tunnelling dip | Sec. II | matches | none | medium |
| [41] | data archive | Data availability | opened | none | high |

Background, low priority: [1]-[13], [15]-[18], [21], [22], [25]-[35]. All records found. Differences: [28] is given as Nature Physics 7, 412 (2010); the record's year is 2011. [21] was checked against its arXiv record (2024; the paper cites the 2025 journal version). [32] carries a correction (erratum) on its record; only background statements lean on it. [31] was checked against arXiv:2502.12252, whose preprint title differs from the journal title printed by the paper. [36] is a note, not a reference.

Incomplete or placeholder citations: none found.

Relevant work not cited: cap-and-desorb protection of telluride surfaces is established for Bi2Te3 (Hoefer et al., C-009). The paper makes no priority claim, so this is context only.
