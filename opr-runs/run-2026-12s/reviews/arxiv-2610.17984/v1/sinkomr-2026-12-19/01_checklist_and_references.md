# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: microARPES (static band structure, twist angle, doping); TR-ARPES difference spectroscopy; exciton photoemission (MDC width to real-space size); Fermi-edge hot-carrier thermometry; three-temperature-model fitting; tight-binding band structure. Ad hoc items are written for the three on which the headline rests: exciton photoemission, Fermi-edge thermometry and 3TM fitting.

Core-card items dropped as not applicable: C-STATISTICS item 2 (no significance tests are used; the paper makes no threshold-based claims) and C-CONTROLS item 2 (randomisation and blinding do not apply to this kind of spectroscopy). They are not carried in the list.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is a data or code availability statement given, and is the analysis described well enough to repeat? | C-AVAILABILITY 1, 2 | whole paper; Appendix |
| P-2 | Does each headline quantity (twist angle, Dirac energies, offset, binding energy, τ_X, peak T_e) carry an uncertainty with its origin stated? | C-UNCERTAINTY 1 | p. 1–4 |
| P-3 | Are uncertainties carried into derived quantities (carrier density, field, exciton size, T_e systematic, 3TM parameters)? | C-UNCERTAINTY 2 | p. 2–4, 6, 9 |
| P-4 | Is the energy and momentum calibration of the TR-ARPES and its axes described (k_x axis in Fig. 2e, time zero, energy scale of the boxes)? | C-UNCERTAINTY 3 | Fig. 2; p. 1 |
| P-5 | Is there a control in which X_A should be absent, and is it shown absent (other k, other fluence, other twist, monolayer)? | C-CONTROLS 1 | Fig. 2–3 |
| P-6 | Is the layer-resolved T_e compared with a reference in which the two layers should behave equally (bare QFMLG; equal-doping tBLG)? | C-CONTROLS 1 | Fig. 4, 11, 13 |
| P-7 | Is every ordinary alternative for X_A and for the T_e asymmetry tested by a measurement and not only argued against? | C-CONTROLS 3 | p. 3–4 |
| P-8 | Is each processing step (difference spectra, boxes, MDC background, EDC fitting) described and are raw spectra shown for the key results? | C-PROCESSING 1, 2 | Fig. 2, 7–10 |
| P-9 | Do X_A and the T_e values survive reasonable changes of processing choices (box limits, background model, fit model)? | C-PROCESSING 3 | Fig. 2, 9–11 |
| P-10 | Is the strength of the evidence proportionate to the tier-3 claims (exciton identification; field-driven interlayer redistribution)? | C-EVIDENCE 1 | C and D groups |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-12 | Does each conclusion in the abstract and final paragraph trace to a specific result stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 4 |
| P-13 | Does any quoted value lie beyond an established limit (lifetimes, temperatures, binding energy)? | C-EVIDENCE 4 | p. 3–4 |
| P-14 | Are samples and values the same in every section (Dirac energies, k_F, offset, T_e values, twist angle)? | C-CONSISTENCY 1 | p. 1–9 |
| P-15 | Can derived numbers be recomputed (carrier density, field, fluence, exciton size, F_P/β)? | C-CONSISTENCY 2 | Eq. 1–3, p. 3, 9 |
| P-16 | Does each figure show what the text says, with labelled axes (Fig. 2a boxes vs text energies; Fig. 9–10 layer labels)? | C-CONSISTENCY 3 | Fig. 2–4, 9–10 |
| P-17 | Where panels are presented as separate measurements, do they show different data (Fig. 9 vs Fig. 10, Fig. 4 vs 11 vs 13)? | C-CONSISTENCY 4 | Fig. 4, 9–11, 13 |
| P-18 | How many independent islands/samples and measurements stand behind each result? | C-STATISTICS 1 | whole paper |
| P-19 | Were analysis choices (boxes, ROIs, which delays are shown) fixed in advance or disclosed? | C-STATISTICS 3 | Fig. 2, 7 |
| P-20 | Does the scatter fit the measurement noise, and are fit curves marked as such? | C-STATISTICS 4 | Fig. 2d, 4, 13 |
| P-21 | Ad hoc (exciton photoemission): is the exciton identified by its dispersion/energy relation to the quasiparticle bands, and is the MDC width related to the real-space size under stated assumptions? Benchmark: S. Dong et al., Nat. Sci. 1, e10010 (2021) [doi:10.1002/ntls.10010]; M. K. L. Man et al., Sci. Adv. 7, eabg0192 (2021) [doi:10.1126/sciadv.abg0192]. Not opened in this run: unverified judgement. | ad hoc | Fig. 2e |
| P-22 | Ad hoc (exciton photoemission): is the in-gap signal distinguished from the thermal tail and broadening of hot carriers in nearby bands? Benchmark: S. Ulstrup et al., Rev. Sci. Instrum. 85, 013907 (2014) [doi:10.1063/1.4863322]. | ad hoc | Fig. 2–3 |
| P-23 | Ad hoc (Fermi-edge thermometry): is T_e extracted with a model that treats the unknown E_F, energy broadening, background and non-thermal distribution, and is the sensitivity to these shown? Benchmark: Ulstrup 2014 (as above). | ad hoc | Fig. 7–11 |
| P-24 | Ad hoc (3TM fits): are fitted parameters given with uncertainties and are correlated parameters acknowledged, so that differences between layers can be judged? Benchmark: J. C. Johannsen et al., Phys. Rev. Lett. 111, 027403 (2013) [doi:10.1103/PhysRevLett.111.027403]. Not opened in full (no open copy found): unverified judgement. | ad hoc | p. 9 |
| P-25 | Ad hoc (3TM fits): are the model's input parameters (fluence, β) dimensionally consistent with the stated pump fluence? Benchmark: Johannsen 2013 (as above). | ad hoc | Eq. 12, 19; p. 9 |

