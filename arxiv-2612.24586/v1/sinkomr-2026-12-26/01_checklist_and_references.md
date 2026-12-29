# Checklist and reference triage

## Part A: Checklist

Techniques: powder XRD phase quantification, Raman mapping, electrical transport with field, SQUID magnetometry. Ad hoc items were written for each.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a repository available? | C-AVAILABILITY | all figures |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | dR/dT, fits, maps |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Tc, Hc2, fractions |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | Hc2, T_Curie |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | all |
| P-6 | Is there a control in which the effect is absent? | C-CONTROLS | transport, magnetization |
| P-7 | Were selection effects guarded against or selection stated? | C-CONTROLS | choice of samples |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | superconductivity, origin |
| P-9 | Is every processing step described? | C-PROCESSING | derivative, background subtraction |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Figs. 4–6 |
| P-11 | Do features survive other processing choices? | C-PROCESSING | Fig. 5 fit window, dR/dT |
| P-12 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE | Tc, zero resistance |
| P-13 | Do independent methods agree on each headline claim? | C-EVIDENCE | Tc |
| P-14 | Do conclusions match results in strength? | C-EVIDENCE | abstract, conclusion |
| P-15 | Are values beyond established limits accounted for? | C-EVIDENCE | Tc, Hc2 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | Tc values, fractions |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | Hc2, fractions |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 3, 4, 6 |
| P-20 | Are sample numbers and unit of replication stated? | C-STATISTICS | all |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | fractions, Tc shifts |
| P-22 | Are exclusions and representative choices disclosed? | C-STATISTICS | transport |
| P-23 | Is scatter consistent with the quoted uncertainties? | C-STATISTICS | Tc(H) points and fits |
| P-24 | Is the field effect separated from ordinary magnetoresistance of graphite? (benchmark: Du et al. 2005) | ad hoc, transport | Figs. 4, 6 |
| P-25 | Is zero resistance checked against contact or wiring artefacts, with V(I)? (unverified judgement) | ad hoc, transport | Figs. 4, 6 |
| P-26 | Are FC and ZFC curves, M(H) loops and holder background given? (unverified judgement) | ad hoc, magnetometry | Fig. 5 |
| P-27 | Is the ferromagnetic background identified from its field dependence? (benchmark: Esquinazi et al. 2002) | ad hoc, magnetometry | Fig. 5 |
| P-28 | Do 3R fractions follow the cited peak-area or a refinement procedure, with replicates? (benchmark: Seehra et al. 2015) | ad hoc, XRD | Fig. 1 |
| P-29 | Are Raman bands assigned in line with established usage? (benchmark: Pimenta et al. 2007) | ad hoc, Raman | Figs. 2, 3 |

No core card was dropped.

## Part B: Reference triage

| Ref. | Role and where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| 1 | Sole support for sorting of superconducting grains, 600 K, Meissner effect, method (pp. 2, 4–8) | title and authors match the PDF opened; registry lookup timed out | none found | high |
| 10 | KC8 transitions; 1000 T intragranular guess (pp. 2, 5) | matches | none found | high |
| 12 | Basis of XRD phase quantification (p. 3) | matches | none found | high |
| 22 | Intergranular critical field (p. 5) | DOI 10.1016/0921-4534(88)90491-1 found by title search | none found | high |
| 24 | Cited for the TOPAS refinement program (p. 6) | record matches as cited, but is a proton Monte Carlo platform | none found | medium |
| 28 | Theoretical basis: stacking inversion flat bands (p. 6) | matches | none found | high |
| 6 | Ferromagnetism in magic-angle AA graphene (p. 2) | matches | published correction (doi:10.1038/s41586-020-2237-5) | low |
| 4, 5, 11, 18 | Background for graphite superconductivity and interfaces (pp. 2, 3) | match | none found | medium |
| 23, 26, 27 | Flat bands and low-Tc superconductivity (pp. 5, 6) | match | none found | medium |
| 19 | RSJ voltage formula, textbook (p. 4) | not checked (book) | not checked | medium |
| 20, 21 | UCoGe coexistence; percolation criterion (pp. 5) | match | none found | low |

Other references checked, background, low priority: 2, 3, 7, 8, 9, 13, 14, 15, 17, 25 match; 16 found by title search (doi:10.1016/j.carbon.2021.01.154). No retraction notice was found; ref. 6 carries the correction noted above.

Incomplete or placeholder citations: none seen.

Relevant work not cited: Du et al., Phys. Rev. Lett. 2005 (arXiv:cond-mat/0404725), on field-induced resistance increase in graphite explained by ordinary multiband magnetoresistance; Esquinazi et al. 2002 (arXiv:cond-mat/0203153), on the field scale at which graphite ferromagnetism saturates.

## Sources the review cites (citation ids)

For the citations table. Access is the level reached in Phases 0–6.

