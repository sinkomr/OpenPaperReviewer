# 01 Checklist and reference triage

## A. Checklist

Techniques behind the headline: ARPES (flat band, temperature dependence, Fermi surface), XPS termination mapping, DFT/DMFT band calculations, literature magnetometry. Ad hoc items written for ARPES, XPS and the DFT comparison. Benchmark for the ARPES items: J. A. Sobota, Y. He, Z.-X. Shen, Rev. Mod. Phys. 93, 025006 (2021) [C-012].

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available from a repository? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Do bandwidth, shift and coverage carry uncertainties and a stated extraction? | C-UNCERTAINTY | pp. 3-5 |
| P-4 | Are E_F calibration and energy/momentum resolution stated? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the temperature effect should be absent (re-cooling, above T_C, reference)? | C-CONTROLS | Fig. 4 |
| P-6 | Are ordinary alternatives (Fermi cut-off, surface state, aging, spot drift, thermal broadening) tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Was analysis protected against expectation (stated choice of cuts and momenta)? | C-CONTROLS | Figs. 3, 4 |
| P-8 | Is each processing step (integration, normalization, derivative) described? | C-PROCESSING | Figs. 2-4 |
| P-9 | Do features survive processing choices and are unprocessed data visible? | C-PROCESSING | Figs. 3, 4 |
| P-10 | Does more than one independent line support each headline claim? | C-EVIDENCE | All |
| P-11 | Do abstract and conclusion match specific results? | C-EVIDENCE | Abstract, conclusion |
| P-12 | Is any value beyond an established limit? | C-EVIDENCE | Chern numbers |
| P-13 | Same values in text, figures and captions? | C-CONSISTENCY | pp. 3-5 |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | 75%, 150 meV, 100 meV |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-17 | Number of crystals, cleaves and temperature cycles? | C-STATISTICS | Methods |
| P-18 | Are choices of displayed spectra disclosed? | C-STATISTICS | Figs. 3, 4 |
| P-19 | Is there access above E_F (Fermi-Dirac division) where crossing E_F is claimed? | ad hoc (ARPES) [C-012] | Fig. 4 |
| P-20 | Is the E_F reference measured from a metal and checked at each temperature? | ad hoc (ARPES) [C-012] | Fig. 4 |
| P-21 | Is bulk versus surface origin and kz established by photon-energy data? | ad hoc (ARPES) [C-012] | Fig. 3 |
| P-22 | Are matrix-element effects addressed before calling patches one band? | ad hoc (ARPES) [C-012] | Fig. 3 |
| P-23 | Is the termination assignment criterion stated? | ad hoc (XPS) [C-015] | Fig. 1 |
| P-24 | Does the calculated band agree in energy and width with the measured one? | ad hoc (DFT comparison), unverified judgement | Fig. 3a,e |

"Scatter fits the measurement" (statistics card, item 4) was folded into P-9; there are no fitted data points of the authors' own. "Effect sizes" was folded into P-3; no significance tests are used.

## B. Reference triage

All 50 entries have DOIs (taken from the PDF links) and all 50 records match by lookup (first author, year); titles are not printed in the list so were not compared, except refs 3 and 15. Notices: ref 14 carries an Author Correction (doi:10.1038/s41467-018-06643-x) that only adds an affiliation. No retraction or expression of concern.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 (Ye 2024, Ni3In) | theoretical basis (kagome flat bands) | p. 1 | matches | medium |
| 9 (Lin 2018, Fe3Sn2) | support for "reside well below E_F" | p. 1; 9-12 | matches | high |
| 10-12 (CoSn, CoSn-type, Nb3Cl8) | same | pp. 1, 4 | matches | medium |
| 15 (Yin 2019) | STM flat band | pp. 1, 3 | matches | medium |
| 18 (Belopolski 2021) | SOC debate | pp. 1, 3 | matches | high |
| 19 (Liu 2022) | SOC gap | p. 3 | matches | medium |
| 22 (Sreedhar 2025) | calculations fail to reproduce spectra | p. 4 | matches | medium |
| 23 (Guguchia 2020) | magnetic anomalies | pp. 4-5 | matches | medium |
| 24 (Sun & Liu 2023) | sole support for Chern numbers | p. 4 | matches | high |
| 25 (Liu 2018) | Berry curvature AHE | p. 4 | matches | medium |
| 26 (Soh 2022) | magnetic anomalies; source of Fig. 4h | pp. 5 | matches | high |
| 27 (Ekahana 2025) | magnetic anomalies | p. 5 | matches | high |
| 28 (Sutter 2019) | contrast with non-magnetic flat bands | p. 4 | matches | medium |
| 29 (Tam 2026) | canted FM state | p. 5 | matches | medium |

Background or method, low priority, all records match: 1-7, 13, 14 (correction notice, affiliation only), 16, 17, 20, 21, 30-50.

Incomplete citations: none found. Ref. 46 lists an author twice (cosmetic).

Relevant work not cited: A. Rossi et al., "Electronic structure and topology across Tc in magnetic Weyl semimetal Co3Sn2S2", arXiv:2105.08265 [C-007]. It is a temperature- and space-resolved ARPES study of the Sn termination through T_C, which is the measurement this paper reports. Also not cited: J. Huang et al., arXiv:2311.01269 [C-018], which reports by ARPES a flat band at E_F in the pyrochlore metal CuV2S4 (bears on A-01, A-03).
