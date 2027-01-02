# Checklist and reference triage

## Part A: Checklist

Techniques: XRD, SQUID/VSM magnetometry, specific heat, magnetotransport and Hall, cantilever torque and dHvA, DFT. Ad hoc items are written for composition/structure, magnetometry, torque/quantum oscillations, and Hall/specific-heat analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis files available? | C-AVAILABILITY | Data availability |
| P-2 | Do reported quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Table I, Figs. 1, 3, 5 |
| P-3 | Is there a control grown identically but without field? | C-CONTROLS | Sec. 2 |
| P-4 | Are background subtractions and fits described and tested? | C-PROCESSING | Figs. 2h, 5 |
| P-5 | Is each claim's evidence proportionate to it (tier)? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do text, equations and figures give the same numbers? | C-CONSISTENCY | throughout |
| P-7 | How many growths and crystals; is the result replicated? | C-STATISTICS | Sec. 2 |
| P-8 | Is the composition of the measured crystals determined? (benchmark: EDS reported for MnBi2Te4 crystals, Lai et al., PRB 103, 184429) | ad hoc | Sec. 2 |
| P-9 | Do paramagnetic and saturation moments agree with the stated Mn content? (benchmark: Lai et al., 3.9 µB/f.u. at 8 T) | ad hoc | Fig. 2, Table I |
| P-10 | Is the torque signal at symmetry directions controlled for misalignment, and are characteristic fields compared with the antiferromagnet's? (benchmark: Lai et al. fields) | ad hoc | Fig. 4 |
| P-11 | Are quantum oscillations shown with several periods, temperature and angle dependence? (unverified judgement; Shoenberg not opened) | ad hoc | Fig. 5 |
| P-12 | Do RH, carrier density and the specific-heat model recompute from the plotted data? (logic check) | ad hoc | Figs. 2g, 3e |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` where a DOI was found.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] | 8.694 meV energy difference; ZFG growth recipe; annealing result | Intro, Sec. 2, moment discussion | matches (10.1063/5.0284832, found by title search) | none reported by the lookup | high |
| [44] | defines H_SF, H1, H2; 60 T saturation; S = 5/2 | Fig. 4 discussion | matches | none reported | high |
| [51] | 79.9 T SdH frequency; linear MR in "films" | Fig. 4, 5 discussion | matches | none reported | high |
| [55] | type-II Weyl prediction | Sec. 2 end | matches | none reported | medium |
| [57] | orientation-dependent Weyl phases; linear MR consistency | Sec. 2 end | matches | none reported | medium |
| [50] | electron carriers, ARPES, ZFG Hall | Hall discussion | matches | none reported | medium |
| [11] | ZFG susceptibility comparison; field-tuned FM | Intro, Sec. 2 | matches | none reported | medium |
| [26] | AFM gap; Weyl prediction | DFT discussion | matches | none reported | medium |
| [47] | analogous specific heat in MnSb2Te4 | Fig. 2 discussion | matches | none reported | medium |
| [48] | surface states govern ZFG transport | Hall discussion | matches | none reported | low |

Background, low priority: [1]-[10], [12]-[25], [27], [29]-[43], [45], [46], [49], [52]-[54], [56], [58]. Records of [1], [9], [24], [25] checked and matching ([24] is printed with volume 91; the article identifier 041038 belongs to Phys. Rev. X 9). [58] is printed as "Spin-Orbit-Couples Oxides". The other background records were not checked.

### Incomplete citations
None found as placeholders. [36] lacks a title; [58] lacks a year.

### Relevant work not cited
Y. S. Hor et al., Phys. Rev. B 81, 195203 (2010): p-type, c-axis ferromagnetism with TC up to about 12 K in Mn-doped Bi2Te3, a possible contributor to a signal like the one reported here, though too weak at the reported doping to supply all of it. D. Hu et al., arXiv/Sci. Adv. (2020): ferromagnetism at 10.5 K in MnBi8Te13, a member of the same layered family.
