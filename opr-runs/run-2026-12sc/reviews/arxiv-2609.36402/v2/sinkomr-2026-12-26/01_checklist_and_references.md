# Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped as not applicable: C-CONTROLS question 2 (blinding and randomization), which does not bear on a five-film doping series measured by instrument.

Techniques that matter: (1) magnetometry with Bean-model Jc and scaling analysis; (2) magnetic-relaxation creep; (3) resistive Hc2 with WHH extrapolation and derived Jd, Gi; (4) STEM/TEM defect imaging. Ad hoc items are written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis steps available? | C-AVAILABILITY | Data availability |
| P-2 | Do headline numbers carry uncertainties, carried into derived quantities? | C-UNCERTAINTY | Table I, Jc ratios, S |
| P-3 | Is the instrument and film-dimension calibration described? | C-UNCERTAINTY | Methods, Table S1 |
| P-4 | Is Ca the only variable that changes across the series (thickness, quality)? | C-CONTROLS | Table S1, Fig. S1 |
| P-5 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | pinning, creep |
| P-6 | Are background subtraction and fit choices described and shown to be robust? | C-PROCESSING | loops, t_d, WHH |
| P-7 | Does evidence match the size of each claim, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do text, figures, tables and supplement agree, and do derived numbers recompute? | C-CONSISTENCY | throughout |
| P-9 | How many independent films per composition? | C-STATISTICS | Methods |
| P-10 | Are Jc values compared at matched film thickness, or the thickness effect bounded? | ad hoc (benchmark: Polat et al., Phys. Rev. B 84, 024519, abstract) | Fig. 3, Fig. 6a |
| P-11 | Is the pinning mechanism identified by more than the exponent of Jc(B), which several mechanisms share? | ad hoc (benchmark: van der Beek and Konczykowski, arXiv:cond-mat/0202243) | Fig. 3d,e |
| P-12 | Is the field-to-defect geometry of a cited pinning mechanism the same as in the experiment? | ad hoc (benchmark: Díaz et al., Phys. Rev. Lett. 80, 3855, abstract) | Sec. II |
| P-13 | Does S versus Gi use measured inputs at matched reduced temperature, without extrapolation? | ad hoc (benchmark: Eley et al., arXiv:1608.08092) | Fig. 6b |
| P-14 | Is Hc2(0) supported by data far enough below Tc to constrain the extrapolation? | ad hoc (unverified judgement) | Fig. S3 |
| P-15 | Are defect statistics compared between compositions before a doping trend in defects is stated? | ad hoc (unverified judgement) | Fig. 2 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs supplied by the reviewer (the paper's list prints none). For [24], [49], [56] and [84] the DOI supplied by the reviewer was wrong or unknown to the registry, so their records are **not checked**; this says nothing about the paper's entries.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Presland 1991 | basis of p(Tc) | Sec. II, Fig. 1 | matches | none found | high |
| [45] Khasanov 2005 | source of lambda_ab (number) | Table I, Fig. S4d | matches | none found | high |
| [46] = [27] Shengelaya 1998 | source of lambda_ab (number) | Table I, Fig. S4d | matches | none found | high |
| [57] Díaz 1998 | sole support (with [58]) for alpha = 0.5 meaning dislocations | Sec. II | matches | none found | high |
| [58] Gurevich and Cooley 1994 | same | Sec. II | matches | none found | high |
| [41] Eley 2017 | theoretical basis of the creep bound | Intro to Table I, Fig. 6b | matches | none found | high |
| [30] Miura 2022 | comparison data; Jc–Jd correlation | Figs. 1, 6 | matches | none found | medium |
| [48] Zhang 2018 | identification of Y-125 intergrowths | Sec. II | matches | none found | medium |
| [52] Polat 2011 | self-field regime | Sec. II | matches | none found | medium |
| [29] Mali 1996 | Ca site occupancy | Sec. II | matches | none found | medium |
| [26] Yang 2008 | cited for Ca-Y124 powder studies | Introduction | matches | none found | medium |
| [94] Funaki 2012 | growth method | Methods | matches | none found | medium |
| [43] Miura 2024 | Jc–Jd correlation, comparison data | Sec. II, Fig. 6 | matches | none found | medium |
| [22] Miyatake 1989 | Tc and doping in Ca-Y124 | Introduction | matches | none found | medium |
| [49] Talantsev 2013 | stacking faults in Ca-doped Y123 | Sec. II | not checked | not checked | medium |
| [56] Jones 2021 | YGd123 creep data | Fig. 4 | not checked | not checked | medium |
| [84] Polichetti 2021 | Honset/HS,min correlation | Sec. II | not checked | not checked | medium |
| [24] Schwer 1994 | Ca site, structure | Sec. II | not checked | not checked | medium |

Background, low priority (record matches where checked, else not checked): [1]–[21], [23], [25], [28], [32]–[40], [42], [44], [47], [50], [51], [53]–[55], [59]–[83], [85]–[93], [95]. [34], [60] and [79] were checked and match.

Incomplete or placeholder citations: none found. [27] and [46] are the same work listed twice.

Relevant work not cited: C. J. van der Beek and M. Konczykowski, Phys. Rev. B 66, 024523 (2002), arXiv:cond-mat/0202243, on strong pinning by sparse large defects giving a power law near B^-5/8 in cuprate films; a reader would expect it because the paper identifies the defect type from an exponent near 0.5.
