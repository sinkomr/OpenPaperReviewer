# Phase 1: Checklist and reference triage

## Part A: Checklist

| No. | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis (RSJ and Eq. 2 fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 3, 6 |
| P-3 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Fig. 4, 7 |
| P-4 | Are instruments and dose calibrated? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control (unirradiated bar) for the weak-link behaviour? | C-CONTROLS | Results |
| P-6 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS, C-EVIDENCE | Discussion |
| P-7 | Do fit conclusions survive changes of window and model form? | C-PROCESSING | Fig. 5, 6 |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | all |
| P-9 | Do abstract and conclusion match body results in strength? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Do values agree across text, figures and conclusion, and recompute? | C-CONSISTENCY | p. 4-9 |
| P-11 | Are numbers of devices and exclusions stated? | C-STATISTICS | p. 2-3 |
| P-12 | Is the fit window applied within the model's asymptotic regime? | ad hoc (long diffusive SNS analysis; benchmark Dubos et al., PRB 63, 064502) | Eq. 2 |
| P-13 | Is interface transparency tested against models with finite interface resistance? | ad hoc (SNS; benchmark Hammer et al., PRB 76, 064514) | Sec. IV |
| P-14 | Is thermal-noise rounding of Ic considered where E_J is comparable to kT? | ad hoc (RSJ analysis; benchmark Ambegaokar and Halperin, PRL 22, 1364) | Fig. 3, 5 |
| P-15 | Is junction uniformity checked (Ic(B) pattern)? | ad hoc (He-FIB junctions; benchmarks Cybart et al. 2015, Müller et al. 2019) | Results |
| P-16 | Are dose-scaling comparisons with He-FIB literature made on like substrate and quantity? | ad hoc (He-FIB; benchmark Müller et al. 2019) | p. 4-5 |

No core card was dropped. Core-card items on blinding and randomization are not applicable to this kind of study. Ad hoc items were written for: long-diffusive-SNS fitting, RSJ extraction of Ic, He-FIB junction characterization.

## Part B: Reference triage

Record check: all 48 references were looked up by DOI with `verify_citations.py` in this run; all 48 match; the tool reported no correction or retraction.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] Cybart 2015 | basis of 45 K fit cut; platform | p. 1, 6 | matches | high |
| [18] Müller 2019 | dose-scaling comparison (main external benchmark) | p. 4-5 | matches | high |
| [25] Keppert 2024 | source of the resistivity used for L | p. 4 | matches | high |
| [37] Dubos 2001 | theory (universal ratio, regime) | p. 6-7 | matches | high |
| [35] Belzig 1999 | theory (Eq. 1) | p. 6-7 | matches | medium |
| [39] Hammer 2007 | interface-transparency mechanism | p. 9 | matches | high |
| [38] Gedik 2003 | benchmark D | p. 7 | matches | medium |
| [17] Chen 2022, [20] Ogawa 2024 | prior (Tc-T)^2 behaviour | p. 5 | matches | medium |
| [28] Arias 2003, [29] Bobowski 2010 | disorder and pair breaking | p. 5 | matches | medium |
| [27] de Gennes 1964 | (Tc-T)^n laws | p. 5 | matches | medium |
| [26] Golubov 2004, [36] Usadel | theory background | p. 5-6 | matches | medium |
| [48] Yokoyama 2016 and [45]-[47] | pseudogap | p. 9 | matches | medium |

Background, low priority (records match): [1]-[9], [11]-[16], [19], [21]-[24], [30]-[34], [40]-[44].

**Incomplete citations:** none found. The URL strings of [38], [44], [48] are malformed ("arxiv.org/abs/https://..."), cosmetic.

**Relevant uncited work:** Ambegaokar and Halperin, PRL 22, 1364 (1969), on thermal fluctuations of the dc Josephson effect, which a reader would expect where Ic of a few uA is analysed at tens of kelvin.