## Part B: Reference triage

Record checks were made by `verify_citations.py` (Crossref) on the references below; 13 of 14 matched on first author, year and title. The one mismatch ([29]) came from a DOI that was mis-typed in the lookup list, not from the paper's reference; the record was then found by a bibliographic query (doi:10.1038/nphys2981, Nature Physics 10, 505 (2014), title and first author as cited).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Liang et al., PRB 90, 115418 | theoretical basis of the exciton (energies, "ghost-Fano" mechanism, nm size) | p. 1, 3 | matches | none found | high |
| [17] Patel et al., Nat. Commun. 10, 1445 | benchmark for dark-exciton signatures; ~1 ps relaxation time | p. 1, 3 | matches | none found | high |
| [16] Patel et al., Nano Lett. 15, 5932 | optical signatures of the dark exciton; size expectation | p. 1, 3 | matches | none found | medium |
| [30] Johannsen et al., PRL 111, 027403 | basis of the 3TM and T_e method | p. 3–4, 7–9 | matches | none found | high (method) |
| [31] Ulstrup et al., RSI 85, 013907 | basis of the T_e extraction | p. 3, 7 | matches | none found | high (method) |
| [20] Dong et al.; [28] Man et al.; [27] Rustagi and Kemper | MDC width to exciton size | p. 3 | [20], [28] match; [27] not checked | none found | medium |
| [32] Nair et al., Science 320, 1308 | expected pump absorption in layers | p. 4 | matches | none found | medium |
| [33] Hong et al.; [34] Dong et al. | precedent for ultrafast interlayer transfer | p. 4 | [33] matches; [34] not checked | none found | medium |
| [29] Cui et al., Nat. Phys. 10, 505 | exciton correlations in metals survive a few fs | p. 3 | matches (DOI found by query) | none found | low |
| [5] Brihuega et al.; [6] Ohta et al. | particle–hole symmetry; doping difference consistent | p. 2–3, 6 | match | none found | low |
| [24]–[26] | residual-hole splitting in exciton photoemission | p. 3 | not checked | | low |

Background, low priority: [1]–[4], [7]–[11], [13]–[15], [18]–[19], [21]–[23], [35]–[40]. [2] was checked and matches; none of the others was found to differ, and those without a DOI or arXiv identifier were not checked ([3], [4], [7]–[11], [13]–[15], [18]–[19], [21]–[23], [35]–[40] not checked).

**Incomplete or placeholder citations:** none found. Ref. [37] cites "Release 1.2.7 of 2026-06-15" of the DLMF; this is consistent with the paper's date.

**Relevant work not cited:** none that I can name with a specific source that I opened; no claim is made.

## Reading list for Phase 4

[12], [17] (high); [30], [31] (method basis, abstract-level records only; [31] full text is available at arXiv:1402.6503 and was opened); [16] and [32] at record level only.