| Id | Reference | Identifier | Read at | Access | Quotation |
|---|---|---|---|---|---|
| C-001 | Núñez-Regueiro et al., Magnetic field sorting of superconducting graphite particles with Tc>400K (2024) | arXiv:2410.18020 | https://arxiv.org/abs/2410.18020 | full_text | On the ZFC curve we observe a clear diamagnetic transition, that is not detected on the FC curve |
| C-002 | Layek et al., Carbon 201, 667 (2023) | doi:10.1016/j.carbon.2022.09.041 | https://arxiv.org/abs/2205.09358 | full_text (preprint version) | We discuss the possibility that these (diamagnetic and resistitive) anomalies could be due to superconductivity. |
| C-003 | Chen et al., Nature 579, 56 (2020), with correction | doi:10.1038/s41586-020-2049-7 | https://arxiv.org/abs/1905.06535 | full_text (preprint version) | Here we report the experimental observation of a correlated Chern insulator in a TLG/hBN moiré superlattice. |
| C-004 | Seehra et al., Carbon 95, 818 (2015) | doi:10.1016/j.carbon.2015.08.109 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5354470 | full_text | The ratio of the areas under these two lines are used as relative percentages of the 2H and 3R phases respectively |
| C-005 | Clem, Physica C 153-155, 50 (1988) | doi:10.1016/0921-4534(88)90491-1 | https://www.osti.gov/servlets/purl/6616992 | full_text (conference manuscript) | mates Xj = 3.0 urn and Hcij = 1.1 Oe, if we assume I0 = 100 pA, a0 = 1 pm |
| C-006 | Esquinazi et al., Ferromagnetism in oriented graphite samples, Phys. Rev. B 66, 024429 (2002) | arXiv:cond-mat/0203153 | https://arxiv.org/abs/cond-mat/0203153 | full_text | magnetization due to the superimposed ferromagnetic signal saturates at fields larger than 2 kOe |
| C-007 | Du et al., Metal-insulator-like behavior in semimetallic bismuth and graphite, Phys. Rev. Lett. 94, 166601 (2005) | arXiv:cond-mat/0404725 | https://arxiv.org/abs/cond-mat/0404725 | full_text | the details of this unusual behavior are captured with a conventional multiband model |
| C-008 | Pimenta et al., Phys. Chem. Chem. Phys. 9, 1276 (2007) | doi:10.1039/b613962k | https://doi.org/10.1039/b613962k | abstract | the G'-band (the overtone of the D-band which is always observed in defect-free samples) |
| C-009 | Coelho, TOPAS and TOPAS-Academic, J. Appl. Cryst. 51, 210 (2018) | doi:10.1107/S1600576718000183 | https://doi.org/10.1107/S1600576718000183 | abstract | TOPAS and its academic variant TOPAS-Academic are nonlinear least-squares optimization programs |
| C-010 | Kopnin, Heikkilä and Volovik, Phys. Rev. B 83, 220503 (2011) | doi:10.1103/PhysRevB.83.220503 | https://arxiv.org/abs/1103.2033 | abstract | the topologically protected flat band emerging on a surface of a nodal fermionic system promotes the surface superconductivity |
| C-011 | Henck et al., Phys. Rev. B 97, 245421 (2018) | doi:10.1103/PhysRevB.97.245421 | https://arxiv.org/abs/1708.03220 | abstract | Angle-resolved photoemission spectroscopy experiments reveal the flat electronic bands near the K point |
| C-012 | Zhou et al., Superconductivity in rhombohedral trilayer graphene, Nature 598, 434 (2021) | doi:10.1038/s41586-021-03926-0 | https://arxiv.org/abs/2106.07640 | full_text (preprint version) | TBKT = 106mK for SC1 |
| C-013 | Perl et al., Med. Phys. 39, 6818 (2012) (the paper's ref. 24) | doi:10.1118/1.4758060 | https://doi.org/10.1118/1.4758060 | abstract | we developed an innovative proton Monte Carlo platform and tested the tool in a variety of proton therapy applications |
| C-014 | Weht, Aligia and Núñez-Regueiro (2026) | arXiv:2605.01115 | https://arxiv.org/abs/2605.01115 | full_text | When the two different rhombohedral orderings are combined, flat bands of topological origin emerge at the interface between the two domains |
| C-015 | Rousset-Zenou et al., Hidden granular superconductivity above 500K in off-the-shelf graphite materials (2022) | arXiv:2207.09149 | https://arxiv.org/abs/2207.09149 | full_text | electrical resistance measurements showed that the observed anomaly disappears by cycling above 700K |
| C-019 | Landauer, J. Appl. Phys. 23, 779 (1952) | doi:10.1063/1.1702301 | https://doi.org/10.1063/1.1702301 | abstract | A theory for a random mixture is given, based on the assumption that each crystal acts as if surrounded by a homogeneous medium |
