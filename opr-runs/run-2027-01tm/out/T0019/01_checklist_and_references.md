# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: pump-probe XUV momentum microscopy (ad hoc items), polarization dichroism in ARPES (ad hoc items), Floquet theory of driven graphene (ad hoc items). No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 21 |
| P-2 | Do reported features carry uncertainties and calibrations (energy, momentum, fluence, helicity)? | C-UNCERTAINTY | Figs. 1-3, S2 |
| P-3 | Is there a control where the effect must vanish (linear pump, negative delay, second valley)? | C-CONTROLS | Fig. 2, S2, S6 |
| P-4 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | pp. 39-43 |
| P-5 | Is every processing step from events to Fig. 3 described, and are unprocessed data shown? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Do the features survive other processing choices? | C-PROCESSING | Fig. 3 |
| P-7 | Is the evidence strong enough for a tier-3 claim, with more than one independent line? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do the conclusions match the results? | C-EVIDENCE | conclusions |
| P-9 | Do text, figures and theory agree in signs, values and conditions? | C-CONSISTENCY | pp. 9-15 |
| P-10 | Are the number of runs, the noise and the scatter stated and consistent with the plotted curves? | C-STATISTICS | Figs. 2, 3 |
| P-11 | Is the signal followed in pump-probe delay and absent when pump follows probe? | ad hoc (pump-probe photoemission) [C-002] | Figs. 2, 3 |
| P-12 | Is the energy resolution compared with the energy scale of the effect? | ad hoc (pump-probe photoemission) [C-008] | Figs. 2, 4 |
| P-13 | Is the helicity-odd signal shown to follow the expected field scaling in the data? | ad hoc (ARPES dichroism) [C-002] | Fig. S2 |
| P-14 | Are intrinsic and matrix-element (extrinsic) dichroism separated? | ad hoc (ARPES dichroism) [C-001] | Fig. 2 |
| P-15 | Is the in-plane field at the sample derived, and do the gaps used follow from it? | ad hoc (Floquet graphene) [C-004, C-007] | Figs. 2, 4 |
| P-16 | Is the substrate-induced equilibrium gap and doping accounted for before a topological phase is assigned? | ad hoc (Floquet graphene) [C-003, C-004] | p. 36 |

## Part B: Reference triage

Records were checked on 2027-01-02 with `verify_citations.py` for references with a DOI or arXiv identifier (identifiers supplied by the reviewer; the paper prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 1 Oka & Aoki 2009 | theoretical basis | pp. 2-3 | matches | none | medium |
| 5 McIver 2020 | prior transport evidence | abstract, p. 3 | matches | none | medium |
| 7 Merboldt 2025 | prior trARPES, linear drive | pp. 2, 4 | matches | none | medium |
| 8 Choi 2025 | prior trARPES, linear drive | pp. 2, 4 | matches | none | medium |
| 9 Wang 2026 | prior gap, linear drive | pp. 2, 4 | preprint arXiv:2603.28725 found; journal record not checked | none seen | medium |
| 10 Fragkos 2025 (instrument) | basis of method | p. 5, 18 | preprint arXiv:2507.02371 found; journal record not checked | none seen | medium |
| 30 Sato 2019 | population contribution to Hall signal | p. 3 | matches | none | medium |
| 34 Schüler 2020 | theoretical basis of the dichroism-pseudospin link | pp. 4-9 | matches | none | high |
| 35 Kim 2026 | precedent for DD | pp. 4, 8 | matches | none | medium |
| 37 Sentef 2015 | pseudospin theory | pp. 5, 7 | matches | none | medium |
| 38-40 Liu, Gierz, Hwang | static dichroism of graphene | pp. 7-9 | matches | none | low |
| 41 Schüler 2020 (Sci. Adv.) | dichroism and Berry curvature | p. 7 | matches | none | low |
| 47 Emtsev 2009 | sample growth | p. 18 | matches | none | low |
| 50 Yang 2020 | only support for a ~22 eV plasmon setting ε_SiC(probe) | p. 20 | title and authors found by search (doi:10.1063/1.5143399); full text not reachable | none seen | medium |

Background, low priority, records match unless named: 2, 3, 4, 11 (correction notice on the record, doi:10.1103/revmodphys.93.041002; cited only as background), 12-17, 20, 22, 24-26, 29, 31-33, 36, 48. Not checked (no identifier supplied): 6 (preprint arXiv:2407.17917 found), 18, 19, 21, 23, 27, 28, 42-46, 49.

**Placeholder or incomplete citations:** none found. The data statement points to a Zenodo deposit with no identifier.

**Relevant work not cited:** S. Y. Zhou et al., "Substrate-induced bandgap opening in epitaxial graphene", Nat. Mater. 6, 770 (2007) [C-003], reports a gap of about 0.26 eV and E_D about 0.4 eV below E_F for monolayer graphene on SiC(0001), the system measured here. The paper discusses a substrate gap in its Supplementary Information with values of 30-240 meV and cites no measurement of it.
