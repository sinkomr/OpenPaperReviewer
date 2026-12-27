# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headlines: (i) multi-projection SANS tomography with model-based reconstruction; (ii) topological analysis of reconstructed spin textures (charges, merons, monopoles); (iii) Monte Carlo simulation. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the reconstruction code or algorithm described enough to rewrite? | C-AVAILABILITY 2 | p. 11–13 |
| P-3 | Same values everywhere (wavelength, sizes, states, MC terms)? | C-CONSISTENCY 1 | p. 3, 4, 11, 12 |
| P-4 | Do derived numbers follow from their inputs? | C-CONSISTENCY 2 | p. 13 |
| P-5 | Do figures show what the text says, with scales and labels? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Do separate-state panels show different data? | C-CONSISTENCY 4 | Fig. 5, Supp. Fig. 3 |
| P-7 | Is there a control in which the structures should be absent? | C-CONTROLS 1 | Figs. 2–3 |
| P-8 | Is there protection against selecting hoped-for features? | C-CONTROLS 2 | Figs. 2–5 |
| P-9 | Are ordinary alternatives (reconstruction artefact) tested? | C-CONTROLS 3 | headline claims |
| P-10 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE 1 | headline claims |
| P-11 | Is there an independent line of evidence? | C-EVIDENCE 2 | headline claims |
| P-12 | Do abstract and discussion match results? | C-EVIDENCE 3 | abstract, discussion |
| P-13 | Every processing step described with parameters? | C-PROCESSING 1 | reconstruction |
| P-14 | Unprocessed scattering data shown? | C-PROCESSING 2 | SANS patterns |
| P-15 | Do features survive changes of processing parameters? | C-PROCESSING 3 | h, seed, regularization |
| P-16 | Is the number of structures and states stated? | C-STATISTICS 1 | Figs. 2–5 |
| P-17 | Are conclusions based on sizes of effects with uncertainty? | C-STATISTICS 2 | Table I |
| P-18 | Are choices of examples and regions disclosed? | C-STATISTICS 3 | Table I, Figs. 2–3 |
| P-19 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Table I |
| P-20 | Uncertainties stated? | C-UNCERTAINTY 1 | all quantities |
| P-21 | Uncertainties and model assumptions propagated? | C-UNCERTAINTY 2 | Q values, sizes |
| P-22 | Calibration of field, magnetization, q described? | C-UNCERTAINTY 3 | p. 11–13 |
| P-23 | Was the reconstruction validated on phantoms for this geometry? | ad hoc (tomography); benchmark: Henderson et al., arXiv:2208.00023, which validated its algorithm with digital phantoms | p. 11–13 |
| P-24 | Is the depth resolution set by the angular range compared with the feature sizes? | ad hoc (tomography); benchmark: arXiv:2208.00023 studies limited-projection effects | Figs. 2–3 |
| P-25 | Is non-uniqueness of the solution (seeds, h, β) reported? | ad hoc (tomography); benchmark: arXiv:2208.00023 states many volumes can minimise the objective | Figs. 2–5 |
| P-26 | Are meron/bimeron identifications backed by integrated charge near ±1/2? | ad hoc (topology); benchmark: Göbel et al., arXiv:1811.07068 (bimeron = two merons) | Fig. 3, Supp. Fig. 2 |
| P-27 | Are monopole charges shown to be quantized ±1? | ad hoc (topology); benchmark: arXiv:2208.00023 defines ρem and integrates it | Fig. 3 |
| P-28 | Do simulation parameters correspond to the measured material? | ad hoc (simulation); unverified judgement | Fig. 4 |
| P-29 | Are simulation size, temperature, disorder and schedule given? | ad hoc (simulation); unverified judgement | p. 4, 12 |

No core card was dropped.

## Part B: Reference triage

Record checks used Crossref bibliographic search (title, first author, year, volume, pages) in this run.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Henderson et al., Nat. Phys. (2023) | basis of the method and prior result | p. 2, 9, 11 | matches (DOI 10.1038/s41567-023-02175-4) | none | high |
| [51] Heacock et al., IUCrJ 7, 893 (2020) | basis of the method | p. 2, 11 | matches | none | medium (not opened: publisher host blocked) |
| [58] Montero & Negele, PLB 533, 322 (2002) | sole support for "first proposed" | p. 5 | matches | none | medium |
| [30] Leonov et al., PRB 104, 064432 (2021) | theory for discussion | p. 6 | matches | none | medium |
| [27] Nagaosa et al., Phil. Trans. A 370, 5806 (2012) | support for monopole statement | p. 1 | matches | none | medium |
| [23] Göbel et al., PRB 99, 060407 (2019) | bimeron background | p. 1 | matches | none | medium |
| [38] Kent et al., Nat. Commun. 12, 1562 (2021) | background; bears on novelty | p. 1 | matches | none | medium |
| [55], [56] Henderson et al. (2021, 2022) | sample characterization, ordering | p. 3, 11–12 | matches | none | medium |
| [10] Milde et al. (2013) | background for monopoles | p. 2 | matches | none | low |
| [43], [66] | background for horizontal tubes, instabilities | p. 6 | matches | none | low |
| [39] Tang et al. (2021) | background for skyrmionium imaging | p. 1, 3 | matches | correction (doi:10.1038/s41565-021-00985-2); no claim here rests on it | low |

Other references, background, low priority. Lookup matched for [1], [2], [4]–[9], [11]–[16], [18]–[20], [22], [24]–[26], [28], [29], [31]–[37], [40]–[44], [46]–[50], [52]–[54], [57], [59]–[65], [67]–[70]. Not checked because the registry rate-limited the request: [3], [17]. [45] is an arXiv preprint (arXiv:2407.10822, found in an arXiv search; the Crossref hit was a different work).

**Placeholders or incomplete citations:** none in the paper. Ref. [28] gives no article number.

**Uncited work a reader would expect:** none that the review relies on beyond what is already cited. The method paper [21] is cited, but its stated interpretation of the reconstructions (a non-unique "mean scattering feature reconstruction") is not repeated here.
